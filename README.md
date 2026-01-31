# AI-Driven Document Formatter

An intelligent software tool that converts unformatted DOCX manuscripts into publication-ready formatted documents using AI-driven analysis and predefined journal/conference templates.

## Features

- **Automatic Structure Detection**: AI-powered analysis to identify document sections (title, abstract, headings, paragraphs, tables, figures, references)
- **Template-Based Formatting**: Apply predefined formatting rules from journal/conference templates
- **Comprehensive Element Handling**: Correctly formats titles, author details, abstracts, headings, paragraphs, tables, figures, captions, and references
- **Page Layout Management**: Automatic application of margins, headers/footers, and page numbering
- **Export Options**: Output formatted DOCX (PDF optional)

## Architecture

### System Components

1. **Document Parser**: Extracts content and structure from input DOCX
2. **AI Analyzer**: Uses AI to identify document elements and their roles
3. **Template Engine**: Applies formatting rules based on selected template
4. **Formatter**: Applies styles, layouts, and formatting to document elements
5. **Export Module**: Generates formatted DOCX output

### Workflow

```
Input DOCX → Parse Content → AI Analysis → Template Selection → Format Application → Export Formatted DOCX
```

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Web Interface

```bash
python app.py
```

Navigate to `http://localhost:5000` to access the web interface.

### API Usage

```python
from formatter import DocumentFormatter

formatter = DocumentFormatter()
formatted_doc = formatter.format_document('input.docx', template='ieee')
formatted_doc.save('output.docx')
```

## Templates

The system supports multiple journal/conference templates:
- IEEE
- ACM
- Springer
- Custom templates

## Sample Files

See `samples/` directory for before/after examples.
