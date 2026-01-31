# Quick Start Guide

Get started with the AI Document Formatter in 5 minutes!

## Prerequisites Check

```bash
python3 --version  # Should be 3.8 or higher
pip3 --version     # Should be installed
```

## Installation

```bash
# 1. Install dependencies
pip3 install -r requirements.txt

# 2. Create directories (optional - auto-created)
mkdir -p uploads outputs

# 3. Run the application
python3 app.py
```

## Using the Web Interface

1. **Open Browser**: Navigate to `http://localhost:5000`

2. **Upload Document**: 
   - Click "Choose File" or drag and drop a DOCX file
   - Supported format: `.docx` files

3. **Select Template**:
   - Choose from IEEE, ACM, or Springer templates
   - Each template applies different formatting rules

4. **Format Document**:
   - Click "Format Document" button
   - Wait for processing (usually 5-10 seconds)

5. **Download Result**:
   - Click "Download Formatted Document"
   - Your formatted DOCX will be saved

## Using the API

### Python Example

```python
from formatter import DocumentFormatter

# Create formatter instance
formatter = DocumentFormatter()

# Format document
formatted_doc = formatter.format_document(
    input_path='input.docx',
    template='ieee',  # or 'acm', 'springer'
    output_path='output.docx'
)
```

### Command Line Example

```bash
# Using Python directly
python3 -c "
from formatter import DocumentFormatter
f = DocumentFormatter()
f.format_document('input.docx', 'ieee', 'output.docx')
"
```

## Sample Documents

Generate sample before/after documents:

```bash
# First install dependencies
pip3 install -r requirements.txt

# Then generate samples
python3 samples/create_sample.py
```

This creates:
- `samples/sample_before.docx` - Unformatted example
- `samples/sample_after_ieee.docx` - Formatted IEEE example

## What Gets Formatted?

The system automatically:

✅ **Detects and formats:**
- Document title (centered, bold, large font)
- Author information
- Abstract section
- Section headings (with hierarchy)
- Body paragraphs
- Tables (with captions)
- References (with hanging indent)

✅ **Applies:**
- Correct page margins
- Font styles and sizes
- Line spacing
- Alignment (justified/left/center)
- Headers and footers
- Page numbering

## Troubleshooting

### "Module not found" error
```bash
pip3 install -r requirements.txt
```

### Port 5000 already in use
Edit `app.py` and change the port number in the last line.

### File upload fails
- Ensure file is `.docx` format
- Check file size (max 16MB)
- Verify file is not corrupted

## Next Steps

- Read [ARCHITECTURE.md](ARCHITECTURE.md) for system design
- Check [TEMPLATE_RULES.md](TEMPLATE_RULES.md) for formatting details
- See [INSTALLATION.md](INSTALLATION.md) for advanced setup

## Support

For issues or questions:
1. Check the documentation files
2. Review sample documents in `samples/`
3. Examine the code comments
