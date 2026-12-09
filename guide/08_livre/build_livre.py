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
from layout import F, couper  # noqa: E402
import assiette  # noqa: E402
import liminaires  # noqa: E402
import partie1  # noqa: E402
import partie2  # noqa: E402
import partie4  # noqa: E402
import partie5  # noqa: E402

MARGE_EXT, MARGE_INT, MARGE_HAUT, MARGE_BAS = (layout.MARGE_EXT, layout.MARGE_INT,
                                               layout.MARGE_HAUT, layout.MARGE_BAS)
COUV = HexColor("#8A2F1D")
FOLIOS = os.path.join(ICI, "folios.json")
SORTIE = os.environ.get(
    "LIVRE_SORTIE",
    os.path.join(RACINE, "output", "MON_ASSIETTE_MON_DIABETE_livre.pdf"))
SIGNATURE = os.path.join(RACINE, "Marie Edith .png")

PARTIES = [
    ("I", "Comprendre le diabète et son alimentation", INDIGO),
    ("II", "Redécouvrir nos aliments locaux", VERT_OLIVE),
    ("III", "Le grand répertoire des recettes", ROUGE_BRIQUE),
    ("IV", "Bien manger au quotidien", OCRE),
    ("V", "Boîte à outils", BRUN_60),
]


# ------------------------------------------------------------------ recettes
def charger_recettes():
    """Recettes des trois fichiers + résultats de calcul, comme build_pdf."""
    import importlib.util
    import json as _json
    recettes = []
    for i in (1, 2, 3):
        chemin = os.path.join(RACINE, "04_recettes", f"recettes_part{i}.py")
        spec = importlib.util.spec_from_file_location(f"recettes_part{i}", chemin)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        recettes += getattr(mod, f"RECETTES_{i}")
    with open(os.path.join(RACINE, "05_calculs", "resultats.json"),
              encoding="utf-8") as fh:
        data = _json.load(fh)
    res = {r["recette"]: r for r in data["resultats"]}
    return [(rec, res[rec["id"]]) for rec in recettes]


RECETTES_RES = charger_recettes()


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
    """Sommaire en flux paginé : chaque partie reste d'un seul tenant.

    Renvoie le numéro de la dernière page dessinée (le sommaire peut tenir
    sur deux pages, comme prévu au plan de pagination)."""
    W, H = PAGE
    w = W - MARGE_EXT - MARGE_INT
    y_haut = H - MARGE_HAUT - 26
    y_min = MARGE_BAS + 14

    groupes = []
    groupes.append([("Introduction · On peut rester de chez soi et bien manger",
                     folios.get("intro"), False, BRUN_60, 0),
                    ("Comment utiliser ce livre", folios.get("usage"), False,
                     BRUN_60, 0)])
    for cle, (pid, titre, coul) in zip(("p1", "p2", "p3", "p4", "p5"), PARTIES):
        lignes = [(f"PARTIE {pid} — {titre.upper()}", folios.get(cle), True, coul, 0)]
        if cle == "p1":
            lignes += [(f'{ch["num"]:02d}  {ch["titre"]}',
                        folios.get(f"p1_c{ch['num']}"), False, BRUN_60, 8)
                       for ch in partie1.CHAPITRES]
        elif cle == "p2":
            lignes += [(f'{sc["num"]:02d}  {sc["titre"]}',
                        folios.get(f"p2_s{sc['num']}"), False, BRUN_60, 8)
                       for sc in partie2.SECTIONS]
        elif cle == "p3":
            vues = []
            for rec, _ in RECETTES_RES:
                if rec["categorie"] not in [v[0] for v in vues]:
                    vues.append((rec["categorie"], rec["cat_label"], rec["num"]))
            lignes += [(f'{num_:02d}  {label}', folios.get(f"p3_c{num_}"), False,
                        BRUN_60, 8) for _cat, label, num_ in vues]
        elif cle in ("p4", "p5"):
            src = partie4.CHAPITRES if cle == "p4" else partie5.SECTIONS
            lignes += [(f'{sc["num"]:02d}  {sc["titre"]}',
                        folios.get(f"{cle}_s{sc['num']}"), False, BRUN_60, 8)
                       for sc in src]
        groupes.append(lignes)

    # pagination : un groupe ne se coupe pas
    def hauteur(lignes):
        return sum(14 if g else 12.5 for _t, _f, g, _c, _i in lignes) + 7

    pages, cur, y = [], [], y_haut
    for lignes in groupes:
        h = hauteur(lignes)
        if cur and y - h < y_min:
            pages.append(cur)
            cur, y = [], y_haut
        cur.append(lignes)
        y -= h
    pages.append(cur)

    for i, page in enumerate(pages):
        if i:
            c.showPage()
            num += 1
            layout.fond_page(c)
        c.setFont(F["sans_bd"], 16)
        c.setFillColor(BRUN)
        c.drawString(MARGE_EXT, H - MARGE_HAUT - 8,
                     "SOMMAIRE" if not i else "SOMMAIRE (SUITE)")
        c.setStrokeColor(ROUGE_BRIQUE)
        c.setLineWidth(0.9)
        c.line(MARGE_EXT, H - MARGE_HAUT - 12, W - MARGE_INT, H - MARGE_HAUT - 12)
        y = y_haut
        for lignes in page:
            for t, f, gras, coul, indent in lignes:
                c.setFont(F["sans_bd"] if gras else F["sans"], 8.6 if gras else 8.2)
                c.setFillColor(coul)
                c.drawString(MARGE_EXT + indent, y, t)
                c.setFont(F["mono"], 8.2)
                c.drawRightString(W - MARGE_INT, y, str(f) if f else "—")
                y -= 14 if gras else 12.5
        layout.pied_page(c, True, num)
    return num


# ------------------------------------------------------------------ quatrième
def quatrieme(c):
    W, H = PAGE
    c.setFillColor(COUV)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    motif_natte(c, 0, 22 * mm, W, 16 * mm, Color(1, 1, 1, alpha=0.10))
    x = MARGE_EXT
    w = W - 2 * MARGE_EXT
    y = H - 34 * mm
    c.setFillColor(OCRE)
    c.setFont(F["sans_bd"], 9)
    c.drawString(x, y, "CE QUE CE LIVRE VOUS DONNE")
    y -= 8 * mm
    c.setFillColor(BLANC)
    c.setFont(F["sans_bd"], 16)
    for l in couper("Manger de chez soi, sans peur et sans balance.",
                    F["sans_bd"], 16, w):
        c.drawString(x, y, l)
        y -= 20
    y -= 4 * mm
    c.setFont(F["sans"], 9.2)
    for l in couper(
            "Trente plats béninois en doubles pages, leurs valeurs calculées depuis "
            "les tables publiques, et la méthode de l'assiette pour les servir à toute "
            "la famille : ce guide tient dans la cuisine, pas dans un laboratoire. Le "
            "bol de 250 ml, la paume, la poignée et la louche remplacent la balance ; "
            "les feuilles, les légumineuses et le poisson du marché font le reste.",
            F["sans"], 9.2, w):
        c.drawString(x, y, l)
        y -= 12.5
    y -= 6 * mm
    c.setFillColor(OCRE)
    c.setFont(F["sans_bd"], 9.2)
    for t in ("Une assiette dessinée pour chaque recette : moitié légumes, quart "
              "féculent, quart protéine.",
              "Des repères officiels (Bénin, OMS, ADA) et des niveaux d'affirmation "
              "déclarés : A, B ou C.",
              "Zéro cube obligatoire : le goût vient de l'afitin, de l'ail, du "
              "gingembre et du citron."):
        c.drawString(x, y, "•")
        for i, l in enumerate(couper(t, F["sans_bd"], 9.2, w - 12)):
            c.drawString(x + 12, y, l)
            y -= 12.5
        y -= 3
    y -= 4 * mm
    c.setFillColor(Color(1, 1, 1, alpha=0.85))
    c.setFont(F["sans_it"], 7.6)
    for l in couper(
            "Outil d'éducation alimentaire : ce livre ne remplace ni un diagnostic, ni "
            "une prescription, ni le suivi de votre équipe soignante. Valeurs "
            "estimées ± 20 % (énergie, macronutriments) et ± 30 % (sodium).",
            F["sans_it"], 7.6, w):
        c.drawString(x, y, l)
        y -= 10
    c.setFillColor(BLANC)
    c.setFont(F["sans_bd"], 10)
    c.drawString(x, MARGE_BAS + 10 * mm, "Marie-Edith GNACADJA")
    c.setFont(F["sans_it"], 8)
    c.drawString(x, MARGE_BAS + 5 * mm,
                 "Mon assiette, mon diabète · Le guide alimentaire africain")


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
    n = page_sommaire(c, n, folios_in)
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

    # ---- Partie II
    folios_out["p2"] = n
    layout.page_section(c, 2, "Partie II", "Redécouvrir",
                        "Nos aliments locaux, tels qu'ils sont vraiment",
                        VERT_OLIVE,
                        "Céréales, tubercules, légumineuses, feuilles, fruits, poissons, "
                        "huiles, boissons et produits de boutique : ce que disent les "
                        "tables, ce que conseille la cuisine, ce que surveille le "
                        "diabète.")
    c.showPage()
    n += 1
    for sc in partie2.SECTIONS:
        folios_out[f'p2_s{sc["num"]}'] = n
        n = layout.flux_apres_chapitre(
            c, sc["blocs"], f'Partie II · Section {sc["num"]:02d}', n, VERT_OLIVE,
            sc["num"], sc["titre"], sc["chapeau"])

    # ---- Partie III : les fiches recettes en doubles pages
    folios_out["p3"] = n
    layout.page_section(
        c, 3, "Partie III", "Les fiches",
        "Trente plats béninois, tels qu'on les mange, avec ce qu'ils apportent vraiment.",
        ROUGE_BRIQUE,
        "Chaque fiche tient en une double page. À gauche, le plat : ce qu'il est, d'où il "
        "vient, ce que les sources en disent, et votre assiette dessinée à l'échelle. À "
        "droite, la recette : les ingrédients en mesures ménagères, les gestes, la "
        "technique qui change tout, et la zone « ce que m'apporte ma portion » avec les "
        "valeurs calculées. Les six dernières fiches sont plus courtes : dîners rapides, "
        "collations, dessert et boisson.")
    c.showPage()
    n += 1
    for rec, res in RECETTES_RES:
        if rec["num"] > 24:
            break
        folios_out[f'p3_c{rec["num"]}'] = n
        layout.page_gauche(c, rec, res, n)
        c.showPage()
        n += 1
        layout.page_droite(c, rec, res, n)
        c.showPage()
        n += 1
    layout.page_section(
        c, 3, "Partie III (suite)", "Petites fiches",
        "Dîners rapides, collations, dessert et boisson : une page, l'essentiel.",
        INDIGO,
        "Ces six fiches répondent à des questions simples : que manger le soir quand on "
        "est seul et fatigué, quoi prendre entre les repas sans faire monter sa glycémie, "
        "comment finir un repas sur une note sucrée sans sucre ajouté, et par quoi "
        "remplacer le soda. Même méthode, même rigueur, format court.")
    c.showPage()
    n += 1
    for rec, res in RECETTES_RES:
        if rec["num"] <= 24:
            continue
        folios_out[f'p3_c{rec["num"]}'] = n
        layout.petite_fiche(c, rec, res, n)
        c.showPage()
        n += 1

    # ---- Partie IV
    folios_out["p4"] = n
    layout.page_section(c, 4, "Partie IV", "Au quotidien",
                        "Bien manger tous les jours, avec les moyens du bord",
                        OCRE,
                        "Menus de la semaine, marché, petit budget, rue et gargotes, "
                        "table familiale et cérémonies : la méthode de l'assiette "
                        "descend dans la vie réelle.")
    c.showPage()
    n += 1
    for ch in partie4.CHAPITRES:
        folios_out[f'p4_s{ch["num"]}'] = n
        n = layout.flux_apres_chapitre(
            c, ch["blocs"], f'Partie IV · Chapitre {ch["num"]:02d}', n, OCRE,
            ch["num"], ch["titre"], ch["chapeau"])

    # ---- Partie V
    folios_out["p5"] = n
    layout.page_section(c, 5, "Partie V", "Boîte à outils",
                        "Portions, équivalences, assiettes, menus, glossaire, méthode",
                        BRUN_60,
                        "Tout ce qui se consulte debout dans la cuisine : tableaux de "
                        "portions, douze assiettes dessinées, une semaine de menus, les "
                        "listes de courses, le calendrier du marché, et la transparence "
                        "sur nos calculs.")
    c.showPage()
    n += 1
    for sc in partie5.SECTIONS:
        folios_out[f'p5_s{sc["num"]}'] = n
        n = layout.flux_apres_chapitre(
            c, sc["blocs"], f'Partie V · Outil {sc["num"]:02d}', n, BRUN_60,
            sc["num"], sc["titre"], sc["chapeau"])

    # ---- quatrième de couverture
    quatrieme(c)
    c.showPage()
    n += 1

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
    print(f"{total - 1} pages au total (liminaires + Parties I à V)")
    if layout.TRONCATURES:
        print("Troncatures signalées :")
        for t in layout.TRONCATURES:
            print("   ", t)
    else:
        print("Aucune troncature.")
    return SORTIE


if __name__ == "__main__":
    main()
