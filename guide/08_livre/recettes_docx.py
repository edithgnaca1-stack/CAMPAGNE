"""Doubles pages éditables : image et présentation à gauche, recette à droite."""
from copy import deepcopy
from docx import Document
from docx.enum.section import WD_SECTION_START
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt, Mm
from docx.oxml.ns import qn
from export_docx import ecrire_fiche
from visuels import photo_recette, figure_assiette, CREDIT
import assiette


def _append(doc, paragraph, size=9.5):
    node = deepcopy(paragraph._p)
    # Les coupures de page sont gérées ici, pas héritées de l'export linéaire.
    for br in list(node.iter(qn('w:br'))):
        if br.get(qn('w:type')) == 'page':
            br.getparent().remove(br)
    doc._body._body.insert(-1, node)
    p = doc.paragraphs[-1]
    fmt = p.paragraph_format
    fmt.space_before = Pt(0)
    fmt.space_after = Pt(2)
    fmt.line_spacing = 1.1
    fmt.widow_control = True
    fmt.keep_with_next = paragraph.style.name.startswith('Heading')
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(10 if fmt.keep_with_next else size)
    return p


def ecrire_double_page(doc, rec, resultat):
    sec = doc.add_section(WD_SECTION_START.EVEN_PAGE)
    sec.page_width, sec.page_height = Mm(210), Mm(297)
    sec.left_margin, sec.right_margin = Mm(20), Mm(20)
    sec.top_margin, sec.bottom_margin = Mm(16), Mm(16)
    source = Document()
    ecrire_fiche(source, rec, resultat, d=1)
    groups = {'entete': []}
    group = 'entete'
    for p in source.paragraphs:
        if not p.text:
            continue
        if p.style.name.startswith('Heading'):
            if p.text.startswith(f'{rec["num"]:02d} ·'):
                groups['entete'].append(p)
                continue
            group = p.text
            groups[group] = []
        groups[group].append(p)
    for i, p in enumerate(groups['entete']):
        q = _append(doc, p, 9)
        if i == 0:
            for r in q.runs:
                r.font.size = Pt(16)
    photo = photo_recette(rec)
    if photo:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.line_spacing = 1
        shape = p.add_run().add_picture(str(photo), width=Mm(135))
        shape._inline.docPr.set('descr', f'{rec["nom"]} — {CREDIT}')
        p = doc.add_paragraph(CREDIT)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1
        for r in p.runs:
            r.font.size = Pt(8); r.italic = True
    grp, portion = assiette.groupes(rec, resultat)
    if grp:
        fig = figure_assiette(grp, f'Composition de la portion : {portion:.0f} g', nom=f'portion_{rec["num"]:02d}')
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1
        p.add_run().add_picture(str(fig), width=Mm(125))
    left = ('Présentation', 'Conseils', 'Version adaptée au diabète', 'À servir avec', 'Ce que disent les sources')
    for key in left:
        for p in groups.get(key, []):
            _append(doc, p, 8.5 if key == 'Ce que disent les sources' else 9.5)
    doc.add_page_break()
    p = doc.add_paragraph(f'{rec["num"]:02d} · {rec["nom"]}')
    p.paragraph_format.space_after = Pt(5)
    for r in p.runs:
        r.bold = True; r.font.size = Pt(13)
    for key, paragraphs in groups.items():
        if key == 'entete' or key in left:
            continue
        for p in paragraphs:
            _append(doc, p)
