"""
Flask web application for AI Document Formatter
"""
import os
from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename
from formatter import DocumentFormatter
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

# Ensure upload and output directories exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

formatter = DocumentFormatter()

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() == 'docx'

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html', templates=Config.TEMPLATES)

@app.route('/api/format', methods=['POST'])
def format_document():
    """API endpoint to format document"""
    try:
        # Check if file is present
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Only DOCX files are allowed.'}), 400
        
        # Get template selection
        template = request.form.get('template', 'ieee')
        if template not in Config.TEMPLATES:
            template = 'ieee'
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(input_path)
        
        # Generate output filename
        base_name = os.path.splitext(filename)[0]
        output_filename = f"{base_name}_formatted.docx"
        output_path = os.path.join(app.config['OUTPUT_FOLDER'], output_filename)
        
        # Format document
        formatted_doc = formatter.format_document(input_path, template=template, output_path=output_path)
        
        return jsonify({
            'success': True,
            'message': 'Document formatted successfully',
            'output_file': output_filename,
            'download_url': f'/api/download/{output_filename}'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/download/<filename>')
def download_file(filename):
    """Download formatted document"""
    try:
        file_path = os.path.join(app.config['OUTPUT_FOLDER'], secure_filename(filename))
        if os.path.exists(file_path):
            return send_file(file_path, as_attachment=True, download_name=filename)
        else:
            return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/templates', methods=['GET'])
def get_templates():
    """Get available templates"""
    templates = {key: {'name': val['name']} for key, val in Config.TEMPLATES.items()}
    return jsonify(templates)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
