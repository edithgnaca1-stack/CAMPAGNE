# -*- coding: utf-8 -*-
"""
ASSEMBLAGE DU PDF — Partie III « Les 30 fiches » + page de méthode
==================================================================
Produit : guide/output/MON_ASSIETTE_MON_DIABETE_partie3_fiches.pdf

Usage : python3 06_graphisme/build_pdf.py
"""
import importlib.util
import json
import os
import sys

from reportlab.pdfgen import canvas as rl_canvas

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
sys.path.insert(0, BASE)
sys.path.insert(0, os.path.join(ROOT, "05_calculs"))

from charte import (BRUN, COULEURS_SECTION, INDIGO, IVOIRE, MARGE_EXT, MARGE_INT, PAGE,
                    ROUGE_BRIQUE, VERT_OLIVE, enregistrer_polices)
import layout

F = enregistrer_polices()
SORTIE = os.path.join(ROOT, "output", "MON_ASSIETTE_MON_DIABETE_partie3_fiches.pdf")

RECETTE_FILES = [(os.path.join(ROOT, "04_recettes", f"recettes_part{i}.py"), f"RECETTES_{i}")
                 for i in (1, 2, 3)]


def charger():
    recettes = []
    for path, attr in RECETTE_FILES:
        spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        recettes += getattr(mod, attr)
    with open(os.path.join(ROOT, "05_calculs", "resultats.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    res = {r["recette"]: r for r in data["resultats"]}
    for r in recettes:
        assert r["id"] in res, f"résultat manquant pour {r['id']} — exécuter run_calculs.py"
    return recettes, res, data


def main():
    recettes, res, _ = charger()
    os.makedirs(os.path.dirname(SORTIE), exist_ok=True)
    c = rl_canvas.Canvas(SORTIE, pagesize=PAGE)
    c.setTitle("Mon assiette, mon diabète : les recettes")
    c.setAuthor("Marie-Edith GNACADJA")
    layout.page_section(c, 1, "Partie III", "Les recettes", "Le grand répertoire des recettes", ROUGE_BRIQUE,
                        "Des préparations locales, des quantités mesurées et des gestes précis, pour cuisiner au quotidien.")
    c.showPage()
    numero = 2
    for rec in recettes:
        layout.page_gauche(c, rec, res[rec["id"]], numero)
        c.showPage(); numero += 1
        layout.page_droite(c, rec, res[rec["id"]], numero)
        c.showPage(); numero += 1
    c.save()
    print(f"PDF écrit : {SORTIE} ; {numero-1} pages.")
    if layout.TRONCATURES:
        raise RuntimeError(layout.TRONCATURES)


if __name__ == "__main__":
    main()
