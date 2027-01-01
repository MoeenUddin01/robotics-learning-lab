#!/usr/bin/env python3
"""Render the lab's Markdown subset into four revision PDFs with ReportLab."""
from html import escape
import os
from pathlib import Path
import re
import textwrap

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    HRFlowable, Paragraph, Preformatted, SimpleDocTemplate, Spacer, Table, TableStyle,
)

ROOT = Path(__file__).resolve().parents[1]
REVISION = ROOT / 'courses/01-mastering-ros2-part1/revision'
REMOTE = 'https://github.com/MoeenUddin01/robotics-learning-lab/blob/main/'
DOCUMENTS = {
    'complete-revision-guide.md': 'ROS2_Part1_Complete_Revision_Guide.pdf',
    'commands-cheatsheet.md': 'ROS2_Commands_Cheat_Sheet.pdf',
    'interview-questions.md': 'ROS2_Interview_Questions.pdf',
    'practical-index.md': 'ROS2_Part1_Practical_Index.pdf',
}
FONT_DIR = Path(os.environ.get('LAB_PDF_FONT_DIR', '/usr/share/fonts/truetype/dejavu'))
for name, filename in [('Lab', 'DejaVuSans.ttf'), ('LabBold', 'DejaVuSans-Bold.ttf'),
                       ('LabMono', 'DejaVuSansMono.ttf')]:
    path = FONT_DIR / filename
    if not path.is_file():
        raise SystemExit(f'Missing font {path}; install fonts-dejavu-core or set LAB_PDF_FONT_DIR.')
    pdfmetrics.registerFont(TTFont(name, str(path)))
pdfmetrics.registerFontFamily('Lab', normal='Lab', bold='LabBold', italic='Lab', boldItalic='LabBold')
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='LabBody', fontName='Lab', fontSize=9.4, leading=14,
                          textColor=colors.HexColor('#203047'), spaceAfter=8))
styles.add(ParagraphStyle(name='LabTitle', fontName='LabBold', fontSize=22, leading=28,
                          textColor=colors.HexColor('#103b56'), spaceBefore=14, spaceAfter=16,
                          keepWithNext=True))
styles.add(ParagraphStyle(name='LabHeading', fontName='LabBold', fontSize=13, leading=18,
                          textColor=colors.HexColor('#12677a'), spaceBefore=12, spaceAfter=8,
                          keepWithNext=True))
styles.add(ParagraphStyle(name='LabSmallHeading', parent=styles['LabHeading'], fontSize=10.5,
                          leading=15))
styles.add(ParagraphStyle(name='LabCode', fontName='LabMono', fontSize=7.5, leading=10.6,
                          backColor=colors.HexColor('#f0f4f7'), borderPadding=7,
                          spaceBefore=5, spaceAfter=12))
styles.add(ParagraphStyle(name='LabCell', parent=styles['LabBody'], fontSize=8, leading=11,
                          spaceAfter=0, alignment=TA_LEFT))
styles.add(ParagraphStyle(name='LabList', parent=styles['LabBody'], spaceAfter=3))
styles.add(ParagraphStyle(name='LabQuestion', parent=styles['LabBody'], keepWithNext=True))


def inline(text, source):
    # Protect inline code so C++ pointers and underscores are never emphasis.
    tokens = []

    def stash(markup):
        tokens.append(markup)
        return f'LABTOKEN{len(tokens)-1}END'

    text = re.sub(r'`([^`]+)`', lambda m: stash('<font name="LabMono">' + escape(m[1]) + '</font>'), text)

    def link(match):
        label, target = match.groups()
        if '://' not in target:
            target = REMOTE + (source.parent / target).resolve().relative_to(ROOT).as_posix()
        return stash(f'<link href="{escape(target, quote=True)}" color="#12677a">{escape(label)}</link>')

    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, text)
    text = escape(text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
    # Tokens may nest when a code span appears inside a link label.
    for _ in range(2):
        text = re.sub(r'LABTOKEN(\d+)END', lambda m: tokens[int(m[1])], text)
    return text


def parse(source):
    lines = source.read_text().splitlines()
    story = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith('```'):
            i += 1
            code = []
            while i < len(lines) and not lines[i].startswith('```'):
                # Visible continuation indentation; never truncate command text.
                code.extend(textwrap.wrap(lines[i], width=94, subsequent_indent='    ',
                                           replace_whitespace=False, drop_whitespace=False) or [''])
                i += 1
            story.append(Preformatted('\n'.join(code), styles['LabCode']))
            i += 1
            continue
        if line.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                cells = [cell.strip() for cell in lines[i].strip('|').split('|')]
                if not all(re.fullmatch(r':?-+:?', cell) for cell in cells):
                    rows.append([Paragraph(inline(cell, source), styles['LabCell']) for cell in cells])
                i += 1
            widths = [499 / len(rows[0])] * len(rows[0])
            table = Table(rows, colWidths=widths, repeatRows=1, hAlign='LEFT')
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#dbeaf0')),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f4f7f9')]),
                ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor('#ccd7df')),
                ('INNERGRID', (0, 0), (-1, -1), 0.3, colors.HexColor('#dbe3e8')),
                ('TOPPADDING', (0, 0), (-1, -1), 7),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
            ]))
            story.extend([table, Spacer(1, 12)])
            continue
        heading = re.match(r'^(#{1,6}) (.+)', line)
        if heading:
            level = len(heading[1])
            style = 'LabTitle' if level == 1 else 'LabHeading' if level == 2 else 'LabSmallHeading'
            if level == 1 and story:
                story.append(HRFlowable(width='100%', color=colors.HexColor('#ccd7df'), spaceBefore=14))
            story.append(Paragraph(inline(heading[2], source), styles[style]))
            i += 1
            continue
        if re.match(r'^(- |\d+\. )', line):
            style = 'LabQuestion' if re.match(r'^\d+\. \*\*', line) else 'LabList'
            story.append(Paragraph(inline(line, source), styles[style]))
            i += 1
            continue
        paragraph = [line.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r'^(#|\||```|- |\d+\. )', lines[i]):
            paragraph.append(lines[i].strip())
            i += 1
        story.append(Paragraph(inline(' '.join(paragraph), source), styles['LabBody']))
    return story


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor('#ccd7df'))
    canvas.line(48, 43, A4[0] - 48, 43)
    canvas.setFillColor(colors.HexColor('#52677a'))
    canvas.setFont('Lab', 8)
    canvas.drawString(48, 29, 'ROBOTICS LEARNING LAB  |  ROS 2 PART 1')
    canvas.drawRightString(A4[0] - 48, 29, f'{doc.page}')
    canvas.restoreState()


if __name__ == '__main__':
    destination = REVISION / 'pdfs'
    destination.mkdir(exist_ok=True)
    for master, output in DOCUMENTS.items():
        source = REVISION / master
        document = SimpleDocTemplate(str(destination / output), pagesize=A4,
                                     rightMargin=48, leftMargin=48, topMargin=43,
                                     bottomMargin=60, title=source.read_text().splitlines()[0][2:],
                                     author='Robotics Learning Lab', invariant=1)
        document.build(parse(source), onFirstPage=footer, onLaterPages=footer)
        print(output)
