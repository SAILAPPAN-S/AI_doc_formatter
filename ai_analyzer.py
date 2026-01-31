"""
AI-driven content analysis module for identifying document structure and elements
"""
import re
from typing import Dict, List, Tuple
from docx import Document
from docx.shared import Pt
import openai
import os

class AIAnalyzer:
    """Analyzes document content to identify structure and elements"""
    
    def __init__(self):
        self.api_key = os.environ.get('OPENAI_API_KEY')
        if self.api_key:
            openai.api_key = self.api_key
    
    def analyze_document(self, doc: Document) -> Dict:
        """
        Analyzes the document and returns structured information about its content
        
        Returns:
            Dictionary with identified elements:
            - title: str
            - authors: List[str]
            - abstract: str
            - sections: List[Dict] (with headings and content)
            - tables: List[Dict]
            - figures: List[Dict]
            - references: List[str]
        """
        # Extract raw text
        paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
        
        # Use rule-based analysis (can be enhanced with AI)
        analysis = {
            'title': self._identify_title(paragraphs),
            'authors': self._identify_authors(paragraphs),
            'abstract': self._identify_abstract(paragraphs),
            'sections': self._identify_sections(doc),
            'tables': self._identify_tables(doc),
            'figures': self._identify_figures(doc),
            'references': self._identify_references(paragraphs)
        }
        
        # Enhance with AI if API key is available
        if self.api_key:
            analysis = self._enhance_with_ai(paragraphs, analysis)
        
        return analysis
    
    def _identify_title(self, paragraphs: List[str]) -> str:
        """Identify the title (usually first non-empty paragraph)"""
        if not paragraphs:
            return ""
        
        # Title is typically the first paragraph, often short and may be in caps
        title = paragraphs[0]
        
        # Check if it looks like a title (not too long, may have specific formatting)
        if len(title) < 200 and len(title.split()) < 20:
            return title
        
        return ""
    
    def _identify_authors(self, paragraphs: List[str]) -> List[str]:
        """Identify author information"""
        authors = []
        
        # Look for patterns like "Author1, Author2" or "Author1 and Author2"
        for para in paragraphs[:5]:  # Check first few paragraphs
            # Pattern matching for author lines
            if re.search(r'@|email|university|institute|department', para, re.IGNORECASE):
                # Extract names before email/affiliation
                parts = re.split(r'[@,;]', para)
                if parts:
                    potential_authors = [p.strip() for p in parts if p.strip() and len(p.strip()) < 100]
                    if potential_authors:
                        authors.extend(potential_authors[:5])  # Limit to 5 authors
                        break
        
        # If no authors found, check second paragraph (common location)
        if not authors and len(paragraphs) > 1:
            second_para = paragraphs[1]
            if len(second_para) < 200:
                authors = [second_para]
        
        return authors if authors else ["Author Name"]
    
    def _identify_abstract(self, paragraphs: List[str]) -> str:
        """Identify abstract section"""
        abstract_keywords = ['abstract', 'summary']
        
        for i, para in enumerate(paragraphs):
            para_lower = para.lower()
            if any(keyword in para_lower for keyword in abstract_keywords):
                # Abstract usually follows the keyword
                if i + 1 < len(paragraphs):
                    return paragraphs[i + 1]
                return para.replace('Abstract', '').replace('ABSTRACT', '').strip()
        
        # If no explicit abstract, check for typical abstract location (after title/authors)
        if len(paragraphs) > 3:
            potential_abstract = paragraphs[2] if len(paragraphs[2]) > 50 else paragraphs[3]
            if len(potential_abstract) > 100 and len(potential_abstract) < 500:
                return potential_abstract
        
        return ""
    
    def _identify_sections(self, doc: Document) -> List[Dict]:
        """Identify document sections with headings and content"""
        sections = []
        current_section = None
        
        for para in doc.paragraphs:
            text = para.text.strip()
            if not text:
                continue
            
            # Check if paragraph is a heading (bold, larger font, or specific patterns)
            is_heading = (
                para.style.name.startswith('Heading') or
                para.runs and para.runs[0].bold or
                re.match(r'^\d+\.?\s+[A-Z]', text) or  # Numbered headings
                re.match(r'^[A-Z][A-Z\s]+$', text[:50])  # ALL CAPS headings
            )
            
            if is_heading:
                if current_section:
                    sections.append(current_section)
                current_section = {
                    'heading': text,
                    'level': self._determine_heading_level(para, text),
                    'content': []
                }
            elif current_section:
                current_section['content'].append(text)
            else:
                # Content before first heading
                if not sections:
                    sections.append({
                        'heading': 'Introduction',
                        'level': 1,
                        'content': [text]
                    })
                else:
                    sections[-1]['content'].append(text)
        
        if current_section:
            sections.append(current_section)
        
        return sections
    
    def _determine_heading_level(self, para, text: str) -> int:
        """Determine heading level (1, 2, 3, etc.)"""
        # Check style
        if 'Heading 1' in para.style.name or 'Heading1' in para.style.name:
            return 1
        if 'Heading 2' in para.style.name or 'Heading2' in para.style.name:
            return 2
        if 'Heading 3' in para.style.name or 'Heading3' in para.style.name:
            return 3
        
        # Check numbering pattern
        match = re.match(r'^(\d+)\.', text)
        if match:
            num = int(match.group(1))
            if num < 10:
                return 1
            elif num < 100:
                return 2
            else:
                return 3
        
        # Default based on formatting
        if para.runs:
            font_size = para.runs[0].font.size
            if font_size and font_size > Pt(14):
                return 1
            elif font_size and font_size > Pt(12):
                return 2
        
        return 1
    
    def _identify_tables(self, doc: Document) -> List[Dict]:
        """Identify tables in the document"""
        tables = []
        for i, table in enumerate(doc.tables):
            table_data = {
                'index': i,
                'rows': len(table.rows),
                'cols': len(table.columns) if table.rows else 0,
                'caption': self._find_table_caption(doc, i)
            }
            tables.append(table_data)
        return tables
    
    def _find_table_caption(self, doc: Document, table_index: int) -> str:
        """Find caption for a table (usually "Table X:" before or after)"""
        # This is a simplified version - would need more sophisticated logic
        return f"Table {table_index + 1}"
    
    def _identify_figures(self, doc: Document) -> List[Dict]:
        """Identify figures and images in the document"""
        figures = []
        # Check for images in document
        for rel in doc.part.rels.values():
            if "image" in rel.target_ref:
                figures.append({
                    'index': len(figures),
                    'caption': f"Figure {len(figures) + 1}"
                })
        return figures
    
    def _identify_references(self, paragraphs: List[str]) -> List[str]:
        """Identify reference section"""
        references = []
        in_references = False
        
        for para in paragraphs:
            para_lower = para.lower()
            if 'reference' in para_lower or 'bibliography' in para_lower:
                in_references = True
                continue
            
            if in_references:
                # References are typically numbered or formatted lists
                if re.match(r'^\[\d+\]|^\d+\.|^\[', para):
                    references.append(para)
                elif len(para) > 20:  # Likely a reference entry
                    references.append(para)
        
        return references
    
    def _enhance_with_ai(self, paragraphs: List[str], analysis: Dict) -> Dict:
        """Enhance analysis using AI (OpenAI API)"""
        if not self.api_key:
            return analysis
        
        try:
            # Create prompt for AI analysis
            text_sample = '\n'.join(paragraphs[:20])  # First 20 paragraphs
            
            prompt = f"""Analyze this academic document and identify:
1. Title (first line or clearly marked)
2. Authors (names and affiliations)
3. Abstract (explicit section or first substantial paragraph)
4. Main sections and their hierarchy
5. References section

Document text:
{text_sample[:2000]}

Provide a JSON structure with these elements."""
            
            # Note: This is a placeholder - actual implementation would call OpenAI API
            # For now, return the rule-based analysis
            return analysis
            
        except Exception as e:
            print(f"AI enhancement failed: {e}")
            return analysis
