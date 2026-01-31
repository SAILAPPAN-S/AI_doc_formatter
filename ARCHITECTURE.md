# System Architecture and Workflow

## Overview

The AI-Driven Document Formatter is designed to automatically convert unformatted DOCX manuscripts into publication-ready documents using AI-powered analysis and template-based formatting.

## System Architecture

### Component Diagram

```
┌─────────────────┐
│  Web Interface  │
│   (Flask App)   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Document Parser │
│  (python-docx)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  AI Analyzer    │
│ (Structure Det.)│
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Template Engine │
│  (Config Rules) │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Formatter     │
│  (Style Apply)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Export Module  │
│  (DOCX Output)  │
└─────────────────┘
```

## Workflow

### 1. Document Upload
- User uploads unformatted DOCX file via web interface
- File is validated and stored temporarily
- User selects formatting template (IEEE, ACM, Springer)

### 2. Document Parsing
- Input DOCX is parsed using `python-docx` library
- Extracts:
  - All paragraphs and their text content
  - Tables and their structure
  - Images/figures
  - Existing formatting (if any)

### 3. AI-Powered Analysis
The AI Analyzer identifies document structure:

**Title Detection:**
- First non-empty paragraph
- Length and formatting heuristics
- Optional AI enhancement

**Author Detection:**
- Pattern matching for email addresses
- Affiliation keywords
- Common author line formats

**Abstract Detection:**
- Keyword search ("Abstract", "Summary")
- Location-based heuristics (typically after title/authors)
- Length validation (100-500 words typical)

**Section Identification:**
- Heading detection via:
  - Style names (Heading 1, Heading 2, etc.)
  - Bold formatting
  - Numbering patterns (1., 1.1, etc.)
  - ALL CAPS patterns
- Hierarchical level determination
- Content association

**Table Detection:**
- Direct extraction from DOCX tables
- Caption identification (preceding/following paragraphs)
- Structure analysis (rows, columns)

**Figure Detection:**
- Image relationship extraction
- Caption pattern matching
- Position tracking

**Reference Detection:**
- "References" or "Bibliography" keyword search
- Numbering pattern recognition ([1], 1., etc.)
- Format validation

### 4. Template Application
- Selected template configuration is loaded
- Template defines:
  - Page margins (top, bottom, left, right)
  - Font family and sizes
  - Heading styles (levels 1, 2, 3)
  - Paragraph formatting
  - Line spacing
  - Header/footer requirements
  - Page numbering rules

### 5. Formatting Application
For each identified element:

**Title:**
- Apply template font and size
- Center alignment (if specified)
- Bold formatting
- Appropriate spacing

**Authors:**
- Format author names
- Center alignment (if specified)
- Affiliation handling

**Abstract:**
- Add "Abstract" heading
- Format content with specified style
- Italic formatting (if required)
- Justified alignment

**Sections:**
- Apply heading styles based on level
- Format content paragraphs
- Apply line spacing
- Maintain hierarchy

**Tables:**
- Copy table structure
- Apply table styles
- Format cell content
- Add captions

**References:**
- Format reference list
- Apply hanging indent
- Number formatting
- Consistent styling

**Page Layout:**
- Set margins according to template
- Add headers (if required)
- Add footers with page numbers
- Section breaks if needed

### 6. Export
- Generate formatted DOCX file
- Save to output directory
- Provide download link to user

## Technology Stack

### Core Libraries
- **python-docx**: DOCX file manipulation
- **Flask**: Web framework for user interface
- **OpenAI API** (optional): Enhanced AI analysis
- **python-dotenv**: Environment configuration

### Template System
- JSON-based configuration
- Extensible template definitions
- Easy addition of new templates

## Formatting Logic

### Rule-Based Detection
Primary method uses heuristics:
- Position-based (title is first paragraph)
- Pattern matching (email addresses, numbering)
- Formatting cues (bold, font size)
- Length validation

### AI Enhancement (Optional)
When OpenAI API key is available:
- Enhanced structure detection
- Better context understanding
- Improved element classification

## Template Rules

### IEEE Template
- Margins: 0.75" top, 1.0" bottom, 0.625" sides
- Font: Times New Roman, 10pt
- Title: 24pt, bold, centered
- Abstract: 9pt, italic
- Headings: 12pt (H1), 10pt (H2)
- Line spacing: Single
- Page numbering: Yes

### ACM Template
- Margins: 0.75" all sides
- Font: Times New Roman, 10pt
- Title: 18pt, bold
- Abstract: 9pt
- Headings: 12pt (H1), 11pt (H2)
- Line spacing: Single
- Page numbering: Yes

### Springer Template
- Margins: 1.0" all sides
- Font: Times New Roman, 11pt
- Title: 16pt, bold
- Abstract: 10pt, italic
- Headings: 14pt (H1), 12pt (H2)
- Line spacing: 1.15
- Page numbering: Yes

## Scalability Considerations

### Performance
- Efficient DOCX parsing
- Minimal memory footprint
- Fast template application

### Extensibility
- Easy template addition
- Pluggable AI analyzers
- Custom formatting rules

### Error Handling
- Graceful degradation
- User-friendly error messages
- Validation at each step

## Future Enhancements

1. **Enhanced AI Analysis**: Deeper content understanding
2. **PDF Export**: Direct PDF generation
3. **Batch Processing**: Multiple file handling
4. **Custom Templates**: User-defined templates
5. **Citation Formatting**: Automatic citation style application
6. **Figure Captioning**: AI-generated captions
7. **Reference Validation**: Check reference completeness
