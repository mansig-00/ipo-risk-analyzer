"""
Converts PROJECT_REPORT.md into a beautifully formatted, publication-ready academic Word document (.docx).
"""
import re
import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_hex):
    """Sets the background color of a table cell."""
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    """Sets inner margins (padding) of a table cell in dxa (1 pt = 20 dxa)."""
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def set_table_borders(table, color="CCCCCC", sz="4", val="single"):
    """Applies clean subtle borders to the table."""
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="none"/>'
        f'<w:right w:val="none"/>'
        f'<w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def add_formatted_text(paragraph, text, default_color=None, default_size=None, default_italic=False, default_bold=False):
    """Parses markdown inline bold (**), italic (*), and code (`) tags."""
    # Pattern to match bold, italic, and code
    pattern = re.compile(r'(\*\*[^*]+?\*\*|\*[^*]+?\*|`[^`]+?`)')
    parts = pattern.split(text)

    for part in parts:
        if not part:
            continue
        run = paragraph.add_run()
        if default_color:
            run.font.color.rgb = default_color
        if default_size:
            run.font.size = default_size
        run.font.name = "Times New Roman"
        run.font.italic = default_italic
        run.font.bold = default_bold

        if part.startswith("**") and part.endswith("**") and len(part) >= 4:
            run.text = part[2:-2]
            run.font.bold = True
        elif part.startswith("*") and part.endswith("*") and len(part) >= 2:
            run.text = part[1:-1]
            run.font.italic = True
        elif part.startswith("`") and part.endswith("`") and len(part) >= 2:
            run.text = part[1:-1]
            run.font.name = "Consolas"
            run.font.size = Pt(10)
            run.font.color.rgb = RGBColor(180, 40, 40)
        else:
            run.text = part

def build_word_document():
    doc = Document()

    # Page Margins (Standard 1-inch)
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Base Styles
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    normal_style.font.color.rgb = RGBColor(30, 41, 59)
    normal_style.paragraph_format.line_spacing = 1.15
    normal_style.paragraph_format.space_after = Pt(4)

    with open("PROJECT_REPORT.md", "r", encoding="utf-8") as f:
        lines = f.readlines()

    in_title_page = True
    in_code_block = False
    code_block_lines = []
    in_table = False
    table_lines = []

    def flush_code_block():
        nonlocal code_block_lines
        if not code_block_lines:
            return
        code_text = "".join(code_block_lines).strip("\n")
        # Render code block inside a 1x1 styled table box
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.cell(0, 0)
        set_cell_background(cell, "F8FAFC")
        set_cell_margins(cell, top=140, bottom=140, left=200, right=200)
        
        # Border
        tcPr = cell._tc.get_or_add_tcPr()
        borders = parse_xml(
            f'<w:tcBorders {nsdecls("w")}>'
            f'<w:top w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
            f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
            f'<w:left w:val="single" w:sz="16" w:space="0" w:color="3B82F6"/>' # Blue left accent
            f'<w:right w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
            f'</w:tcBorders>'
        )
        tcPr.append(borders)

        p = cell.paragraphs[0]
        p.paragraph_format.line_spacing = 1.05
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        run = p.add_run(code_text)
        run.font.name = "Consolas"
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(30, 41, 59)
        
        doc.add_paragraph() # Spacing
        code_block_lines = []

    def flush_table():
        nonlocal table_lines
        if not table_lines:
            return
        # Parse table rows
        rows_data = []
        for t_line in table_lines:
            stripped = t_line.strip()
            if not stripped.startswith("|"):
                continue
            cells = [c.strip() for c in stripped.split("|")[1:-1]]
            # Skip separator line like | :--- | :---: |
            if all(re.match(r'^:?-+:?$', c) for c in cells if c):
                continue
            rows_data.append(cells)

        if len(rows_data) > 0:
            num_cols = max(len(r) for r in rows_data)
            tbl = doc.add_table(rows=len(rows_data), cols=num_cols)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            set_table_borders(tbl, color="CBD5E1", sz="4", val="single")

            for r_idx, row in enumerate(rows_data):
                is_header = (r_idx == 0)
                for c_idx in range(num_cols):
                    cell = tbl.cell(r_idx, c_idx)
                    cell_text = row[c_idx] if c_idx < len(row) else ""
                    set_cell_margins(cell, top=120, bottom=120, left=140, right=140)
                    
                    if is_header:
                        set_cell_background(cell, "1E3A8A") # Navy header
                    elif r_idx % 2 == 1:
                        set_cell_background(cell, "FFFFFF")
                    else:
                        set_cell_background(cell, "F8FAFC") # Alternating stripe

                    p = cell.paragraphs[0]
                    p.paragraph_format.space_before = Pt(2)
                    p.paragraph_format.space_after = Pt(2)
                    p.paragraph_format.line_spacing = 1.05
                    
                    if is_header:
                        add_formatted_text(p, cell_text, default_color=RGBColor(255, 255, 255), default_size=Pt(10), default_bold=True)
                    else:
                        add_formatted_text(p, cell_text, default_color=RGBColor(30, 41, 59), default_size=Pt(10))

            doc.add_paragraph() # Spacing after table
        table_lines = []

    idx = 0
    while idx < len(lines):
        line = lines[idx]
        stripped = line.strip()

        # Handle Code Block toggles
        if stripped.startswith("```"):
            if in_code_block:
                in_code_block = False
                flush_code_block()
            else:
                if in_table:
                    in_table = False
                    flush_table()
                in_code_block = True
            idx += 1
            continue

        if in_code_block:
            code_block_lines.append(line)
            idx += 1
            continue

        # Handle Markdown Tables
        if stripped.startswith("|") and "|" in stripped[1:]:
            if not in_table:
                in_table = True
            table_lines.append(line)
            idx += 1
            continue
        else:
            if in_table:
                in_table = False
                flush_table()

        # Page Breaks
        if stripped == "\\newpage":
            doc.add_page_break()
            idx += 1
            continue

        # Detect transition from Title Page to Certificate
        if stripped == "# CERTIFICATE":
            in_title_page = False
            doc.add_page_break()

        # Horizontal Rule (---)
        if stripped == "---":
            # If in title page, treat as spacing or divider
            idx += 1
            continue

        # Empty lines
        if not stripped:
            idx += 1
            continue

        # Headings
        if stripped.startswith("# "):
            h_text = stripped[2:].strip()
            # If title page main title
            if in_title_page and "IPOSENTRY" in h_text:
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.space_before = Pt(24)
                p.paragraph_format.space_after = Pt(18)
                run = p.add_run(h_text)
                run.font.name = "Times New Roman"
                run.font.size = Pt(17)
                run.font.bold = True
                run.font.color.rgb = RGBColor(30, 58, 138) # Dark Navy
            elif in_title_page:
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.space_before = Pt(10)
                p.paragraph_format.space_after = Pt(4)
                run = p.add_run(h_text)
                run.font.name = "Times New Roman"
                run.font.size = Pt(14)
                run.font.bold = True
                run.font.color.rgb = RGBColor(15, 23, 42)
            else:
                p = doc.add_paragraph()
                p.paragraph_format.space_before = Pt(18)
                p.paragraph_format.space_after = Pt(8)
                p.paragraph_format.keep_with_next = True
                run = p.add_run(h_text)
                run.font.name = "Times New Roman"
                run.font.size = Pt(15)
                run.font.bold = True
                run.font.color.rgb = RGBColor(30, 58, 138)
            idx += 1
            continue

        if stripped.startswith("## "):
            h_text = stripped[3:].strip()
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(14)
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.keep_with_next = True
            run = p.add_run(h_text)
            run.font.name = "Times New Roman"
            run.font.size = Pt(13)
            run.font.bold = True
            run.font.color.rgb = RGBColor(51, 65, 85)
            idx += 1
            continue

        if stripped.startswith("### "):
            h_text = stripped[4:].strip()
            p = doc.add_paragraph()
            if in_title_page:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            run = p.add_run(h_text)
            run.font.name = "Times New Roman"
            run.font.size = Pt(12)
            run.font.bold = True
            run.font.color.rgb = RGBColor(71, 85, 105)
            idx += 1
            continue

        if stripped.startswith("#### "):
            h_text = stripped[5:].strip()
            p = doc.add_paragraph()
            if in_title_page:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.keep_with_next = True
            run = p.add_run(h_text)
            run.font.name = "Times New Roman"
            run.font.size = Pt(11.5)
            run.font.bold = True
            run.font.italic = True
            run.font.color.rgb = RGBColor(71, 85, 105)
            idx += 1
            continue

        # Unordered list items (* or -)
        if stripped.startswith("* ") or stripped.startswith("- "):
            list_text = stripped[2:].strip()
            p = doc.add_paragraph(style='List Bullet')
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.15
            add_formatted_text(p, list_text)
            idx += 1
            continue

        # Ordered list items (e.g. 1. or 2.)
        match_ol = re.match(r'^(\d+)\.\s+(.*)$', stripped)
        if match_ol:
            ol_text = match_ol.group(2).strip()
            p = doc.add_paragraph(style='List Number')
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.15
            add_formatted_text(p, ol_text)
            idx += 1
            continue

        # Title Page centered lines
        if in_title_page:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            add_formatted_text(p, stripped)
            idx += 1
            continue

        # Standard Paragraph
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        add_formatted_text(p, stripped)
        idx += 1

    # Save to Word Document
    output_filename = "PROJECT_REPORT_UPDATED.docx"
    doc.save(output_filename)
    print(f"Successfully generated {output_filename}")

if __name__ == "__main__":
    build_word_document()
