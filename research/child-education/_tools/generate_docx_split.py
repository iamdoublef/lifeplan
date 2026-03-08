"""
Generate multiple printable Word documents from the child-education research project.
Split by audience and purpose for easy printing.
"""
import re
import os
import markdown
from bs4 import BeautifulSoup, NavigableString
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
ANALYSIS_DIR = os.path.join(BASE_DIR, "analysis")
OUTPUT_DIR = os.path.join(BASE_DIR, "print")

# ── Document definitions ──────────────────────────────────────────
DOCUMENTS = {
    "01-理论基础（爸爸深度阅读）": {
        "subtitle": "理解高敏感特质的科学基础",
        "audience": "爸爸",
        "files": [
            ("D1 — HSC 科学基础：什么是高敏感", os.path.join(DATA_DIR, "d1-hsc-science.md")),
            ("孩子画像分析", os.path.join(DATA_DIR, "d1-child-profile-analysis.md")),
        ]
    },
    "02-策略与场景手册（爸爸参考）": {
        "subtitle": "教育策略、场景应对、常见陷阱",
        "audience": "爸爸",
        "files": [
            ("D2 — 教育策略体系", os.path.join(DATA_DIR, "d2-education-strategies.md")),
            ("D3 — 场景应对手册", os.path.join(DATA_DIR, "d3-scenario-playbook.md")),
            ("D4 — 常见陷阱与长期视角", os.path.join(DATA_DIR, "d4-pitfalls-and-longterm.md")),
        ]
    },
    "03-爸爸行动手册": {
        "subtitle": "全家协议 + 第一周计划 + 情绪管理工具箱",
        "audience": "爸爸（核心执行文档）",
        "files": [
            ("D10 — 全家行动协议", os.path.join(DATA_DIR, "d10-family-system-protocol.md")),
            ("第一周行动计划（全家版）", os.path.join(ANALYSIS_DIR, "week1-action-plan.md")),
            ("D6 — 父亲情绪管理工具箱", os.path.join(DATA_DIR, "d6-father-emotion-toolkit.md")),
        ]
    },
    "04-妈妈指南": {
        "subtitle": "简版操作指南",
        "audience": "妈妈",
        "files": [
            ("妈妈简版指南", os.path.join(DATA_DIR, "d11-mom-guide.md")),
        ]
    },
    "05-奶奶说明卡（大字版）": {
        "subtitle": "3件事 · 贴冰箱上",
        "audience": "奶奶",
        "large_font": True,
        "files": [
            ("奶奶说明卡", os.path.join(DATA_DIR, "d12-grandma-card.md")),
        ]
    },
    "06-专项工具（爸爸备查）": {
        "subtitle": "评估量表、老师沟通、发展里程碑",
        "audience": "爸爸",
        "files": [
            ("D5 — 专业评估指南", os.path.join(DATA_DIR, "d5-professional-assessment-guide.md")),
            ("D7 — 家庭情绪评估", os.path.join(DATA_DIR, "d7-family-assessment.md")),
            ("D8 — 老师沟通指南", os.path.join(DATA_DIR, "d8-teacher-communication.md")),
            ("D9 — 发展里程碑", os.path.join(DATA_DIR, "d9-development-milestones.md")),
        ]
    },
}

FONT_BODY = 'Microsoft YaHei'
FONT_HEADING = 'Microsoft YaHei'
FONT_CODE = 'Consolas'
COLOR_H1 = '1B4F72'
COLOR_H2 = '1A5276'
COLOR_H3 = '2E86C1'
COLOR_H4 = '5B5B5B'
COLOR_BODY = '333333'
COLOR_QUOTE = '555555'
COLOR_ACCENT = '2471A3'
COLOR_RULE = 'CCCCCC'
COLOR_RED = 'C0392B'
COLOR_TBL_HEADER = '1B4F72'
COLOR_TBL_ALT = 'EBF5FB'


def set_font_ea(element, font_name: str = FONT_BODY) -> None:
    """Set East Asian font on an element's rPr."""
    rpr = element.get_or_add_rPr()
    ea = rpr.find(qn('w:rFonts'))
    if ea is None:
        ea = rpr.makeelement(qn('w:rFonts'), {})
        rpr.insert(0, ea)
    ea.set(qn('w:eastAsia'), font_name)


def add_heading_border(heading_style, color_hex: str) -> None:
    """Add bottom border to heading style for visual separation."""
    ppr = heading_style.element.get_or_add_pPr()
    pbdr = ppr.makeelement(qn('w:pBdr'), {})
    bottom = pbdr.makeelement(qn('w:bottom'), {
        qn('w:val'): 'single',
        qn('w:sz'): '6',
        qn('w:space'): '4',
        qn('w:color'): color_hex,
    })
    pbdr.append(bottom)
    ppr.append(pbdr)


def setup_styles(doc: Document, large_font: bool = False) -> None:
    """Configure document styles with professional formatting."""
    base_size = 14 if large_font else 10
    
    # ── Normal body style ──
    style = doc.styles['Normal']
    style.font.name = FONT_BODY
    style.font.size = Pt(base_size)
    style.font.color.rgb = RGBColor.from_string(COLOR_BODY)
    style.paragraph_format.space_after = Pt(3)
    style.paragraph_format.space_before = Pt(1)
    style.paragraph_format.line_spacing = 1.25 if not large_font else 1.6
    set_font_ea(style.element)
    
    # ── Heading styles ──
    # H1: Chapter title — large, colored, with bottom border
    h1 = doc.styles['Heading 1']
    h1.font.name = FONT_HEADING
    h1.font.size = Pt(20 if large_font else 15)
    h1.font.bold = True
    h1.font.color.rgb = RGBColor.from_string(COLOR_H1)
    h1.paragraph_format.space_before = Pt(16)
    h1.paragraph_format.space_after = Pt(8)
    set_font_ea(h1.element)
    add_heading_border(h1, COLOR_H1)
    
    # H2: Section — medium, colored, with thin border
    h2 = doc.styles['Heading 2']
    h2.font.name = FONT_HEADING
    h2.font.size = Pt(16 if large_font else 12.5)
    h2.font.bold = True
    h2.font.color.rgb = RGBColor.from_string(COLOR_H2)
    h2.paragraph_format.space_before = Pt(12)
    h2.paragraph_format.space_after = Pt(6)
    set_font_ea(h2.element)
    add_heading_border(h2, COLOR_RULE)
    
    # H3: Subsection — colored, no border
    h3 = doc.styles['Heading 3']
    h3.font.name = FONT_HEADING
    h3.font.size = Pt(13 if large_font else 11)
    h3.font.bold = True
    h3.font.color.rgb = RGBColor.from_string(COLOR_H3)
    h3.paragraph_format.space_before = Pt(10)
    h3.paragraph_format.space_after = Pt(4)
    set_font_ea(h3.element)
    
    # H4: Minor heading — slightly larger than body
    h4 = doc.styles['Heading 4']
    h4.font.name = FONT_HEADING
    h4.font.size = Pt(12 if large_font else 10.5)
    h4.font.bold = True
    h4.font.color.rgb = RGBColor.from_string(COLOR_H4)
    h4.paragraph_format.space_before = Pt(8)
    h4.paragraph_format.space_after = Pt(3)
    set_font_ea(h4.element)


def add_cover(doc: Document, title: str, subtitle: str, audience: str, large_font: bool = False) -> None:
    """Add a simple cover page."""
    spacer_count = 4 if large_font else 6
    for _ in range(spacer_count):
        doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(title)
    run.font.size = Pt(32 if large_font else 24)
    run.font.bold = True
    run.font.color.rgb = RGBColor.from_string(COLOR_H1)
    run.font.name = FONT_BODY
    set_font_ea(run.element)
    
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(subtitle)
    run.font.size = Pt(16 if large_font else 12)
    run.font.color.rgb = RGBColor.from_string(COLOR_QUOTE)
    run.font.name = FONT_BODY
    set_font_ea(run.element)
    
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(f"适用对象：{audience}")
    run.font.size = Pt(12 if large_font else 10)
    run.font.color.rgb = RGBColor.from_string('808080')
    run.font.name = FONT_BODY
    set_font_ea(run.element)
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("2026年3月 · 第4版")
    run.font.size = Pt(10 if large_font else 9)
    run.font.color.rgb = RGBColor.from_string('AAAAAA')
    run.font.name = FONT_BODY
    set_font_ea(run.element)
    
    doc.add_page_break()


def add_run(paragraph, text: str, bold: bool = False, italic: bool = False,
            color: str = None, size: float = None, font: str = None) -> None:
    """Add a formatted run."""
    run = paragraph.add_run(text)
    run.font.name = font or FONT_BODY
    set_font_ea(run.element, font or FONT_BODY)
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
            add_run(paragraph, text, bold=in_bold, italic=in_italic)
        return
    
    tag = element.name
    new_bold = in_bold or tag in ('strong', 'b')
    new_italic = in_italic or tag in ('em', 'i')
    
    if tag == 'code':
        run = paragraph.add_run(element.get_text())
        run.font.name = FONT_CODE
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor.from_string(COLOR_RED)
        return
    
    if tag == 'a':
        # Just render link text
        for child in element.children:
            process_inline(child, paragraph, new_bold, new_italic)
        return
    
    for child in element.children:
        process_inline(child, paragraph, new_bold, new_italic)


def set_cell_shading(cell, color_hex: str) -> None:
    """Set background shading on a table cell."""
    tc_pr = cell._element.get_or_add_tcPr()
    shd = tc_pr.makeelement(qn('w:shd'), {
        qn('w:val'): 'clear', qn('w:color'): 'auto', qn('w:fill'): color_hex
    })
    tc_pr.append(shd)


def set_cell_margins(cell, top=40, bottom=40, left=80, right=80) -> None:
    """Set cell margins in twips."""
    tc_pr = cell._element.get_or_add_tcPr()
    tc_mar = tc_pr.makeelement(qn('w:tcMar'), {})
    for side, val in [('top', top), ('bottom', bottom), ('start', left), ('end', right)]:
        el = tc_mar.makeelement(qn(f'w:{side}'), {
            qn('w:w'): str(val), qn('w:type'): 'dxa'
        })
        tc_mar.append(el)
    tc_pr.append(tc_mar)


def add_table(doc: Document, table_elem, large_font: bool = False) -> None:
    """Convert HTML table to docx table with professional styling."""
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
    for r in rows_data:
        while len(r) < max_cols:
            r.append('')
    
    table = doc.add_table(rows=len(rows_data), cols=max_cols)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    # Enable auto-fit to content (Word will size columns by content)
    table.autofit = True
    tbl = table._tbl
    tbl_pr = tbl.tblPr
    # Set layout to autofit (not fixed)
    tbl_layout = tbl_pr.makeelement(qn('w:tblLayout'), {qn('w:type'): 'autofit'})
    tbl_pr.append(tbl_layout)
    
    cell_font_size = 12 if large_font else 9
    
    for i, row_data in enumerate(rows_data):
        for j, cell_text in enumerate(row_data):
            cell = table.cell(i, j)
            cell.text = ''
            set_cell_margins(cell, top=30, bottom=30, left=60, right=60)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.15
            
            run = p.add_run(cell_text)
            run.font.size = Pt(cell_font_size)
            run.font.name = FONT_BODY
            set_font_ea(run.element)
            
            if is_header[i]:
                run.bold = True
                run.font.color.rgb = RGBColor.from_string('FFFFFF')
                set_cell_shading(cell, COLOR_TBL_HEADER)
            elif i % 2 == 0:
                set_cell_shading(cell, COLOR_TBL_ALT)
    
    doc.add_paragraph()


def html_to_docx(doc: Document, html: str, heading_offset: int = 0, large_font: bool = False) -> None:
    """Convert HTML to docx content."""
    soup = BeautifulSoup(html, 'html.parser')
    
    for element in soup.children:
        if isinstance(element, NavigableString):
            text = str(element).strip()
            if text:
                doc.add_paragraph(text)
            continue
        
        tag = element.name
        
        if tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            level = int(tag[1]) + heading_offset
            level = min(level, 4)
            text = element.get_text(strip=True)
            if text:
                heading = doc.add_heading(text, level=level)
                # Ensure font is applied to runs
                for run in heading.runs:
                    run.font.name = FONT_HEADING
                    set_font_ea(run.element)
        
        elif tag == 'p':
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.25
            process_inline(element, p)
        
        elif tag == 'blockquote':
            for child in element.children:
                if isinstance(child, NavigableString):
                    text = str(child).strip()
                    if text:
                        p = doc.add_paragraph()
                        p.paragraph_format.left_indent = Cm(0.8)
                        p.paragraph_format.space_before = Pt(2)
                        p.paragraph_format.space_after = Pt(2)
                        add_run(p, '▎ ', color=COLOR_ACCENT, size=10)
                        add_run(p, text, color=COLOR_QUOTE, italic=True)
                elif child.name == 'p':
                    p = doc.add_paragraph()
                    p.paragraph_format.left_indent = Cm(0.8)
                    p.paragraph_format.space_before = Pt(2)
                    p.paragraph_format.space_after = Pt(2)
                    add_run(p, '▎ ', color=COLOR_ACCENT, size=10)
                    process_inline(child, p)
                    for run in p.runs[1:]:
                        if not run.font.color.rgb:
                            run.font.color.rgb = RGBColor.from_string(COLOR_QUOTE)
                elif child.name in ('ul', 'ol'):
                    for li in child.find_all('li', recursive=False):
                        p = doc.add_paragraph()
                        p.paragraph_format.left_indent = Cm(1.8)
                        add_run(p, '  • ', color=COLOR_ACCENT)
                        process_inline(li, p)
        
        elif tag in ('ul', 'ol'):
            for li_idx, li in enumerate(element.find_all('li', recursive=False)):
                if tag == 'ul':
                    p = doc.add_paragraph()
                    p.paragraph_format.left_indent = Cm(0.8)
                    p.paragraph_format.first_line_indent = Cm(-0.4)
                    p.paragraph_format.space_after = Pt(2)
                    p.paragraph_format.line_spacing = 1.2
                    add_run(p, '•  ')
                else:
                    p = doc.add_paragraph()
                    p.paragraph_format.left_indent = Cm(0.8)
                    p.paragraph_format.first_line_indent = Cm(-0.4)
                    p.paragraph_format.space_after = Pt(2)
                    p.paragraph_format.line_spacing = 1.2
                    add_run(p, f'{li_idx + 1}. ')
                process_inline(li, p)
        
        elif tag == 'table':
            add_table(doc, element, large_font)
        
        elif tag == 'hr':
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(8)
            add_run(p, '─' * 40, color=COLOR_RULE, size=8)
        
        elif tag == 'pre':
            code = element.get_text()
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.8)
            run = p.add_run(code)
            run.font.name = FONT_CODE
            run.font.size = Pt(8)
            run.font.color.rgb = RGBColor.from_string('2C3E50')


def process_file(doc: Document, title: str, filepath: str, large_font: bool = False) -> None:
    """Process a single markdown file."""
    if not os.path.exists(filepath):
        print(f"    ⚠ Missing: {filepath}")
        return
    
    with open(filepath, 'r', encoding='utf-8') as f:
        md_text = f.read()
    
    # Remove first H1 (we use our own heading)
    lines = md_text.split('\n')
    if lines and lines[0].startswith('# '):
        lines = lines[1:]
    md_text = '\n'.join(lines)
    
    doc.add_heading(title, level=1)
    
    html = markdown.markdown(md_text, extensions=['tables', 'fenced_code'])
    html_to_docx(doc, html, heading_offset=1, large_font=large_font)
    
    doc.add_page_break()


def create_document(name: str, config: dict) -> str:
    """Create a single document."""
    doc = Document()
    large_font = config.get('large_font', False)
    
    # Page setup
    for section in doc.sections:
        section.page_width = Cm(21)
        section.page_height = Cm(29.7)
        section.left_margin = Cm(2.2)
        section.right_margin = Cm(2.0)
        section.top_margin = Cm(2.0)
        section.bottom_margin = Cm(1.8)
    
    setup_styles(doc, large_font)
    
    # Clean title (remove parenthetical)
    clean_title = name.split('（')[0].strip() if '（' in name else name
    # Remove leading number prefix for cover
    cover_title = re.sub(r'^\d+-', '', clean_title).strip()
    
    add_cover(doc, cover_title, config['subtitle'], config['audience'], large_font)
    
    for title, filepath in config['files']:
        print(f"    📄 {title}")
        process_file(doc, title, filepath, large_font)
    
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, f"{name}.docx")
    doc.save(output_path)
    return output_path


def main() -> None:
    print("=" * 50)
    print("HSC教育策略 — 生成可打印文档")
    print("=" * 50)
    
    for name, config in DOCUMENTS.items():
        print(f"\n📘 {name}")
        path = create_document(name, config)
        size_kb = os.path.getsize(path) / 1024
        print(f"    ✅ {size_kb:.0f} KB → {path}")
    
    print(f"\n{'=' * 50}")
    print(f"✅ 全部完成！文件位置: {OUTPUT_DIR}")
    print(f"{'=' * 50}")


if __name__ == '__main__':
    main()
