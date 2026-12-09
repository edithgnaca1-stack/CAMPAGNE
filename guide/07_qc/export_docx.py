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


def main():
    with open(os.path.join(RACINE, "05_calculs", "resultats.json"), encoding="utf-8") as f:
        res = {r["recette"]: r for r in json.load(f)["resultats"]}
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)
    style.paragraph_format.line_spacing = 1.5
    style.paragraph_format.space_after = Pt(6)

    titre(doc, "MON ASSIETTE, MON DIABÈTE", 0)
    p = doc.add_paragraph("Partie III — Les fiches · 30 recettes béninoises adaptées au diabète · "
                          "version éditable (compagnon du PDF)")
    p.runs[0].italic = True
    doc.add_paragraph("Toutes les valeurs nutritionnelles sont des estimations calculées à "
                      "partir de tables publiées ; la méthode est exposée en fin de document. "
                      "Ce livre ne remplace pas un avis médical.")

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
        doc.add_paragraph(f'{ing["nom"]} — {g} · {ing["mesure"]}', style="List Bullet")

    titre(doc, "Comment faire", 2 + d)
    puces(doc, rec["etapes"], style="List Number")

    titre(doc, "La technique qui compte", 2 + d)
    doc.add_paragraph(rec["technique_cuisson"])

    titre(doc, "Conseils", 2 + d)
    puces(doc, rec["conseils"])

    titre(doc, "Version adaptée au diabète", 2 + d)
    puces(doc, rec["adaptations"])

    titre(doc, "Précautions", 2 + d)
    puces(doc, rec["precautions"])

    titre(doc, "Mon assiette avec ce plat", 2 + d)
    a = rec["assiette"]
    doc.add_paragraph(a["intro"])
    for cle, lib in (("feculent", "Féculent"), ("legumes", "Légumes"),
                     ("proteine", "Protéine"), ("mg", "Matière grasse")):
        if a.get(cle):
            doc.add_paragraph(f"{lib} : {a[cle]}", style="List Bullet")
    if a.get("precautions"):
        p = doc.add_paragraph(a["precautions"])
        p.runs[0].italic = True
    if a.get("options"):
        doc.add_paragraph("Trois façons de le manger :", style="Intense Quote")
        puces(doc, a["options"])

    titre(doc, "À servir avec", 2 + d)
    doc.add_paragraph(", ".join(rec["associations"]) + ".")

    titre(doc, "Ce que m'apporte ma portion (valeurs calculées, estimation)", 2 + d)
    if rr.get("mode") == "alternatives":
        for ln in rr["lignes"]:
            doc.add_paragraph(
                f'{ln["nom"]} : {ln["portion_g"]:.0f} g · {ln["energie_kcal"]} kcal · '
                f'{ln["glucides_g"]} g de glucides · {ln["fibres_g"]} g de fibres',
                style="List Bullet")
    else:
        pp = rr["par_portion"]
        doc.add_paragraph(
            f'Énergie {pp["energie_kcal"]} kcal · glucides {pp["glucides_g"]:.1f} g '
            f'(dont disponibles {pp["glucides_disponibles_g"]:.1f} g) · '
            f'protéines {pp["proteines_g"]:.1f} g · lipides {pp["lipides_g"]:.1f} g · '
            f'fibres {pp["fibres_g"]:.1f} g · sodium {pp["sodium_mg"]:.0f} mg '
            f'(équivalent sel {str(pp["equivalent_sel_g"]).replace(".", ",")} g, '
            f'{pp["sel_pct_repere_oms"]} % du repère OMS de 5 g par jour)')
        if rr.get("sodium_non_chiffre"):
            p = doc.add_paragraph("Le sodium de certains ingrédients n'est pas chiffré "
                                  "dans les tables consultées : la valeur affichée est un "
                                  "minimum.")
            p.runs[0].italic = True
    rep = rec.get("portion_repere") or {}
    if rep:
        doc.add_paragraph(f'Repère de portion : {rep["g"]} g, soit {rep["mesure"]}. '
                          f'{rep["texte"]}')

    titre(doc, "Ce que disent les sources", 2 + d)
    doc.add_paragraph(rec["origine"])



def main():
    with open(os.path.join(RACINE, "05_calculs", "resultats.json"), encoding="utf-8") as f:
        res = {r["recette"]: r for r in json.load(f)["resultats"]}
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)
    style.paragraph_format.line_spacing = 1.5
    style.paragraph_format.space_after = Pt(6)

    titre(doc, "MON ASSIETTE, MON DIABÈTE", 0)
    p = doc.add_paragraph("Partie III — Les fiches · 30 recettes béninoises adaptées au diabète · "
                          "version éditable (compagnon du PDF)")
    p.runs[0].italic = True
    doc.add_paragraph("Toutes les valeurs nutritionnelles sont des estimations calculées à "
                      "partir de tables publiées ; la méthode est exposée en fin de document. "
                      "Ce livre ne remplace pas un avis médical.")

    for rec in RECETTES:
        ecrire_fiche(doc, rec, res[rec["id"]])

    doc.add_page_break()
    titre(doc, "Comment nous avons calculé ces valeurs", 1)
    doc.add_paragraph("Tables de composition : FAO/INFOODS 2010 (Afrique de l'Ouest), "
                      "complétées par des études africaines publiées ; hypothèses déclarées "
                      "fiche par fiche. Pesée de la partie comestible crue ; énergie par les "
                      "facteurs d'Atwater (4/4/9) + 2 kcal/g de fibres ; équivalent sel = "
                      "sodium × 2,54. Ordre de grandeur : ± 20 % sur l'énergie et les "
                      "macronutriments, ± 30 % sur le sodium. Repères : fibres ≥ 14 g/1 000 kcal "
                      "(ADA 2025), sel < 5 g/j (OMS), sucres libres < 50 g/j (OMS).")

    sortie = os.path.join(RACINE, "output",
                          "MON_ASSIETTE_MON_DIABETE_partie3_fiches.docx")
    doc.save(sortie)
    print("DOCX écrit :", sortie)
    return sortie


if __name__ == "__main__":
    main()
