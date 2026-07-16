from __future__ import annotations

import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "PROMPT_MAITRE_MA_FACTURE.md"
OUTPUT_DIR = ROOT / "docs"
OUTPUT = OUTPUT_DIR / "PROMPT_MAITRE_MA_FACTURE.docx"

NAVY = "0B1736"
INDIGO = "4F46E5"
BLUE = "2E74B5"
DARK_BLUE = "1F4D78"
INK = "172033"
MUTED = "667085"
LIGHT = "F4F6F9"
PALE_INDIGO = "EEF2FF"
BORDER = "D8DEE9"
WHITE = "FFFFFF"


def rgb(value: str) -> RGBColor:
    return RGBColor.from_string(value)


def set_font(run, name="Calibri", size=None, color=None, bold=None, italic=None):
    run.font.name = name
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.rFonts
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    rfonts.set(qn("w:ascii"), name)
    rfonts.set(qn("w:hAnsi"), name)
    rfonts.set(qn("w:eastAsia"), name)
    if size is not None:
        run.font.size = Pt(size)
    if color is not None:
        run.font.color.rgb = rgb(color)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic


def set_cell_shading(cell, fill: str):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=110, start=140, bottom=110, end=140):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = tc_pr.find(qn("w:tcMar"))
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for tag, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn("w:" + tag))
        if node is None:
            node = OxmlElement("w:" + tag)
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def set_table_geometry(table, widths_dxa, indent_dxa=120):
    table.autofit = False
    tbl_pr = table._tbl.tblPr
    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:w"), str(sum(widths_dxa)))
    tbl_w.set(qn("w:type"), "dxa")
    tbl_ind = tbl_pr.find(qn("w:tblInd"))
    if tbl_ind is None:
        tbl_ind = OxmlElement("w:tblInd")
        tbl_pr.append(tbl_ind)
    tbl_ind.set(qn("w:w"), str(indent_dxa))
    tbl_ind.set(qn("w:type"), "dxa")
    grid = table._tbl.tblGrid
    for child in list(grid):
        grid.remove(child)
    for width in widths_dxa:
        col = OxmlElement("w:gridCol")
        col.set(qn("w:w"), str(width))
        grid.append(col)
    for row in table.rows:
        for index, cell in enumerate(row.cells):
            tc_pr = cell._tc.get_or_add_tcPr()
            tc_w = tc_pr.find(qn("w:tcW"))
            if tc_w is None:
                tc_w = OxmlElement("w:tcW")
                tc_pr.append(tc_w)
            tc_w.set(qn("w:w"), str(widths_dxa[index]))
            tc_w.set(qn("w:type"), "dxa")
            set_cell_margins(cell)


def paragraph_shading(paragraph, fill: str):
    p_pr = paragraph._p.get_or_add_pPr()
    shd = p_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        p_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def paragraph_border_left(paragraph, color: str, size="18", space="8"):
    p_pr = paragraph._p.get_or_add_pPr()
    p_bdr = p_pr.find(qn("w:pBdr"))
    if p_bdr is None:
        p_bdr = OxmlElement("w:pBdr")
        p_pr.append(p_bdr)
    left = OxmlElement("w:left")
    left.set(qn("w:val"), "single")
    left.set(qn("w:sz"), size)
    left.set(qn("w:space"), space)
    left.set(qn("w:color"), color)
    p_bdr.append(left)


def add_page_number(paragraph):
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = paragraph.add_run("Page ")
    set_font(run, size=8.5, color=MUTED)
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instruction = OxmlElement("w:instrText")
    instruction.set(qn("xml:space"), "preserve")
    instruction.text = "PAGE"
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    placeholder = OxmlElement("w:t")
    placeholder.text = "1"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.append(begin)
    run._r.append(instruction)
    run._r.append(separate)
    run._r.append(placeholder)
    run._r.append(end)


def add_numbering(doc: Document):
    numbering = doc.part.numbering_part.element

    def create_abstract(abstract_id: int, num_fmt: str, text: str, bullet_font=None):
        abstract = OxmlElement("w:abstractNum")
        abstract.set(qn("w:abstractNumId"), str(abstract_id))
        multi = OxmlElement("w:multiLevelType")
        multi.set(qn("w:val"), "singleLevel")
        abstract.append(multi)
        level = OxmlElement("w:lvl")
        level.set(qn("w:ilvl"), "0")
        start = OxmlElement("w:start")
        start.set(qn("w:val"), "1")
        level.append(start)
        fmt = OxmlElement("w:numFmt")
        fmt.set(qn("w:val"), num_fmt)
        level.append(fmt)
        level_text = OxmlElement("w:lvlText")
        level_text.set(qn("w:val"), text)
        level.append(level_text)
        suffix = OxmlElement("w:suff")
        suffix.set(qn("w:val"), "tab")
        level.append(suffix)
        p_pr = OxmlElement("w:pPr")
        tabs = OxmlElement("w:tabs")
        tab = OxmlElement("w:tab")
        tab.set(qn("w:val"), "num")
        tab.set(qn("w:pos"), "540")
        tabs.append(tab)
        p_pr.append(tabs)
        ind = OxmlElement("w:ind")
        ind.set(qn("w:left"), "540")
        ind.set(qn("w:hanging"), "270")
        p_pr.append(ind)
        spacing = OxmlElement("w:spacing")
        spacing.set(qn("w:after"), "80")
        spacing.set(qn("w:line"), "300")
        spacing.set(qn("w:lineRule"), "auto")
        p_pr.append(spacing)
        level.append(p_pr)
        if bullet_font:
            r_pr = OxmlElement("w:rPr")
            r_fonts = OxmlElement("w:rFonts")
            r_fonts.set(qn("w:ascii"), bullet_font)
            r_fonts.set(qn("w:hAnsi"), bullet_font)
            r_pr.append(r_fonts)
            level.append(r_pr)
        abstract.append(level)
        numbering.append(abstract)

    def create_num(num_id: int, abstract_id: int):
        num = OxmlElement("w:num")
        num.set(qn("w:numId"), str(num_id))
        abstract_ref = OxmlElement("w:abstractNumId")
        abstract_ref.set(qn("w:val"), str(abstract_id))
        num.append(abstract_ref)
        numbering.append(num)

    create_abstract(40, "bullet", "•", "Calibri")
    create_num(40, 40)
    create_abstract(41, "decimal", "%1.")
    create_num(41, 41)
    return 40, 41


def add_num_instance(doc: Document, num_id: int, abstract_id: int):
    numbering = doc.part.numbering_part.element
    num = OxmlElement("w:num")
    num.set(qn("w:numId"), str(num_id))
    abstract_ref = OxmlElement("w:abstractNumId")
    abstract_ref.set(qn("w:val"), str(abstract_id))
    num.append(abstract_ref)
    level_override = OxmlElement("w:lvlOverride")
    level_override.set(qn("w:ilvl"), "0")
    start_override = OxmlElement("w:startOverride")
    start_override.set(qn("w:val"), "1")
    level_override.append(start_override)
    num.append(level_override)
    numbering.append(num)


def apply_numbering(paragraph, num_id: int):
    p_pr = paragraph._p.get_or_add_pPr()
    num_pr = OxmlElement("w:numPr")
    ilvl = OxmlElement("w:ilvl")
    ilvl.set(qn("w:val"), "0")
    num = OxmlElement("w:numId")
    num.set(qn("w:val"), str(num_id))
    num_pr.append(ilvl)
    num_pr.append(num)
    p_pr.append(num_pr)


def configure_styles(doc: Document):
    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal.font.color.rgb = rgb(INK)
    normal._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.25

    specs = {
        "Heading 1": (16, BLUE, 18, 10),
        "Heading 2": (13, BLUE, 14, 7),
        "Heading 3": (12, DARK_BLUE, 10, 5),
    }
    for style_name, (size, color, before, after) in specs.items():
        style = styles[style_name]
        style.font.name = "Calibri"
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = rgb(color)
        style._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
        style._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True
        style.paragraph_format.line_spacing = 1.05

    if "Code Block" not in styles:
        code_style = styles.add_style("Code Block", WD_STYLE_TYPE.PARAGRAPH)
    else:
        code_style = styles["Code Block"]
    code_style.font.name = "Consolas"
    code_style.font.size = Pt(8.3)
    code_style.font.color.rgb = rgb(INK)
    code_style._element.rPr.rFonts.set(qn("w:ascii"), "Consolas")
    code_style._element.rPr.rFonts.set(qn("w:hAnsi"), "Consolas")
    code_style.paragraph_format.left_indent = Inches(0.16)
    code_style.paragraph_format.right_indent = Inches(0.16)
    code_style.paragraph_format.space_before = Pt(0)
    code_style.paragraph_format.space_after = Pt(0)
    code_style.paragraph_format.line_spacing = 1.0


def set_page_layout(doc: Document):
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(1)
    section.right_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.header_distance = Inches(0.492)
    section.footer_distance = Inches(0.492)

    header = section.header
    p = header.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run("MA FACTURE  /  PROMPT MAÎTRE DE RÉALISATION")
    set_font(run, size=8, color=MUTED, bold=True)

    footer = section.footer
    p = footer.paragraphs[0]
    add_page_number(p)


def add_cover(doc: Document):
    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(72)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(14)
    r = p.add_run("MA FACTURE")
    set_font(r, size=12, color=INDIGO, bold=True)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(8)
    r = p.add_run("Prompt maître de réalisation")
    set_font(r, size=30, color=NAVY, bold=True)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(7)
    r = p.add_run("SaaS de facturation professionnelle, multi-entreprises et responsive")
    set_font(r, size=14, color=DARK_BLUE)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(46)
    r = p.add_run("Document d’exécution destiné aux IA de développement et aux équipes produit")
    set_font(r, size=10.5, color=MUTED, italic=True)

    table = doc.add_table(rows=1, cols=3)
    set_table_geometry(table, [3120, 3120, 3120], indent_dxa=0)
    tr_pr = table.rows[0]._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)
    values = [
        ("19 PHASES", "de l’audit au lancement"),
        ("RESPONSIVE", "mobile, tablette et ordinateur"),
        ("SÉCURISÉ", "multi-tenant et traçable"),
    ]
    for index, (value, label) in enumerate(values):
        cell = table.cell(0, index)
        set_cell_shading(cell, PALE_INDIGO)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run(value)
        set_font(r, size=10.5, color=INDIGO, bold=True)
        p2 = cell.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p2.paragraph_format.space_after = Pt(0)
        r2 = p2.add_run(label)
        set_font(r2, size=8.5, color=MUTED)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(70)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("Version 1.0  •  15 juillet 2026")
    set_font(r, size=10, color=NAVY, bold=True)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Nom du produit : Ma Facture")
    set_font(r, size=9, color=MUTED)
    doc.add_page_break()


def add_contents(doc: Document):
    p = doc.add_paragraph(style="Heading 1")
    p.add_run("Table des matières")
    items = [
        "1. Mode d’emploi",
        "2. Vision du produit",
        "3. Périmètre fonctionnel",
        "4. Expérience et design",
        "5. Architecture cible",
        "6. Modèle de données minimal",
        "7. Contrat d’API",
        "8. Sécurité",
        "9. Conformité et fiscalité",
        "10. Plan de réalisation étape par étape",
        "11. Stratégie de tests",
        "12. Definition of Done",
        "13. Format obligatoire des réponses de l’IA",
        "14. Prompt de démarrage prêt à copier",
        "15. Décisions à confirmer avant commercialisation",
    ]
    for item in items:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(5)
        r = p.add_run(item)
        set_font(r, size=10.5, color=INK, bold=True)
    doc.add_page_break()


def add_callout(doc: Document, label: str, text: str):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.16)
    p.paragraph_format.right_indent = Inches(0.12)
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.line_spacing = 1.18
    paragraph_shading(p, PALE_INDIGO)
    paragraph_border_left(p, INDIGO)
    r = p.add_run(label.upper() + "  ")
    set_font(r, size=9, color=INDIGO, bold=True)
    r2 = p.add_run(text)
    set_font(r2, size=10.5, color=INK)


def add_paragraph_text(doc: Document, text: str, keep=False):
    p = doc.add_paragraph()
    p.paragraph_format.keep_with_next = keep
    r = p.add_run(text)
    set_font(r, size=11, color=INK)
    return p


def render_markdown(doc: Document, bullet_num_id: int, decimal_num_id: int):
    lines = SOURCE.read_text(encoding="utf-8").splitlines()
    start = next(index for index, line in enumerate(lines) if line.startswith("## 1. "))
    lines = lines[start:]
    in_code = False
    callout_label = None
    phase_count = 0
    numbered_block = False
    numbered_block_count = 0
    active_decimal_num_id = decimal_num_id

    for raw in lines:
        line = raw.rstrip()
        stripped = line.strip()
        if stripped.startswith("~~~"):
            in_code = not in_code
            continue
        if in_code:
            p = doc.add_paragraph(style="Code Block")
            paragraph_shading(p, LIGHT)
            if stripped:
                r = p.add_run(line)
                set_font(r, name="Consolas", size=8.3, color=INK)
            continue
        if not stripped or stripped == "---":
            numbered_block = False
            continue
        if stripped.startswith("## "):
            numbered_block = False
            text = stripped[3:].strip()
            if text.startswith("Phase "):
                phase_count += 1
                p = doc.add_paragraph(style="Heading 2")
                r = p.add_run(text)
                set_font(r, size=13, color=INDIGO, bold=True)
            else:
                p = doc.add_paragraph(style="Heading 1")
                p.add_run(text)
            callout_label = None
            continue
        if stripped.startswith("### "):
            numbered_block = False
            text = stripped[4:].strip()
            p = doc.add_paragraph(style="Heading 2")
            p.add_run(text)
            callout_label = text if text in {"Instruction fondamentale", "Garde-fou"} else None
            continue
        if stripped.startswith("#### "):
            numbered_block = False
            text = stripped[5:].strip()
            p = doc.add_paragraph(style="Heading 3")
            p.add_run(text)
            callout_label = None
            continue
        if callout_label:
            numbered_block = False
            add_callout(doc, callout_label, stripped)
            callout_label = None
            continue
        if stripped.startswith("- "):
            numbered_block = False
            p = doc.add_paragraph()
            apply_numbering(p, bullet_num_id)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.line_spacing = 1.25
            r = p.add_run(stripped[2:].strip())
            set_font(r, size=11, color=INK)
            continue
        numbered = re.match(r"^(\d+)\.\s+(.*)$", stripped)
        if numbered:
            if not numbered_block:
                numbered_block_count += 1
                active_decimal_num_id = 100 + numbered_block_count
                add_num_instance(doc, active_decimal_num_id, 41)
                numbered_block = True
            p = doc.add_paragraph()
            apply_numbering(p, active_decimal_num_id)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.line_spacing = 1.25
            r = p.add_run(numbered.group(2))
            set_font(r, size=11, color=INK)
            continue
        numbered_block = False
        add_paragraph_text(doc, stripped)


def set_document_properties(doc: Document):
    props = doc.core_properties
    props.title = "Prompt maître de réalisation du SaaS Ma Facture"
    props.subject = "Cahier d’exécution étape par étape destiné aux IA de développement"
    props.author = "Ma Facture"
    props.keywords = "SaaS, facturation, prompt, développement, responsive, sécurité"
    props.comments = "Version 1.0 — document professionnel de réalisation."


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    doc = Document()
    configure_styles(doc)
    set_page_layout(doc)
    set_document_properties(doc)
    bullet_num_id, decimal_num_id = add_numbering(doc)
    add_cover(doc)
    add_contents(doc)
    render_markdown(doc, bullet_num_id, decimal_num_id)
    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    main()
