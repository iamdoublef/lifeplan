"""
Generate printable场景卡片 (scene cards) for posting around the house.
Each card fits on a single page, large font, designed for quick reference in the moment.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "print", "cards")

FONT = 'Microsoft YaHei'
FONT_CODE = 'Consolas'


def set_ea(element, font_name=FONT):
    rpr = element.get_or_add_rPr()
    ea = rpr.find(qn('w:rFonts'))
    if ea is None:
        ea = rpr.makeelement(qn('w:rFonts'), {})
        rpr.insert(0, ea)
    ea.set(qn('w:eastAsia'), font_name)


def add_run(p, text, size=14, bold=False, color=None, italic=False):
    run = p.add_run(text)
    run.font.name = FONT
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    set_ea(run.element)
    if color:
        run.font.color.rgb = RGBColor.from_string(color)
    return run


def add_border_bottom(paragraph, color='CCCCCC'):
    ppr = paragraph._element.get_or_add_pPr()
    pbdr = ppr.makeelement(qn('w:pBdr'), {})
    bottom = pbdr.makeelement(qn('w:bottom'), {
        qn('w:val'): 'single', qn('w:sz'): '4',
        qn('w:space'): '4', qn('w:color'): color,
    })
    pbdr.append(bottom)
    ppr.append(pbdr)


def add_shading(paragraph, color):
    ppr = paragraph._element.get_or_add_pPr()
    shd = ppr.makeelement(qn('w:shd'), {
        qn('w:val'): 'clear', qn('w:color'): 'auto', qn('w:fill'): color
    })
    ppr.append(shd)


def set_cell_shading(cell, color_hex):
    tc_pr = cell._element.get_or_add_tcPr()
    shd = tc_pr.makeelement(qn('w:shd'), {
        qn('w:val'): 'clear', qn('w:color'): 'auto', qn('w:fill'): color_hex
    })
    tc_pr.append(shd)


def new_doc():
    doc = Document()
    for section in doc.sections:
        section.page_width = Cm(21)
        section.page_height = Cm(29.7)
        section.left_margin = Cm(1.5)
        section.right_margin = Cm(1.5)
        section.top_margin = Cm(1.5)
        section.bottom_margin = Cm(1.5)
    style = doc.styles['Normal']
    style.font.name = FONT
    style.font.size = Pt(11)
    style.paragraph_format.space_after = Pt(2)
    style.paragraph_format.space_before = Pt(0)
    style.paragraph_format.line_spacing = 1.15
    set_ea(style.element)
    return doc


def card_title(doc, icon, title, location, bg_color='1B4F72'):
    """Top banner with icon + title + location tag."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(1)
    add_shading(p, bg_color)
    add_run(p, f'  {icon}  {title}  ', size=18, bold=True, color='FFFFFF')

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(4)
    add_run(p2, f'📍 贴在：{location}', size=9, color='888888', italic=True)


def section_heading(doc, text, color='1B4F72'):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    add_run(p, text, size=12, bold=True, color=color)
    add_border_bottom(p, color)


def bullet(doc, text, indent=0.5, size=11):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(indent)
    p.paragraph_format.first_line_indent = Cm(-0.3)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing = 1.1
    add_run(p, '• ', size=size)
    add_run(p, text, size=size)


def quote_box(doc, text, bg='EBF5FB'):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.3)
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    add_shading(p, bg)
    add_run(p, f'  💬  {text}', size=10, color='2C3E50', italic=True)


def do_dont_table(doc, items):
    """items: list of (wrong, right) tuples."""
    table = doc.add_table(rows=len(items) + 1, cols=2)
    table.style = 'Table Grid'
    table.autofit = True
    tbl = table._tbl
    tbl_pr = tbl.tblPr
    tbl_layout = tbl_pr.makeelement(qn('w:tblLayout'), {qn('w:type'): 'autofit'})
    tbl_pr.append(tbl_layout)

    # Header
    for j, header in enumerate(['❌ 不要这样做', '✅ 换成这样']):
        cell = table.cell(0, j)
        cell.text = ''
        run = cell.paragraphs[0].add_run(header)
        run.font.size = Pt(10)
        run.font.name = FONT
        run.bold = True
        run.font.color.rgb = RGBColor.from_string('FFFFFF')
        set_ea(run.element)
        set_cell_shading(cell, '2C3E50')

    for i, (wrong, right) in enumerate(items):
        for j, text in enumerate([wrong, right]):
            cell = table.cell(i + 1, j)
            cell.text = ''
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            run = p.add_run(text)
            run.font.size = Pt(9.5)
            run.font.name = FONT
            set_ea(run.element)
            if i % 2 == 0:
                set_cell_shading(cell, 'F8F9FA')

    doc.add_paragraph()


def footer(doc, text='少说两句，他反而好得快。'):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    add_shading(p, 'FEF9E7')
    add_run(p, f'  ⭐ {text}  ', size=11, bold=True, color='B7950B')


# ══════════════════════════════════════════════════════
# CARD DEFINITIONS
# ══════════════════════════════════════════════════════

def card_morning(doc):
    """Card 1: Morning routine — bedroom / hallway."""
    card_title(doc, '🌅', '早晨起床卡', '卧室门口 / 走廊')

    section_heading(doc, '分步操作')
    bullet(doc, '提前 15 分钟进房间，轻轻坐在床边，摸摸头')
    bullet(doc, '说："爸爸来了。不用马上起来。"等 1-2 分钟')
    bullet(doc, '用选择代替命令："先穿袜子还是先喝口水？"')
    bullet(doc, '时间可视化："长针到 6 我们出门"（指时钟）')
    bullet(doc, '如果卡住："今天早上起来有点难，对吧？我们一步一步来。"')

    section_heading(doc, '绝对不做', color='C0392B')
    do_dont_table(doc, [
        ('"快起来！要迟到了！"（反复喊）', '"现在X点X分了，我们X点出门。"'),
        ('掀被子 / 突然开大灯', '慢慢拉开一点窗帘让光线进来'),
        ('"你怎么每天都这样！"', '"今天先坐起来就行。"'),
        ('"再不起来就不送你了"', '"你准备好了告诉我。"'),
    ])

    section_heading(doc, '时间表')
    bullet(doc, '7:10  进房间，温和唤醒')
    bullet(doc, '7:15  选衣服（前一晚已选好）')
    bullet(doc, '7:20  刷牙吃早饭')
    bullet(doc, '7:50  到点出门（没吃完带走）')

    footer(doc, '他不是懒——是大脑需要更长启动时间。给他10分钟缓冲，省掉30分钟拉扯。')


def card_homework(doc):
    """Card 2: Homework — study desk area."""
    card_title(doc, '📝', '写作业卡', '书桌旁边', bg_color='2E86C1')

    section_heading(doc, '启动三步法')
    bullet(doc, '先"充电" 15-30 分钟：吃点心+自由活动（不马上写）')
    bullet(doc, '拆解："今天有 3 样。你想先做哪个？"')
    bullet(doc, '微目标："先写第一行，写完休息一下。"')

    section_heading(doc, '过程中')
    bullet(doc, '在旁边做自己的事（不盯着看），需要时再帮忙')
    bullet(doc, '完成一小块就认可："第一行写完了，感觉怎样？"')
    bullet(doc, '他擦了又写：不评价。"橡皮就是用来擦的。"')

    section_heading(doc, '绝对不做', color='C0392B')
    do_dont_table(doc, [
        ('坐旁边一直盯着', '在同一房间做自己的事'),
        ('"这么简单都不会？"', '"这题有点难，我们一起看看。"'),
        ('不停催"快写快写"', '用计时器："试试 10 分钟能写多少？"'),
        ('"写不完不准吃饭"', '"作业 X 点前完成就有故事时间。"'),
    ])

    quote_box(doc, '他不是不想写——是怕写不好。降低"第一步"的门槛是关键。')

    footer(doc, '完成 > 完美。先写完，再说好不好。')


def card_meltdown(doc):
    """Card 3: Emotional meltdown — living room / fridge."""
    card_title(doc, '😭', '情绪崩溃急救卡', '客厅 / 冰箱', bg_color='E74C3C')

    section_heading(doc, '他崩溃了（大哭/尖叫/摔东西）')
    bullet(doc, '第一步：不说话。蹲下来，和他一样高。')
    bullet(doc, '第二步：命名感受："你现在很难过/很生气。"')
    bullet(doc, '第三步：给他选择："你想我抱你，还是想自己待一会儿？"')
    bullet(doc, '第四步：等。不催不哄不讲道理。等他哭完。')
    bullet(doc, '第五步：哭完后才问："现在好一点了吗？想和我说说吗？"')

    section_heading(doc, '如果是你失控了（吼了/摔了）', color='C0392B')
    p = doc.add_paragraph()
    add_run(p, '修复五步：', size=13, bold=True)
    bullet(doc, '① 离开 15 分钟，深呼吸')
    bullet(doc, '② 回来，蹲下去看着他："爸爸冷静好了。"')
    bullet(doc, '③ 承认："刚才爸爸吼了你，是爸爸不对。"')
    bullet(doc, '④ 划清责任："不是你的错。是爸爸没管好脾气。"（不加"但是"）')
    bullet(doc, '⑤ 张开双臂："可以抱抱你吗？"（他不要就不强求）')

    quote_box(doc, '当天睡前再说一次："今天爸爸做得不好，但不管怎样爸爸都爱你。"', bg='FDEDEC')

    footer(doc, '情绪是信号，不是问题。接住他的情绪，比纠正他的行为更重要。')


def card_bedtime(doc):
    """Card 4: Bedtime routine — bedroom door."""
    card_title(doc, '🌙', '睡前流程卡', '卧室门口 / 床头', bg_color='6C3483')

    section_heading(doc, '标准流程（20:30-21:30）')
    bullet(doc, '20:30  洗澡（不催，让他慢慢来）')
    bullet(doc, '20:50  预告："今天读 2 个故事。"（提前说清数量）')
    bullet(doc, '20:55  读故事（专属陪伴时间）')
    bullet(doc, '21:15  聊天缓冲 10 分钟："今天什么最开心？"')
    bullet(doc, '21:25  仪式化关灯：拥抱→"我爱你，明天见"→拍背 1 分钟')

    section_heading(doc, '他听完故事发脾气？')
    quote_box(doc, '不是无理取闹。故事 = 一天中唯一 100% 关注的时刻。"故事完了" = "你又不看我了"')
    bullet(doc, '不说"再闹就不读了"——会让他明天更焦虑')
    bullet(doc, '命名："你不想故事结束，还想爸爸陪着。我理解。"')
    bullet(doc, '给安全感："明天还有故事时间，每天都有。"')
    bullet(doc, '身体接触：拍背、握手')

    footer(doc, '关键：在"故事结束"和"要求睡觉"之间加 10 分钟聊天缓冲。')


def card_grandma(doc):
    """Card 5: Grandma card — fridge (large font)."""
    card_title(doc, '👵', '奶奶三件事', '冰箱', bg_color='D4AC0D')

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    add_run(p, '只需要做到 3 件事：', size=14, bold=True, color='2C3E50')

    section_heading(doc, '1. 催了 2 遍不动 → 走开')
    p = doc.add_paragraph()
    add_run(p, '他不是不听话，是脑子转得慢。越催越不动。', size=12)
    p = doc.add_paragraph()
    add_run(p, '说了 2 遍之后，去忙自己的事。', size=13, bold=True, color='1B4F72')
    quote_box(doc, '您走开不是不管他——是给他的大脑留时间转弯。', bg='FEF9E7')

    section_heading(doc, '2. 做错事 → 一次只说 1 个')
    p = doc.add_paragraph()
    add_run(p, '洒了牛奶又没收拾又弄脏衣服——', size=12)
    add_run(p, '只说第一件。', size=13, bold=True, color='C0392B')
    p = doc.add_paragraph()
    add_run(p, '"牛奶洒了，用抹布擦一下。"——其他的事等下次。', size=12)

    section_heading(doc, '3. 哭/发脾气 → 走开，让爸妈处理')
    p = doc.add_paragraph()
    add_run(p, '不用说"别哭了"、"男孩子要坚强"。走开就行。他哭完自己会好。', size=12)

    footer(doc, '少说两句，他反而好得快。')


def card_door(doc):
    """Card 6: Leaving house — front door / shoe cabinet."""
    card_title(doc, '🚪', '出门前提醒卡', '玄关 / 鞋柜', bg_color='117A65')

    section_heading(doc, '出门前 5 分钟')
    bullet(doc, '预告："还有 5 分钟我们出门。"')
    bullet(doc, '不催第二遍。用时钟："长针到 X 就出发。"')
    bullet(doc, '到了时间就走——没吃完的带走路上吃。')

    section_heading(doc, '禁止的话')
    bullet(doc, '❌ "快点快点快点！要迟到了！"')
    bullet(doc, '❌ "你怎么总是最慢的？"')
    bullet(doc, '❌ "再不走我自己走了！"')

    section_heading(doc, '替代话术')
    quote_box(doc, '"现在7点45了，我们7点50出门。你还需要什么？"')
    quote_box(doc, '"鞋子穿好了吗？需要帮忙吗？"')

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    add_run(p, '原则：', size=13, bold=True)
    bullet(doc, '描述事实（"X 点了"），不制造焦虑（"要迟到了"）')
    bullet(doc, '给选择（"你还需要什么？"），不下命令')
    bullet(doc, '到点就走，温和但坚定')

    footer(doc, '准时出门的秘密不是催得更快，而是提前足够久。')


# ══════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════

CARDS = [
    ('卡1-早晨起床', card_morning),
    ('卡2-写作业', card_homework),
    ('卡3-情绪崩溃急救', card_meltdown),
    ('卡4-睡前流程', card_bedtime),
    ('卡5-奶奶三件事', card_grandma),
    ('卡6-出门提醒', card_door),
]


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print('=' * 50)
    print('HSC 场景卡片生成')
    print('=' * 50)

    # Also generate an all-in-one version
    all_doc = new_doc()

    for name, builder in CARDS:
        doc = new_doc()
        builder(doc)
        path = os.path.join(OUTPUT_DIR, f'{name}.docx')
        doc.save(path)
        size_kb = os.path.getsize(path) / 1024
        print(f'  ✅ {name}.docx  ({size_kb:.0f} KB)')

        # Also add to all-in-one
        builder(all_doc)
        all_doc.add_page_break()

    all_path = os.path.join(OUTPUT_DIR, '全部卡片合集.docx')
    all_doc.save(all_path)
    size_kb = os.path.getsize(all_path) / 1024
    print(f'  ✅ 全部卡片合集.docx  ({size_kb:.0f} KB)')

    print(f'\n{"=" * 50}')
    print(f'✅ 完成！文件位置: {OUTPUT_DIR}')
    print(f'{"=" * 50}')


if __name__ == '__main__':
    main()
