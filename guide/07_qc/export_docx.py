"""ÉTAPE 7 — Export DOCX éditable des 30 fiches de la Partie III.

Compagnon du PDF : même contenu, mise en page linéaire destinée à la relecture
éditoriale (Word / LibreOffice). Une section par fiche, dans l'ordre du livre,
avec les 18 points de la charte et la zone C (valeurs calculées).
Usage : python3 07_qc/export_docx.py
"""
import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
sys.path.insert(0, os.path.join(RACINE, "04_recettes"))
sys.path.insert(0, os.path.join(RACINE, "06_graphisme"))

import recettes_part1 as r1  # noqa: E402
import recettes_part2 as r2  # noqa: E402
import recettes_part3 as r3  # noqa: E402

from docx import Document  # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH  # noqa: E402
from docx.shared import Pt, RGBColor  # noqa: E402

RECETTES = r1.RECETTES_1 + r2.RECETTES_2 + r3.RECETTES_3
BRIQUE = RGBColor(0xC8, 0x46, 0x2B)
BRUN = RGBColor(0x2C, 0x21, 0x18)
OLIVE = RGBColor(0x3F, 0x6B, 0x3A)


def titre(doc, txt, niveau):
    h = doc.add_heading(txt, level=niveau)
    for r in h.runs:
        r.font.color.rgb = BRIQUE if niveau <= 2 else BRUN
    return h


def puces(doc, items, style="List Bullet"):
    for it in items:
        doc.add_paragraph(it, style=style)


def ecrire_fiche(doc, rec, rr, d=0):
    """Corps éditable d'une fiche ; d décale les niveaux de titres."""
    doc.add_page_break()
    titre(doc, f'{rec["num"]:02d} · {rec["nom"]}', 1 + d)
    p = doc.add_paragraph(rec["nom_local"])
    p.runs[0].italic = True
    doc.add_paragraph(f'Zone : {rec["zone"]}')
    doc.add_paragraph(f'{rec["temps_prep"]} min de préparation · '
                      f'{rec["temps_cuisson"]} min de cuisson · '
                      f'pour {rec["portions"]} personnes')
    p = doc.add_paragraph(rec["phrase"])
    p.runs[0].bold = True

    titre(doc, "Présentation", 2 + d)
    doc.add_paragraph(rec["presentation"])

    titre(doc, "Ingrédients (poids de la partie comestible crue)", 2 + d)
    for ing in rec["ingredients"]:
        g = f'{ing["g"]:.0f} g' if float(ing["g"]) else "facultatif"
        from recettes_mise_en_page import ingredient_texte
        doc.add_paragraph(ingredient_texte(ing), style="List Bullet")

    titre(doc, "Comment faire", 2 + d)
    for numero, etape in enumerate(rec["etapes"], 1):
        doc.add_paragraph(f"{numero}. {etape}")

    titre(doc, "La technique qui compte", 2 + d)
    doc.add_paragraph(rec["technique_cuisson"])

    titre(doc, "Conseils", 2 + d)
    puces(doc, rec["conseils"])

    titre(doc, "Version adaptée au diabète", 2 + d)
    puces(doc, rec["adaptations"])

    titre(doc, "Précautions", 2 + d)
    for precaution in rec["precautions"]:
        if precaution.startswith("Sel : ≈"):
            precaution = "Sel : limiter le sel ajouté et éviter les cubes, surtout en cas d'hypertension ou de maladie rénale."
        doc.add_paragraph(precaution, style="List Bullet")

    titre(doc, "Composer le repas", 2 + d)
    a = rec["assiette"]
    doc.add_paragraph(a["intro"])
    if a.get("precautions"):
        p = doc.add_paragraph(a["precautions"])
        p.runs[0].italic = True
    if a.get("options"):
        doc.add_paragraph("Trois façons de le manger :", style="Intense Quote")
        puces(doc, a["options"])

    titre(doc, "À servir avec", 2 + d)
    doc.add_paragraph(", ".join(rec["associations"]) + ".")


def main():
    from recettes_docx import ecrire_double_page
    with open(os.path.join(RACINE, "05_calculs", "resultats.json"), encoding="utf-8") as f:
        res = {r["recette"]: r for r in json.load(f)["resultats"]}
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name = "Times New Roman"
    st.font.size = Pt(12)
    st.paragraph_format.line_spacing = 1.5
    titre(doc, "MON ASSIETTE, MON DIABÈTE", 0)
    doc.add_paragraph("Le grand répertoire des recettes")
    doc.add_paragraph("Les conseils alimentaires ne remplacent ni le traitement ni le suivi médical.")
    for rec in RECETTES:
        ecrire_double_page(doc, rec, res[rec["id"]])
    sortie = os.path.join(RACINE, "output", "MON_ASSIETTE_MON_DIABETE_partie3_fiches.docx")
    doc.save(sortie)
    print("DOCX écrit :", sortie)
    return sortie


if __name__ == "__main__":
    sys.path.insert(0, os.path.join(RACINE, "08_livre"))
    main()
