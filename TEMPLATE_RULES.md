# Template Formatting Rules

This document describes the formatting rules applied by each template.

## IEEE Template

### Page Layout
- Top margin: 0.75 inches
- Bottom margin: 1.0 inches
- Left margin: 0.625 inches
- Right margin: 0.625 inches

### Typography
- Font family: Times New Roman
- Base font size: 10pt
- Line spacing: Single (1.0)

### Title
- Font size: 24pt
- Style: Bold
- Alignment: Center
- Spacing after: 12pt

### Author Information
- Font size: 10pt
- Alignment: Center
- Spacing after: 12pt

### Abstract
- Heading: "Abstract" (12pt, bold)
- Content: 9pt, italic
- Alignment: Justified
- Spacing after: 12pt

### Headings
- Level 1 (Main sections): 12pt, bold, Roman numerals (I., II., III.)
- Level 2 (Subsections): 10pt, bold, letters (A., B., C.)
- Spacing before: 12pt (Level 1), 6pt (Level 2)
- Spacing after: 6pt

### Paragraphs
- Font size: 10pt
- Alignment: Justified
- Spacing after: 6pt

### Tables
- Style: Light Grid Accent 1
- Font size: 9pt
- Caption: 9pt, italic, centered
- Format: "TABLE I", "TABLE II", etc.

### References
- Heading: "REFERENCES" (12pt, bold)
- Font size: 9pt
- Format: [1], [2], [3], etc.
- Hanging indent: 0.25 inches
- Left indent: 0.25 inches
- Spacing between: 3pt

### Headers/Footers
- Enabled: Yes
- Page numbering: Yes (centered in footer)

## ACM Template

### Page Layout
- All margins: 0.75 inches

### Typography
- Font family: Times New Roman
- Base font size: 10pt
- Line spacing: Single (1.0)

### Title
- Font size: 18pt
- Style: Bold
- Alignment: Left

### Author Information
- Font size: 10pt
- Alignment: Left

### Abstract
- Heading: "Abstract" (12pt, bold)
- Content: 9pt
- Alignment: Left

### Headings
- Level 1: 12pt, bold
- Level 2: 11pt, bold

### Paragraphs
- Font size: 10pt
- Alignment: Left

### Headers/Footers
- Enabled: No
- Page numbering: Yes

## Springer Template

### Page Layout
- All margins: 1.0 inches

### Typography
- Font family: Times New Roman
- Base font size: 11pt
- Line spacing: 1.15

### Title
- Font size: 16pt
- Style: Bold
- Alignment: Left

### Author Information
- Font size: 11pt
- Alignment: Left

### Abstract
- Heading: "Abstract" (14pt, bold)
- Content: 10pt, italic
- Alignment: Left

### Headings
- Level 1: 14pt, bold
- Level 2: 12pt, bold

### Paragraphs
- Font size: 11pt
- Alignment: Left

### Headers/Footers
- Enabled: Yes
- Page numbering: Yes

## Custom Template Creation

To create a custom template, add an entry to `config.py`:

```python
'custom': {
    'name': 'Custom Template Name',
    'margins': {'top': 1.0, 'bottom': 1.0, 'left': 1.0, 'right': 1.0},
    'font': {'name': 'Times New Roman', 'size': 11},
    'title': {'font_size': 18, 'bold': True, 'alignment': 'center'},
    'author': {'font_size': 11, 'alignment': 'center'},
    'abstract': {'font_size': 10, 'italic': True},
    'heading1': {'font_size': 14, 'bold': True},
    'heading2': {'font_size': 12, 'bold': True},
    'paragraph': {'font_size': 11, 'alignment': 'left'},
    'line_spacing': 1.0,
    'page_numbering': True,
    'header_footer': True
}
```

## Formatting Logic

### Element Detection Priority

1. **Title**: First non-empty paragraph, typically < 200 characters
2. **Authors**: Paragraphs containing email addresses
3. **Abstract**: Paragraph containing "Abstract" keyword or first substantial paragraph after authors
4. **Sections**: Detected by:
   - Style names (Heading 1, Heading 2, etc.)
   - Bold formatting
   - Numbering patterns (1., 1.1, etc.)
   - ALL CAPS text
5. **Tables**: Direct extraction from DOCX table objects
6. **References**: Section following "References" or "Bibliography" keyword

### Formatting Application Order

1. Page setup (margins)
2. Title formatting
3. Author formatting
4. Abstract formatting
5. Section formatting (recursive for nested sections)
6. Table formatting
7. Reference formatting
8. Header/footer addition
