# Installation Guide

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## Step-by-Step Installation

### 1. Clone or Navigate to Project Directory

```bash
cd /home/sailappan/Projects/ai_doc
```

### 2. Create Virtual Environment (Recommended)

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables (Optional)

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key (optional, for enhanced AI analysis):

```
OPENAI_API_KEY=your_api_key_here
```

### 5. Create Required Directories

The application will create these automatically, but you can create them manually:

```bash
mkdir -p uploads outputs samples
```

### 6. Generate Sample Documents (Optional)

```bash
python3 samples/create_sample.py
```

### 7. Run the Application

```bash
python3 app.py
```

The web interface will be available at `http://localhost:5000`

## Troubleshooting

### ModuleNotFoundError

If you encounter `ModuleNotFoundError`, ensure:
- Virtual environment is activated
- Dependencies are installed: `pip install -r requirements.txt`

### Port Already in Use

If port 5000 is already in use, edit `app.py` and change the port:

```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5000 to 5001
```

### Permission Errors

Ensure the application has write permissions for `uploads/` and `outputs/` directories:

```bash
chmod -R 755 uploads outputs
```

## Testing the Installation

1. Start the application: `python3 app.py`
2. Open browser to `http://localhost:5000`
3. Upload a DOCX file
4. Select a template
5. Click "Format Document"
6. Download the formatted output

## Production Deployment

For production deployment:

1. Set `FLASK_ENV=production` in `.env`
2. Set `FLASK_DEBUG=False`
3. Use a production WSGI server (e.g., Gunicorn)
4. Configure proper security settings
5. Set up proper file storage (not local filesystem)
