# Sample Documents

This directory contains sample before/after documents demonstrating the AI Document Formatter capabilities.

## Files

- **sample_before.docx**: Unformatted manuscript example
  - No consistent formatting
  - Mixed case titles
  - No proper section hierarchy
  - Unformatted tables
  - Inconsistent references

- **sample_after_ieee.docx**: Formatted output using IEEE template
  - Properly formatted title (centered, 24pt, bold)
  - Formatted author information
  - Structured abstract with heading
  - Hierarchical section headings (I., II., III., A., B., etc.)
  - Formatted tables with captions
  - Properly formatted references with hanging indent
  - Correct margins and page layout

## Usage

To generate these samples, run:

```bash
python3 samples/create_sample.py
```

## Key Differences

### Before (Unformatted)
- Title: lowercase, no formatting
- Sections: ALL CAPS, no hierarchy
- Abstract: No heading, no formatting
- Tables: Basic structure, no styling
- References: Simple list, no formatting

### After (Formatted - IEEE)
- Title: Centered, 24pt Times New Roman, Bold
- Sections: Roman numerals (I., II., III.), proper hierarchy
- Abstract: Heading + italic content, justified
- Tables: Styled with captions
- References: Hanging indent, consistent formatting
- Page margins: IEEE standard (0.75" top, 1.0" bottom, 0.625" sides)
