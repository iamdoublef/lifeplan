"""
Generate a printable Word document from the child-education research project.
Uses python-docx + markdown + beautifulsoup4.
"""
import re
import os
import markdown
from bs4 import BeautifulSoup, NavigableString
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
ANALYSIS_DIR = os.path.join(BASE_DIR, "analysis")

# Document structure: (section_title, file_path, is_part_header)
DOCUMENT_SECTIONS = [
    # Part 1
    ("PART", "第一部分：理解孩子", None),
    ("D1 — HSC 科学基础", os.path.join(DATA_DIR, "d1-hsc-science.md"), False),
    ("D0 — 孩子画像分析", os.path.join(DATA_DIR, "d1-child-profile-analysis.md"), False),
    # Part 2
    ("PART", "第二部分：教育策略", None),
    ("D2 — 教育策略体系", os.path.join(DATA_DIR, "d2-education-strategies.md"), False),
    ("D3 — 场景应对手册", os.path.join(DATA_DIR, "d3-scenario-playbook.md"), False),
    ("D4 — 常见陷阱与长期视角", os.path.join(DATA_DIR, "d4-pitfalls-and-longterm.md"), False),
    # Part 3
    ("PART", "第三部分：全家行动方案", None),
    ("D10 — 全家行动协议", os.path.join(DATA_DIR, "d10-family-system-protocol.md"), False),
    ("第一周行动计划", os.path.join(ANALYSIS_DIR, "week1-action-plan.md"), False),
    ("D11 — 妈妈简版指南", os.path.join(DATA_DIR, "d11-mom-guide.md"), False),
    ("D12 — 奶奶说明卡", os.path.join(DATA_DIR, "d12-grandma-card.md"), False),
    # Part 4
    ("PART", "第四部分：专项工具", None),
    ("D5 — 专业评估指南", os.path.join(DATA_DIR, "d5-professional-assessment-guide.md"), False),
    ("D6 — 父亲情绪管理工具箱", os.path.join(DATA_DIR, "d6-father-emotion-toolkit.md"), False),
    ("D7 — 家庭情绪评估", os.path.join(DATA_DIR, "d7-family-assessment.md"), False),
    ("D8 — 老师沟通指南", os.path.join(DATA_DIR, "d8-teacher-communication.md"), False),
    ("D9 — 发展里程碑", os.path.join(DATA_DIR, "d9-development-milestones.md"), False),
]


def setup_styles(doc: Document) -> None:
    """Configure document styles for Chinese text."""
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Microsoft YaHei'
    font.size = Pt(10.5)
    # Set East Asian font
    rpr = style.element.get_or_add_rPr()
    ea = rpr.find(qn('w:rFonts'))
    if ea is None:
        ea = rpr.makeelement(qn('w:rFonts'), {})
        rpr.insert(0, ea)
    ea.set(qn('w:eastAsia'), 'Microsoft YaHei')

    # Heading styles
    for level, size, color in [(1, 18, '1A5276'), (2, 14, '2E86C1'), (3, 12, '2874A6'), (4, 11, '3498DB')]:
        heading_style = doc.styles[f'Heading {level}']
        heading_style.font.name = 'Microsoft YaHei'
        heading_style.font.size = Pt(size)
        heading_style.font.bold = True
        heading_style.font.color.rgb = RGBColor.from_string(color)
        h_rpr = heading_style.element.get_or_add_rPr()
        h_ea = h_rpr.find(qn('w:rFonts'))
        if h_ea is None:
            h_ea = h_rpr.makeelement(qn('w:rFonts'), {})
            h_rpr.insert(0, h_ea)
        h_ea.set(qn('w:eastAsia'), 'Microsoft YaHei')


def add_cover_page(doc: Document) -> None:
    """Add a cover page."""
    for _ in range(6):
        doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("高敏感儿童教育策略\n完整参考手册")
    run.font.size = Pt(28)
    run.font.bold = True
    run.font.color.rgb = RGBColor.from_string('1A5276')
    run.font.name = 'Microsoft YaHei'
    
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("适用对象：7岁男孩，小学一年级，外向型高敏感特质")
    run.font.size = Pt(12)
    run.font.color.rgb = RGBColor.from_string('566573')
    run.font.name = 'Microsoft YaHei'
    
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("2026年3月 · 第4版（含4轮专家审查修复）")
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor.from_string('808080')
    run.font.name = 'Microsoft YaHei'
    
    doc.add_page_break()


def add_part_header(doc: Document, title: str) -> None:
    """Add a part divider page."""
    for _ in range(8):
        doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(title)
    run.font.size = Pt(24)
    run.font.bold = True
    run.font.color.rgb = RGBColor.from_string('1A5276')
    run.font.name = 'Microsoft YaHei'
    
    doc.add_page_break()


def parse_markdown_to_html(md_text: str) -> str:
    """Convert markdown to HTML."""
    extensions = ['tables', 'fenced_code']
    return markdown.markdown(md_text, extensions=extensions)


def add_run_with_formatting(paragraph, text: str, bold: bool = False, italic: bool = False, 
                           color: str = None, size: int = None) -> None:
    """Add a formatted run to a paragraph."""
    run = paragraph.add_run(text)
    run.font.name = 'Microsoft YaHei'
    rpr = run.element.get_or_add_rPr()
    ea = rpr.find(qn('w:rFonts'))
    if ea is None:
        ea = rpr.makeelement(qn('w:rFonts'), {})
        rpr.insert(0, ea)
    ea.set(qn('w:eastAsia'), 'Microsoft YaHei')
    
    if bold:
        run.bold = True
    if italic:
        run.italic = True
    if color:
        run.font.color.rgb = RGBColor.from_string(color)
    if size:
        run.font.size = Pt(size)


def process_inline(element, paragraph, in_bold=False, in_italic=False) -> None:
    """Recursively process inline HTML elements into docx runs."""
    if isinstance(element, NavigableString):
        text = str(element)
        if text.strip() or text == ' ':
            add_run_with_formatting(paragraph, text, bold=in_bold, italic=in_italic)
        return
    
    tag = element.name
    new_bold = in_bold or tag in ('strong', 'b')
    new_italic = in_italic or tag in ('em', 'i')
    
    if tag == 'code':
        run = paragraph.add_run(element.get_text())
        run.font.name = 'Consolas'
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor.from_string('C0392B')
        return
    
    for child in element.children:
        process_inline(child, paragraph, new_bold, new_italic)


def add_table_to_doc(doc: Document, table_elem) -> None:
    """Convert an HTML table to a docx table."""
    rows_data = []
    is_header = []
    
    for row in table_elem.find_all('tr'):
        cells = row.find_all(['th', 'td'])
        row_data = [cell.get_text(strip=True) for cell in cells]
        is_header.append(any(cell.name == 'th' for cell in cells))
        rows_data.append(row_data)
    
    if not rows_data:
        return
    
    max_cols = max(len(r) for r in rows_data)
    # Pad rows
    for r in rows_data:
        while len(r) < max_cols:
            r.append('')
    
    table = doc.add_table(rows=len(rows_data), cols=max_cols)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    for i, row_data in enumerate(rows_data):
        for j, cell_text in enumerate(row_data):
            cell = table.cell(i, j)
            cell.text = ''
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            
            run = p.add_run(cell_text)
            run.font.size = Pt(9)
            run.font.name = 'Microsoft YaHei'
            rpr = run.element.get_or_add_rPr()
            ea = rpr.find(qn('w:rFonts'))
            if ea is None:
                ea = rpr.makeelement(qn('w:rFonts'), {})
                rpr.insert(0, ea)
            ea.set(qn('w:eastAsia'), 'Microsoft YaHei')
            
            if is_header[i]:
                run.bold = True
                # Header shading
                shading = cell._element.get_or_add_tcPr()
                shading_elem = shading.makeelement(qn('w:shd'), {
                    qn('w:val'): 'clear',
                    qn('w:color'): 'auto',
                    qn('w:fill'): 'D5E8F0'
                })
                shading.append(shading_elem)
    
    doc.add_paragraph()  # spacing after table


def html_to_docx(doc: Document, html: str, heading_offset: int = 0) -> None:
    """Convert HTML content to docx paragraphs."""
    soup = BeautifulSoup(html, 'html.parser')
    
    for element in soup.children:
        if isinstance(element, NavigableString):
            text = str(element).strip()
            if text:
                doc.add_paragraph(text)
            continue
        
        tag = element.name
        
        # Headings
        if tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            level = int(tag[1]) + heading_offset
            level = min(level, 4)  # docx max heading level we use
            # Skip the first h1 (file title) — we already added our own heading
            text = element.get_text(strip=True)
            if text:
                doc.add_heading(text, level=level)
        
        # Paragraphs
        elif tag == 'p':
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(6)
            process_inline(element, p)
        
        # Blockquotes
        elif tag == 'blockquote':
            for child in element.children:
                if isinstance(child, NavigableString):
                    text = str(child).strip()
                    if text:
                        p = doc.add_paragraph(style='List Bullet')
                        add_run_with_formatting(p, text, color='566573')
                elif child.name == 'p':
                    p = doc.add_paragraph()
                    p.paragraph_format.left_indent = Cm(1)
                    # Add a vertical bar indicator
                    run = p.add_run('│ ')
                    run.font.color.rgb = RGBColor.from_string('3498DB')
                    run.font.name = 'Microsoft YaHei'
                    process_inline(child, p)
                    # Color the entire paragraph text
                    for run in p.runs[1:]:
                        run.font.color.rgb = RGBColor.from_string('566573')
        
        # Lists
        elif tag in ('ul', 'ol'):
            for li in element.find_all('li', recursive=False):
                style = 'List Bullet' if tag == 'ul' else 'List Number'
                p = doc.add_paragraph(style=style)
                process_inline(li, p)
        
        # Tables
        elif tag == 'table':
            add_table_to_doc(doc, element)
        
        # Horizontal rules
        elif tag == 'hr':
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run('─' * 40)
            run.font.color.rgb = RGBColor.from_string('D5D8DC')
            run.font.size = Pt(8)
        
        # Pre/code blocks
        elif tag == 'pre':
            code = element.get_text()
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(1)
            run = p.add_run(code)
            run.font.name = 'Consolas'
            run.font.size = Pt(8.5)
            run.font.color.rgb = RGBColor.from_string('2C3E50')


def process_file(doc: Document, title: str, filepath: str) -> None:
    """Process a single markdown file into the document."""
    if not os.path.exists(filepath):
        print(f"  ⚠ Skipping missing file: {filepath}")
        return
    
    with open(filepath, 'r', encoding='utf-8') as f:
        md_text = f.read()
    
    # Remove the first H1 line (we use our own title)
    lines = md_text.split('\n')
    if lines and lines[0].startswith('# '):
        lines = lines[1:]
    md_text = '\n'.join(lines)
    
    # Add section heading
    doc.add_heading(title, level=1)
    
    # Convert and add
    html = parse_markdown_to_html(md_text)
    html_to_docx(doc, html, heading_offset=1)
    
    # Page break after each section
    doc.add_page_break()


def main() -> None:
    doc = Document()
    
    # Page setup
    for section in doc.sections:
        section.page_width = Cm(21)  # A4
        section.page_height = Cm(29.7)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(2)
        section.top_margin = Cm(2)
        section.bottom_margin = Cm(2)
    
    setup_styles(doc)
    add_cover_page(doc)
    
    for entry in DOCUMENT_SECTIONS:
        if entry[0] == "PART":
            print(f"📘 {entry[1]}")
            add_part_header(doc, entry[1])
        else:
            title, filepath, _ = entry
            print(f"  📄 {title}")
            process_file(doc, title, filepath)
    
    output_path = os.path.join(BASE_DIR, "HSC教育策略完整参考手册.docx")
    doc.save(output_path)
    print(f"\n✅ 文档已生成: {output_path}")


if __name__ == '__main__':
    main()
