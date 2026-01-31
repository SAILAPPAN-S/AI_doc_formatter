"""
Script to create sample before/after documents for demonstration
"""
from docx import Document
from docx.shared import Pt
import os

def create_sample_before():
    """Create a sample unformatted document"""
    doc = Document()
    
    # Unformatted title
    doc.add_paragraph("machine learning approaches for document analysis")
    
    # Unformatted authors
    doc.add_paragraph("john doe, jane smith, bob johnson")
    doc.add_paragraph("john.doe@university.edu, jane.smith@university.edu")
    
    # Unformatted abstract
    doc.add_paragraph("Abstract")
    doc.add_paragraph("This paper presents novel machine learning approaches for document analysis. We propose a comprehensive framework that combines deep learning techniques with traditional NLP methods. Our experiments show significant improvements over baseline approaches. The results demonstrate the effectiveness of our proposed method in various document analysis tasks.")
    
    # Unformatted sections
    doc.add_paragraph("INTRODUCTION")
    doc.add_paragraph("Document analysis is a critical task in information processing. Traditional methods have limitations in handling complex document structures. Recent advances in machine learning have opened new possibilities.")
    
    doc.add_paragraph("METHODOLOGY")
    doc.add_paragraph("Our approach consists of three main components: feature extraction, model training, and evaluation. We use convolutional neural networks for feature extraction.")
    
    doc.add_paragraph("2.1 Data Collection")
    doc.add_paragraph("We collected a dataset of 10,000 documents from various sources. The dataset includes academic papers, reports, and articles.")
    
    doc.add_paragraph("RESULTS")
    doc.add_paragraph("Our experiments show that the proposed method achieves 95% accuracy, which is 10% higher than baseline methods. The results are consistent across different document types.")
    
    # Add a simple table
    table = doc.add_table(rows=3, cols=3)
    table.rows[0].cells[0].text = "Method"
    table.rows[0].cells[1].text = "Accuracy"
    table.rows[0].cells[2].text = "F1-Score"
    table.rows[1].cells[0].text = "Baseline"
    table.rows[1].cells[1].text = "85%"
    table.rows[1].cells[2].text = "0.82"
    table.rows[2].cells[0].text = "Proposed"
    table.rows[2].cells[1].text = "95%"
    table.rows[2].cells[2].text = "0.94"
    
    doc.add_paragraph("CONCLUSION")
    doc.add_paragraph("We have presented a novel approach for document analysis. Future work will focus on extending the method to handle more complex document structures.")
    
    doc.add_paragraph("References")
    doc.add_paragraph("[1] Smith, J. (2020). Document Processing Techniques. Journal of Computing, 15(3), 123-145.")
    doc.add_paragraph("[2] Doe, J. (2021). Machine Learning for NLP. Conference on AI, 45-52.")
    doc.add_paragraph("[3] Johnson, B. (2022). Deep Learning Applications. IEEE Transactions, 30(2), 200-215.")
    
    # Save
    os.makedirs('samples', exist_ok=True)
    doc.save('samples/sample_before.docx')
    print("Created sample_before.docx")

def create_sample_after():
    """Create a sample formatted document (IEEE style)"""
    from docx.shared import Inches
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    
    doc = Document()
    
    # Set margins (IEEE style)
    section = doc.sections[0]
    section.top_margin = Inches(0.75)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(0.625)
    section.right_margin = Inches(0.625)
    
    # Formatted title
    title_para = doc.add_paragraph()
    title_run = title_para.add_run("Machine Learning Approaches for Document Analysis")
    title_run.font.name = 'Times New Roman'
    title_run.font.size = Pt(24)
    title_run.bold = True
    title_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_para.space_after = Pt(12)
    
    # Formatted authors
    author_para = doc.add_paragraph()
    author_run = author_para.add_run("John Doe, Jane Smith, Bob Johnson")
    author_run.font.name = 'Times New Roman'
    author_run.font.size = Pt(10)
    author_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    author_para.space_after = Pt(12)
    
    # Formatted abstract
    abstract_heading = doc.add_paragraph()
    abstract_heading_run = abstract_heading.add_run("Abstract")
    abstract_heading_run.font.name = 'Times New Roman'
    abstract_heading_run.font.size = Pt(12)
    abstract_heading_run.bold = True
    abstract_heading.space_after = Pt(6)
    
    abstract_para = doc.add_paragraph()
    abstract_run = abstract_para.add_run("This paper presents novel machine learning approaches for document analysis. We propose a comprehensive framework that combines deep learning techniques with traditional NLP methods. Our experiments show significant improvements over baseline approaches. The results demonstrate the effectiveness of our proposed method in various document analysis tasks.")
    abstract_run.font.name = 'Times New Roman'
    abstract_run.font.size = Pt(9)
    abstract_run.italic = True
    abstract_para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    abstract_para.space_after = Pt(12)
    
    # Formatted sections
    intro_heading = doc.add_paragraph()
    intro_heading_run = intro_heading.add_run("I. INTRODUCTION")
    intro_heading_run.font.name = 'Times New Roman'
    intro_heading_run.font.size = Pt(12)
    intro_heading_run.bold = True
    intro_heading.space_before = Pt(12)
    intro_heading.space_after = Pt(6)
    
    intro_para = doc.add_paragraph()
    intro_run = intro_para.add_run("Document analysis is a critical task in information processing. Traditional methods have limitations in handling complex document structures. Recent advances in machine learning have opened new possibilities.")
    intro_run.font.name = 'Times New Roman'
    intro_run.font.size = Pt(10)
    intro_para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    intro_para.space_after = Pt(6)
    
    method_heading = doc.add_paragraph()
    method_heading_run = method_heading.add_run("II. METHODOLOGY")
    method_heading_run.font.name = 'Times New Roman'
    method_heading_run.font.size = Pt(12)
    method_heading_run.bold = True
    method_heading.space_before = Pt(12)
    method_heading.space_after = Pt(6)
    
    method_para = doc.add_paragraph()
    method_run = method_para.add_run("Our approach consists of three main components: feature extraction, model training, and evaluation. We use convolutional neural networks for feature extraction.")
    method_run.font.name = 'Times New Roman'
    method_run.font.size = Pt(10)
    method_para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    method_para.space_after = Pt(6)
    
    sub_heading = doc.add_paragraph()
    sub_heading_run = sub_heading.add_run("A. Data Collection")
    sub_heading_run.font.name = 'Times New Roman'
    sub_heading_run.font.size = Pt(10)
    sub_heading_run.bold = True
    sub_heading.space_after = Pt(6)
    
    sub_para = doc.add_paragraph()
    sub_run = sub_para.add_run("We collected a dataset of 10,000 documents from various sources. The dataset includes academic papers, reports, and articles.")
    sub_run.font.name = 'Times New Roman'
    sub_run.font.size = Pt(10)
    sub_para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    sub_para.space_after = Pt(6)
    
    results_heading = doc.add_paragraph()
    results_heading_run = results_heading.add_run("III. RESULTS")
    results_heading_run.font.name = 'Times New Roman'
    results_heading_run.font.size = Pt(12)
    results_heading_run.bold = True
    results_heading.space_before = Pt(12)
    results_heading.space_after = Pt(6)
    
    results_para = doc.add_paragraph()
    results_run = results_para.add_run("Our experiments show that the proposed method achieves 95% accuracy, which is 10% higher than baseline methods. The results are consistent across different document types.")
    results_run.font.name = 'Times New Roman'
    results_run.font.size = Pt(10)
    results_para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    results_para.space_after = Pt(6)
    
    # Formatted table
    table_caption = doc.add_paragraph()
    caption_run = table_caption.add_run("TABLE I")
    caption_run.font.name = 'Times New Roman'
    caption_run.font.size = Pt(9)
    caption_run.italic = True
    table_caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
    table_caption.space_after = Pt(6)
    
    table = doc.add_table(rows=3, cols=3)
    table.style = 'Light Grid Accent 1'
    table.rows[0].cells[0].text = "Method"
    table.rows[0].cells[1].text = "Accuracy"
    table.rows[0].cells[2].text = "F1-Score"
    table.rows[1].cells[0].text = "Baseline"
    table.rows[1].cells[1].text = "85%"
    table.rows[1].cells[2].text = "0.82"
    table.rows[2].cells[0].text = "Proposed"
    table.rows[2].cells[1].text = "95%"
    table.rows[2].cells[2].text = "0.94"
    
    # Format table cells
    for row in table.rows:
        for cell in row.cells:
            for para in cell.paragraphs:
                for run in para.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(9)
    
    doc.add_paragraph()  # Spacing after table
    
    conclusion_heading = doc.add_paragraph()
    conclusion_heading_run = conclusion_heading.add_run("IV. CONCLUSION")
    conclusion_heading_run.font.name = 'Times New Roman'
    conclusion_heading_run.font.size = Pt(12)
    conclusion_heading_run.bold = True
    conclusion_heading.space_before = Pt(12)
    conclusion_heading.space_after = Pt(6)
    
    conclusion_para = doc.add_paragraph()
    conclusion_run = conclusion_para.add_run("We have presented a novel approach for document analysis. Future work will focus on extending the method to handle more complex document structures.")
    conclusion_run.font.name = 'Times New Roman'
    conclusion_run.font.size = Pt(10)
    conclusion_para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    conclusion_para.space_after = Pt(6)
    
    # Formatted references
    ref_heading = doc.add_paragraph()
    ref_heading_run = ref_heading.add_run("REFERENCES")
    ref_heading_run.font.name = 'Times New Roman'
    ref_heading_run.font.size = Pt(12)
    ref_heading_run.bold = True
    ref_heading.space_before = Pt(12)
    ref_heading.space_after = Pt(6)
    
    ref1 = doc.add_paragraph()
    ref1_run = ref1.add_run("[1] J. Smith, \"Document Processing Techniques,\" Journal of Computing, vol. 15, no. 3, pp. 123-145, 2020.")
    ref1_run.font.name = 'Times New Roman'
    ref1_run.font.size = Pt(9)
    ref1.paragraph_format.left_indent = Inches(0.25)
    ref1.paragraph_format.hanging_indent = Inches(0.25)
    ref1.space_after = Pt(3)
    
    ref2 = doc.add_paragraph()
    ref2_run = ref2.add_run("[2] J. Doe, \"Machine Learning for NLP,\" in Proc. Conference on AI, 2021, pp. 45-52.")
    ref2_run.font.name = 'Times New Roman'
    ref2_run.font.size = Pt(9)
    ref2.paragraph_format.left_indent = Inches(0.25)
    ref2.paragraph_format.hanging_indent = Inches(0.25)
    ref2.space_after = Pt(3)
    
    ref3 = doc.add_paragraph()
    ref3_run = ref3.add_run("[3] B. Johnson, \"Deep Learning Applications,\" IEEE Transactions, vol. 30, no. 2, pp. 200-215, 2022.")
    ref3_run.font.name = 'Times New Roman'
    ref3_run.font.size = Pt(9)
    ref3.paragraph_format.left_indent = Inches(0.25)
    ref3.paragraph_format.hanging_indent = Inches(0.25)
    ref3.space_after = Pt(3)
    
    # Save
    os.makedirs('samples', exist_ok=True)
    doc.save('samples/sample_after_ieee.docx')
    print("Created sample_after_ieee.docx")

if __name__ == '__main__':
    create_sample_before()
    create_sample_after()
