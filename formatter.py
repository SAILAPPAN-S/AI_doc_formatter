"""
Main document formatting module
"""
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.section import WD_SECTION
from typing import Dict, Optional, List
from ai_analyzer import AIAnalyzer
from config import Config

class DocumentFormatter:
    """Main class for formatting documents"""
    
    def __init__(self):
        self.analyzer = AIAnalyzer()
        self.config = Config()
    
    def format_document(self, input_path: str, template: str = 'ieee', output_path: Optional[str] = None) -> Document:
        """
        Format a document according to the specified template
        
        Args:
            input_path: Path to input DOCX file
            template: Template name (ieee, acm, springer)
            output_path: Optional output path (if None, returns document object)
        
        Returns:
            Formatted Document object
        """
        # Load input document
        doc = Document(input_path)
        
        # Analyze document structure
        analysis = self.analyzer.analyze_document(doc)
        
        # Get template configuration
        template_config = self.config.TEMPLATES.get(template, self.config.TEMPLATES['ieee'])
        
        # Create new formatted document
        formatted_doc = Document()
        
        # Apply page setup
        self._apply_page_setup(formatted_doc, template_config)
        
        # Format title
        if analysis['title']:
            self._format_title(formatted_doc, analysis['title'], template_config)
        
        # Format authors
        if analysis['authors']:
            self._format_authors(formatted_doc, analysis['authors'], template_config)
        
        # Format abstract
        if analysis['abstract']:
            self._format_abstract(formatted_doc, analysis['abstract'], template_config)
        
        # Format sections
        self._format_sections(formatted_doc, analysis['sections'], template_config)
        
        # Format tables
        self._format_tables(formatted_doc, doc, analysis['tables'], template_config)
        
        # Format references
        if analysis['references']:
            self._format_references(formatted_doc, analysis['references'], template_config)
        
        # Add headers and footers
        if template_config.get('header_footer'):
            self._add_headers_footers(formatted_doc, template_config)
        
        # Save if output path provided
        if output_path:
            formatted_doc.save(output_path)
        
        return formatted_doc
    
    def _apply_page_setup(self, doc: Document, config: Dict):
        """Apply page margins and setup"""
        section = doc.sections[0]
        margins = config['margins']
        section.top_margin = Inches(margins['top'])
        section.bottom_margin = Inches(margins['bottom'])
        section.left_margin = Inches(margins['left'])
        section.right_margin = Inches(margins['right'])
    
    def _format_title(self, doc: Document, title: str, config: Dict):
        """Format document title"""
        title_config = config['title']
        para = doc.add_paragraph()
        run = para.add_run(title)
        
        run.font.name = config['font']['name']
        run.font.size = Pt(title_config['font_size'])
        run.bold = title_config.get('bold', False)
        
        if title_config.get('alignment') == 'center':
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Add spacing after title
        para.space_after = Pt(12)
    
    def _format_authors(self, doc: Document, authors: List[str], config: Dict):
        """Format author information"""
        author_config = config['author']
        para = doc.add_paragraph()
        
        author_text = ', '.join(authors) if isinstance(authors, list) else str(authors)
        run = para.add_run(author_text)
        
        run.font.name = config['font']['name']
        run.font.size = Pt(author_config['font_size'])
        
        if author_config.get('alignment') == 'center':
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        para.space_after = Pt(12)
    
    def _format_abstract(self, doc: Document, abstract: str, config: Dict):
        """Format abstract section"""
        # Abstract heading
        heading_para = doc.add_paragraph()
        heading_run = heading_para.add_run('Abstract')
        heading_run.font.name = config['font']['name']
        heading_run.font.size = Pt(config['heading1']['font_size'])
        heading_run.bold = True
        heading_para.space_after = Pt(6)
        
        # Abstract content
        abstract_config = config['abstract']
        para = doc.add_paragraph()
        run = para.add_run(abstract)
        
        run.font.name = config['font']['name']
        run.font.size = Pt(abstract_config['font_size'])
        run.italic = abstract_config.get('italic', False)
        
        para.space_after = Pt(12)
        para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY if config['paragraph'].get('alignment') == 'justify' else WD_ALIGN_PARAGRAPH.LEFT
    
    def _format_sections(self, doc: Document, sections: List[Dict], config: Dict):
        """Format document sections"""
        for section in sections:
            # Format heading
            heading_para = doc.add_paragraph()
            heading_run = heading_para.add_run(section['heading'])
            
            level = section.get('level', 1)
            if level == 1:
                heading_config = config['heading1']
            elif level == 2:
                heading_config = config['heading2']
            else:
                heading_config = config['heading2']  # Default for level 3+
            
            heading_run.font.name = config['font']['name']
            heading_run.font.size = Pt(heading_config['font_size'])
            heading_run.bold = heading_config.get('bold', True)
            
            heading_para.space_before = Pt(12) if level == 1 else Pt(6)
            heading_para.space_after = Pt(6)
            
            # Format content paragraphs
            for content_text in section['content']:
                para = doc.add_paragraph()
                run = para.add_run(content_text)
                
                run.font.name = config['font']['name']
                run.font.size = Pt(config['paragraph']['font_size'])
                
                if config['paragraph'].get('alignment') == 'justify':
                    para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                
                para.space_after = Pt(6)
                para.line_spacing_rule = WD_LINE_SPACING.SINGLE
    
    def _format_tables(self, doc: Document, source_doc: Document, tables: List[Dict], config: Dict):
        """Format tables from source document"""
        for table_info in tables:
            # Add table caption
            caption_para = doc.add_paragraph()
            caption_run = caption_para.add_run(table_info['caption'])
            caption_run.font.name = config['font']['name']
            caption_run.font.size = Pt(9)
            caption_run.italic = True
            caption_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            caption_para.space_after = Pt(6)
            
            # Copy table from source document
            source_table = source_doc.tables[table_info['index']]
            new_table = doc.add_table(rows=len(source_table.rows), cols=len(source_table.columns))
            new_table.style = 'Light Grid Accent 1'
            
            for i, row in enumerate(source_table.rows):
                for j, cell in enumerate(row.cells):
                    new_table.rows[i].cells[j].text = cell.text
                    # Format table cells
                    for para in new_table.rows[i].cells[j].paragraphs:
                        for run in para.runs:
                            run.font.name = config['font']['name']
                            run.font.size = Pt(9)
            
            doc.add_paragraph()  # Spacing after table
    
    def _format_references(self, doc: Document, references: List[str], config: Dict):
        """Format references section"""
        # References heading
        heading_para = doc.add_paragraph()
        heading_run = heading_para.add_run('References')
        heading_run.font.name = config['font']['name']
        heading_run.font.size = Pt(config['heading1']['font_size'])
        heading_run.bold = True
        heading_para.space_before = Pt(12)
        heading_para.space_after = Pt(6)
        
        # Format each reference
        for ref in references:
            para = doc.add_paragraph()
            run = para.add_run(ref)
            run.font.name = config['font']['name']
            run.font.size = Pt(9)
            para.space_after = Pt(3)
            para.paragraph_format.left_indent = Inches(0.25)
            para.paragraph_format.hanging_indent = Inches(0.25)
    
    def _add_headers_footers(self, doc: Document, config: Dict):
        """Add headers and footers to document"""
        section = doc.sections[0]
        
        # Header
        header = section.header
        header_para = header.paragraphs[0]
        header_para.text = ""  # Can be customized
        
        # Footer with page numbers
        footer = section.footer
        footer_para = footer.paragraphs[0]
        footer_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Add page number (simplified - actual implementation would use fields)
        footer_run = footer_para.add_run('Page ')
        footer_run.font.size = Pt(9)
        # Note: Actual page numbering requires field codes which is more complex
