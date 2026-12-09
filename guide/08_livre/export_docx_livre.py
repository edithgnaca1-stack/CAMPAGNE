"Livre Word éditable avec photographies de synthèse incorporées et figures.\n\nLes recettes sont composées avec début de section pair et saut vers la page\nrecette. La pagination réelle doit être contrôlée dans le logiciel de lecture."
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
sys.path.insert(0, ICI)
sys.path.insert(0, os.path.join(RACINE, "07_qc"))

import liminaires  # noqa: E402
import partie1  # noqa: E402
import partie2  # noqa: E402
import partie4  # noqa: E402
import partie5  # noqa: E402
import build_livre  # noqa: E402  (RECETTES_RES)
from visuels import figure_assiette
from recettes_docx import ecrire_double_page
from export_docx import BRIQUE, BRUN, OLIVE, ecrire_fiche, puces, titre  # noqa: E402

from docx import Document  # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH  # noqa: E402
from docx.shared import Pt, Mm
from docx.oxml import OxmlElement
from docx.oxml.ns import qn  # noqa: E402

INDIGO_DOCX = None  # couleurs limitées à la charte DOCX existante (brique/brun/olive)


def para(doc, txt, italique=False, gras=False, retrait=0):
    p = doc.add_paragraph(txt)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if retrait:
        p.paragraph_format.left_indent = Pt(retrait)
    for r in p.runs:
        r.italic = italique
        r.bold = gras
    return p


def encadre(doc, b):
    _, t, contenu = b[0], b[1], b[2]
    coul = b[3] if len(b) > 3 else None
    p = doc.add_paragraph(t.upper())
    for r in p.runs:
        r.bold = True
        r.font.color.rgb = OLIVE if coul is None else BRIQUE
    if isinstance(contenu, str):
        para(doc, contenu, retrait=12)
    else:
        for it in contenu:
            q = doc.add_paragraph(it, style="List Bullet")
            q.paragraph_format.left_indent = Pt(24)


def tableau(doc, b):
    entetes, lignes = b[1], b[2]
    t = doc.add_table(rows=1 + len(lignes), cols=len(entetes))
    t.style = "Light Grid Accent 1"
    header = OxmlElement("w:tblHeader")
    t.rows[0]._tr.get_or_add_trPr().append(header)
    for j, h in enumerate(entetes):
        cell = t.rows[0].cells[j]
        cell.text = h
        for r in cell.paragraphs[0].runs:
            r.bold = True
    for i, lg in enumerate(lignes, 1):
        for j, v in enumerate(lg):
            cell = t.rows[i].cells[j]
            cell.text = str(v)
            import re
            align = WD_ALIGN_PARAGRAPH.RIGHT if re.fullmatch(r"[≈<>≤≥ +−0-9.,%/–-]+(?: ?(?:g|mg|kcal|ml|L))?", str(v)) else WD_ALIGN_PARAGRAPH.LEFT
            for paragraph in cell.paragraphs:
                paragraph.alignment = align
    doc.add_paragraph("")


def blocs(doc, liste):
    for b in liste:
        k = b[0]
        if k == "schema":
            from pedagogie import DOSSIER
            doc.add_picture(str(DOSSIER / f'{b[1]}.png'), width=Mm(160))
        elif k == "image":
            doc.add_picture(b[1], width=Mm(160))
        elif k == "p":
            doc.add_paragraph(b[1])
        elif k == "p_it":
            para(doc, b[1], italique=True)
        elif k == "h2":
            titre(doc, b[1], 3)
        elif k == "h3":
            titre(doc, b[1], 4)
        elif k == "ul":
            puces(doc, b[1])
        elif k == "ol":
            puces(doc, b[1], style="List Number")
        elif k == "encadre":
            encadre(doc, b)
        elif k == "tableau":
            tableau(doc, b)
        elif k == "reteniens":
            titre(doc, "À retenir", 4)
            puces(doc, b[1])
        elif k == "demain":
            titre(doc, "Ce que je fais dès demain", 4)
            para(doc, b[1])
        elif k == "citation":
            q = doc.add_paragraph(b[1], style="Intense Quote")
            q.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif k == "chiffres":
            for item in b[1]:
                val, lab = item[0], item[1]
                p = doc.add_paragraph()
                r = p.add_run(f"{val}  ")
                r.bold = True
                r.font.color.rgb = BRIQUE
                p.add_run(f": {lab}")
        elif k == "assiette":
            grp, t = b[1], b[2]
            bol = b[3] if len(b) > 3 else False
            detail = "·".join(
                f"{lib} {grp[c]:.0f} g" for c, lib in
                (("feculent", "Féculent"), ("legume", "Légumes"),
                 ("proteine", "Protéine"), ("matiere_grasse", "Matière grasse"),
                 ("fruit", "Fruit")) if grp.get(c))
            fig = figure_assiette(grp, t, bol, nom=f'pedagogie_{len(doc.inline_shapes):02d}')
            doc.add_picture(str(fig), width=Mm(150))
            para(doc, f"{t} : {detail}"
                      + ("· présenté en bol." if bol else "."), italique=True)
        elif k == "espace":
            pass


def partie(doc, pid, titre_partie, sections, cle_num="num"):
    doc.add_page_break()
    titre(doc, f"PARTIE {pid} : {titre_partie.upper()}", 1)
    for sc in sections:
        doc.add_page_break()
        titre(doc, f'{sc["num"]:02d} · {sc["titre"]}', 2)
        para(doc, sc["chapeau"], italique=True)
        blocs(doc, sc["blocs"])


def main():
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)
    style.paragraph_format.line_spacing = 1.5
    style.paragraph_format.space_after = Pt(6)
    style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    for name in ("Title", "Subtitle", "Heading 1", "Heading 2", "Heading 3", "Heading 4", "List Bullet", "List Number"):
        doc.styles[name].font.name = "Times New Roman"
    for name in ("Heading 1", "Heading 2", "Heading 3", "Heading 4"):
        doc.styles[name].paragraph_format.keep_with_next = True

    sec = doc.sections[0]
    sec.page_width, sec.page_height = Mm(210), Mm(297)
    sec.top_margin, sec.bottom_margin = Mm(20), Mm(20)
    sec.left_margin, sec.right_margin = Mm(24), Mm(20)
    footer = sec.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), "PAGE")
    footer._p.append(fld)
    titre(doc, "MON ASSIETTE, MON DIABÈTE", 0)
    para(doc, "Le guide alimentaire", italique=True)
    para(doc, "Outil d'éducation alimentaire : ce livre ne remplace ni un diagnostic, "
              "ni une prescription, ni le suivi de votre équipe soignante.")

    doc.add_page_break()
    titre(doc, "Sommaire", 1)
    for pid, lib in [("I", "Comprendre le diabète et son alimentation"), ("II", "Redécouvrir nos aliments locaux"), ("III", "Le grand répertoire des recettes"), ("IV", "Bien manger au quotidien"), ("V", "Boîte à outils")]:
        para(doc, f"Partie {pid} : {lib}")
    doc.add_page_break()
    titre(doc, "Introduction · On peut rester de chez soi et bien manger", 1)
    blocs(doc, liminaires.INTRO)

    partie(doc, "I", "Comprendre le diabète et son alimentation", partie1.CHAPITRES)
    partie(doc, "II", "Redécouvrir nos aliments locaux", partie2.SECTIONS)

    # ---- Partie III : corps complet des fiches, niveaux décalés d'un cran
    doc.add_page_break()
    titre(doc, "PARTIE III : LE GRAND RÉPERTOIRE DES RECETTES", 1)
    for rec, rr in build_livre.RECETTES_RES:
        ecrire_double_page(doc, rec, rr)

    from docx.enum.section import WD_SECTION_START
    doc.add_section(WD_SECTION_START.CONTINUOUS)
    partie(doc, "IV", "Bien manger au quotidien", partie4.CHAPITRES)
    partie(doc, "V", "Boîte à outils", partie5.SECTIONS)

    sortie = os.path.join(RACINE, "output", "MON_ASSIETTE_MON_DIABETE_livre.docx")
    for paragraph in doc.paragraphs:
        paragraph.paragraph_format.widow_control = True
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    paragraph.paragraph_format.line_spacing = 1.15
                    for run in paragraph.runs:
                        run.font.name = "Times New Roman"
                        run.font.size = Pt(10)
    doc.save(sortie)
    print("DOCX écrit :", sortie)
    return sortie


if __name__ == "__main__":
    main()
