"""ÉTAPE 8 — Export DOCX éditable du livre complet.

Compagnon éditable de `output/MON_ASSIETTE_MON_DIABETE_livre.pdf` : liminaires,
Parties I, II, IV et V en flux linéaire, Partie III avec le corps complet des
30 fiches (fonction partagée avec `07_qc/export_docx.py`). Les figures
vectorielles du PDF (assiettes dessinées, doubles pages) sont remplacées par
leur équivalent textuel, signalé comme tel.
Usage : python3 08_livre/export_docx_livre.py
"""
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
from export_docx import BRIQUE, BRUN, OLIVE, ecrire_fiche, puces, titre  # noqa: E402

from docx import Document  # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH  # noqa: E402
from docx.shared import Pt  # noqa: E402

INDIGO_DOCX = None  # couleurs limitées à la charte DOCX existante (brique/brun/olive)


def para(doc, txt, italique=False, gras=False, retrait=0):
    p = doc.add_paragraph(txt)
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
    for j, h in enumerate(entetes):
        cell = t.rows[0].cells[j]
        cell.text = h
        for r in cell.paragraphs[0].runs:
            r.bold = True
    for i, lg in enumerate(lignes, 1):
        for j, v in enumerate(lg):
            t.rows[i].cells[j].text = str(v)
    doc.add_paragraph("")


def blocs(doc, liste):
    for b in liste:
        k = b[0]
        if k == "p":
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
            titre(doc, "Ce que je retiens", 4)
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
                p.add_run(f"— {lab}")
        elif k == "assiette":
            grp, t = b[1], b[2]
            bol = b[3] if len(b) > 3 else False
            detail = " · ".join(
                f"{lib} {grp[c]:.0f} g" for c, lib in
                (("feculent", "Féculent"), ("legume", "Légumes"),
                 ("proteine", "Protéine"), ("matiere_grasse", "Matière grasse"),
                 ("fruit", "Fruit")) if grp.get(c))
            para(doc, f"[Assiette dessinée dans le PDF] {t} : {detail}"
                      + (" · présenté en bol." if bol else "."), italique=True)
        elif k == "espace":
            pass


def partie(doc, pid, titre_partie, sections, cle_num="num"):
    doc.add_page_break()
    titre(doc, f"PARTIE {pid} — {titre_partie.upper()}", 1)
    for sc in sections:
        doc.add_page_break()
        titre(doc, f'{sc["num"]:02d} · {sc["titre"]}', 2)
        para(doc, sc["chapeau"], italique=True)
        blocs(doc, sc["blocs"])


def main():
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "DejaVu Serif"
    style.font.size = Pt(10)

    titre(doc, "MON ASSIETTE, MON DIABÈTE", 0)
    para(doc, "Le guide alimentaire africain pour vivre avec le diabète sans "
              "renoncer à sa culture", italique=True)
    para(doc, "Version éditable du livre complet (compagnon du PDF). Les assiettes "
              "dessinées et les doubles pages du PDF sont ici rendues en texte.")
    para(doc, "Outil d'éducation alimentaire : ce livre ne remplace ni un diagnostic, "
              "ni une prescription, ni le suivi de votre équipe soignante.")

    titre(doc, "Introduction · On peut rester de chez soi et bien manger", 1)
    blocs(doc, liminaires.INTRO)
    titre(doc, "Comment utiliser ce livre", 1)
    blocs(doc, liminaires.USAGE)

    partie(doc, "I", "Comprendre le diabète et son alimentation", partie1.CHAPITRES)
    partie(doc, "II", "Redécouvrir nos aliments locaux", partie2.SECTIONS)

    # ---- Partie III : corps complet des fiches, niveaux décalés d'un cran
    doc.add_page_break()
    titre(doc, "PARTIE III — LE GRAND RÉPERTOIRE DES RECETTES", 1)
    para(doc, "Chaque fiche tient en une double page dans le PDF ; voici son contenu "
              "intégral en version linéaire, y compris la zone « ce que m'apporte ma "
              "portion » avec les valeurs calculées.", italique=True)
    for rec, rr in build_livre.RECETTES_RES:
        ecrire_fiche(doc, rec, rr, d=1)

    partie(doc, "IV", "Bien manger au quotidien", partie4.CHAPITRES)
    partie(doc, "V", "Boîte à outils", partie5.SECTIONS)

    sortie = os.path.join(RACINE, "output", "MON_ASSIETTE_MON_DIABETE_livre.docx")
    doc.save(sortie)
    print("DOCX écrit :", sortie)
    return sortie


if __name__ == "__main__":
    main()
