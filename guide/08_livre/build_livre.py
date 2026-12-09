"""Assembleur du livre MON ASSIETTE, MON DIABÈTE.

Construit le PDF complet dans l'ordre du sommaire (ÉTAPE 2 §4) :
liminaires, Partie I, puis (au fur et à mesure de leur rédaction) Parties II,
III, IV et V. Le sommaire est composé en deux passes : la passe 1 enregistre
les folios réels dans `folios.json`, la passe 2 les imprime.

Usage : python3 08_livre/build_livre.py
"""
import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
GRAPH = os.path.join(RACINE, "06_graphisme")
sys.path.insert(0, GRAPH)
sys.path.insert(0, ICI)

import charte  # noqa: E402
from charte import (ALERTE, BLANC, BRUN, BRUN_35, BRUN_60, IVOIRE, IVOIRE_FONCE,
                    OCRE, PAGE, ROUGE_BRIQUE, SABLE_FONCE, VERT_OLIVE, INDIGO)
from reportlab.lib.colors import Color, HexColor  # noqa: E402
from reportlab.lib.units import mm  # noqa: E402

import layout  # noqa: E402
from layout import F  # noqa: E402
import assiette  # noqa: E402
import liminaires  # noqa: E402
import partie1  # noqa: E402

MARGE_EXT, MARGE_INT, MARGE_HAUT, MARGE_BAS = (layout.MARGE_EXT, layout.MARGE_INT,
                                               layout.MARGE_HAUT, layout.MARGE_BAS)
COUV = HexColor("#8A2F1D")
FOLIOS = os.path.join(ICI, "folios.json")
SORTIE = os.path.join(RACINE, "output", "MON_ASSIETTE_MON_DIABETE_livre.pdf")
SIGNATURE = os.path.join(RACINE, "Marie Edith .png")

PARTIES = [
    ("I", "Comprendre le diabète et son alimentation", INDIGO),
    ("II", "Redécouvrir nos aliments locaux", VERT_OLIVE),
    ("III", "Le grand répertoire des recettes", ROUGE_BRIQUE),
    ("IV", "Bien manger au quotidien", OCRE),
    ("V", "Boîte à outils", BRUN_60),
]


# ------------------------------------------------------------------ liminaires
def motif_natte(c, x, y, w, h, couleur, pas=9):
    """Tissage géométrique (chevrons + losanges) en aplats fins."""
    c.saveState()
    c.setStrokeColor(couleur)
    c.setLineWidth(0.7)
    yy = y
    while yy < y + h:
        xx = x
        while xx < x + w:
            c.line(xx, yy + pas / 2, xx + pas / 2, yy)
            c.line(xx + pas / 2, yy, xx + pas, yy + pas / 2)
            xx += pas
        yy += pas
    c.restoreState()


def couverture(c):
    W, H = PAGE
    c.setFillColor(COUV)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    motif_natte(c, 0, H - 62 * mm, W, 26 * mm, Color(1, 1, 1, alpha=0.10))
    motif_natte(c, 0, 24 * mm, W, 20 * mm, Color(1, 1, 1, alpha=0.10))
    c.setFillColor(BLANC)
    c.setFont(F["sans_bd"], 34)
    c.drawString(MARGE_EXT, H - 92 * mm, "MON ASSIETTE,")
    c.drawString(MARGE_EXT, H - 106 * mm, "MON DIABÈTE")
    c.setFillColor(OCRE)
    c.setFont(F["sans_it"], 11.5)
    for i, l in enumerate(layout.couper(
            "Le guide alimentaire africain pour vivre avec le diabète sans "
            "renoncer à sa culture", F["sans_it"], 11.5, W - 2 * MARGE_EXT)):
        c.drawString(MARGE_EXT, H - 116 * mm - i * 14, l)
    # assiette-signal
    assiette.dessiner_assiette(c, W / 2, 78 * mm, 34 * mm,
                               {"feculent": 120, "legume": 220, "proteine": 90,
                                "matiere_grasse": 10},
                               titre="", bol=False, legende=False)
    c.setFillColor(Color(1, 1, 1, alpha=0.85))
    c.setFont(F["sans"], 8.4)
    c.drawString(MARGE_EXT, 32 * mm, "Parties I à V · 30 recettes calculées · "
                                     "repères du Guide alimentaire du Bénin")
    c.setFont(F["sans_bd"], 8.4)
    c.drawString(MARGE_EXT, 27 * mm, "Marie-Edith GNACADJA")


def page_titre(c, num):
    W, H = PAGE
    layout.fond_page(c)
    c.setFillColor(BRUN)
    c.setFont(F["sans_bd"], 26)
    c.drawString(MARGE_EXT, H - 70 * mm, "MON ASSIETTE,")
    c.drawString(MARGE_EXT, H - 81 * mm, "MON DIABÈTE")
    c.setFillColor(ROUGE_BRIQUE)
    c.setFont(F["sans_it"], 11)
    c.drawString(MARGE_EXT, H - 90 * mm,
                 "Le guide alimentaire africain pour vivre avec le diabète")
    c.drawString(MARGE_EXT, H - 95 * mm, "sans renoncer à sa culture")
    c.setFillColor(BRUN_60)
    c.setFont(F["sans"], 8.6)
    y = 60 * mm
    for l in layout.couper(
            "Ce guide est un outil d'éducation nutritionnelle. Il ne remplace ni un "
            "diagnostic, ni une prescription, ni le suivi par un professionnel de santé. "
            "Il ne propose jamais de modifier ou d'arrêter un traitement.",
            F["sans"], 8.6, W - MARGE_EXT - MARGE_INT):
        c.drawString(MARGE_EXT, y, l)
        y -= 11
    layout.pied_page(c, True, num)


def page_dedicace(c, num):
    W, H = PAGE
    layout.fond_page(c)
    c.setFillColor(BRUN_60)
    c.setFont(F["sans_it"], 11)
    y = H - 70 * mm
    for l in layout.couper("À celles qui cuisinent pour tous et mangent en dernier ; "
                           "à celles et ceux qui apprennent à vivre avec le diabète "
                           "sans quitter leur table.",
                           F["sans_it"], 11, W - MARGE_EXT - MARGE_INT - 20 * mm):
        c.drawString(MARGE_EXT + 10 * mm, y, l)
        y -= 15
    if os.path.exists(SIGNATURE):
        from PIL import Image
        iw, ih = Image.open(SIGNATURE).size
        w = 52 * mm
        c.drawImage(SIGNATURE, W / 2 - w / 2, y - 34 * mm, width=w,
                    height=w * ih / iw, mask="auto")
    layout.pied_page(c, True, num)


def page_sommaire(c, num, folios):
    W, H = PAGE
    layout.fond_page(c)
    c.setFont(F["sans_bd"], 16)
    c.setFillColor(BRUN)
    c.drawString(MARGE_EXT, H - MARGE_HAUT - 8, "SOMMAIRE")
    c.setStrokeColor(ROUGE_BRIQUE)
    c.setLineWidth(0.9)
    c.line(MARGE_EXT, H - MARGE_HAUT - 12, W - MARGE_INT, H - MARGE_HAUT - 12)
    y = H - MARGE_HAUT - 26
    w = W - MARGE_EXT - MARGE_INT

    def ligne(t, f, gras=False, coul=BRUN, indent=0):
        nonlocal y
        c.setFont(F["sans_bd"] if gras else F["sans"], 8.6 if gras else 8.2)
        c.setFillColor(coul)
        c.drawString(MARGE_EXT + indent, y, t)
        c.setFont(F["mono"], 8.2)
        c.drawRightString(W - MARGE_INT, y, str(f) if f else "—")
        y -= 12.5 if not gras else 14

    ligne("Introduction · On peut rester de chez soi et bien manger",
          folios.get("intro"), coul=BRUN_60)
    ligne("Comment utiliser ce livre", folios.get("usage"), coul=BRUN_60)
    y -= 4
    for cle, (pid, titre, coul) in zip(("p1", "p2", "p3", "p4", "p5"), PARTIES):
        ligne(f"PARTIE {pid} — {titre.upper()}", folios.get(cle), gras=True, coul=coul)
        if cle == "p1":
            for ch in partie1.CHAPITRES:
                ligne(f'{ch["num"]:02d}  {ch["titre"]}',
                      folios.get(f"p1_c{ch['num']}"), indent=8, coul=BRUN_60)
        y -= 3
    layout.pied_page(c, True, num)


# ------------------------------------------------------------------ assemblage
def construire(folios_in):
    charte.enregistrer_polices()
    from reportlab.pdfgen.canvas import Canvas
    c = Canvas(SORTIE, pagesize=(PAGE[0], PAGE[1]))
    folios_out = {}
    n = 1
    couverture(c)
    c.showPage()
    n += 1
    page_titre(c, n)
    c.showPage()
    n += 1
    page_dedicace(c, n)
    c.showPage()
    n += 1
    folios_out["sommaire"] = n
    page_sommaire(c, n, folios_in)
    c.showPage()
    n += 1

    folios_out["intro"] = n
    n = layout.flux_texte(c, liminaires.INTRO,
                          "Mon assiette, mon diabète · Introduction", n,
                          couleur=ROUGE_BRIQUE)
    folios_out["usage"] = n
    n = layout.flux_texte(c, liminaires.USAGE,
                          "Mon assiette, mon diabète · Mode d'emploi", n,
                          couleur=ROUGE_BRIQUE)

    # ---- Partie I
    folios_out["p1"] = n
    layout.page_section(c, 1, "Partie I", "Comprendre",
                        "Le diabète et son alimentation, sans peur et sans jargon",
                        INDIGO,
                        "Dix chapitres pour savoir ce qui se joue dans le corps, ce que "
                        "l'assiette change vraiment, et comment composer, mesurer et "
                        "protéger — avec les aliments de chez nous.")
    c.showPage()
    n += 1
    for ch in partie1.CHAPITRES:
        folios_out[f'p1_c{ch["num"]}'] = n
        n = layout.flux_apres_chapitre(
            c, ch["blocs"], f'Partie I · Chapitre {ch["num"]:02d}', n, INDIGO,
            ch["num"], ch["titre"], ch["chapeau"])

    c.save()
    return folios_out, n


def main():
    f1, _ = construire({})
    with open(FOLIOS, "w", encoding="utf-8") as f:
        json.dump(f1, f, indent=1)
    f2, total = construire(f1)
    with open(FOLIOS, "w", encoding="utf-8") as f:
        json.dump(f2, f, indent=1)
    print(f"Livre écrit : {SORTIE}")
    print(f"{total - 1} pages (liminaires + Partie I pour cette version)")
    return SORTIE


if __name__ == "__main__":
    main()
