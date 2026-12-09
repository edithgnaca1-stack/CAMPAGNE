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


BLOCS_METHODE = [
    ("D'où viennent les chiffres",
     "Les valeurs de chaque fiche sont calculées à partir de deux sources publiques et vérifiables. "
     "La première est la table de composition de la FAO et du réseau INFOODS, Composition of Selected "
     "Foods from West Africa (2010), qui donne la composition de 173 aliments d'Afrique de l'Ouest par "
     "100 g de partie comestible : nous en avons retenu 90 aliments utilisés dans la cuisine béninoise. "
     "La seconde est un ensemble d'études africaines évaluées par des pairs, publiées entre 2016 et 2026, "
     "pour les aliments que la table de la FAO ne contient pas : le gari, l'attiéké, le wagashi, le poisson "
     "fumé, les feuilles d'amarante (gboma) et les cubes d'assaisonnement. Aucun chiffre de ce livre n'est "
     "inventé : lorsqu'une valeur manquait, nous l'avons dit plutôt que de la compléter."),
    ("Comment nous avons pesé",
     "Chaque ingrédient est pesé en grammes, à l'état cru et sous forme de partie comestible : sans os, "
     "sans arêtes, sans peau non consommée, sans épluchures. Le poids que vous achetez est indiqué à côté "
     "dans la liste des ingrédients. Nous avons retenu les rendements suivants : un poisson entier écaillé "
     "et vidé donne 65 % de chair ; un poulet découpé donne 65 % de chair sans peau ; l'igname et la patate "
     "douce donnent 81 % une fois épluchées ; le plantain donne 65 % de pulpe ; la carotte donne 90 %. "
     "Quand l'aliment est bouilli puis égoutté, nous avons utilisé la composition de l'aliment bouilli "
     "publiée par la FAO, qui tient déjà compte des pertes dans l'eau de cuisson."),
    ("Comment nous avons calculé l'énergie",
     "L'énergie publiée dans la table est utilisée lorsqu'elle existe. Sinon, nous appliquons les facteurs "
     "d'Atwater : 4 kcal par gramme de protéines, 4 kcal par gramme de glucides disponibles, 9 kcal par "
     "gramme de lipides et 2 kcal par gramme de fibres. Les glucides affichés sont les glucides totaux, "
     "fibres comprises ; le détail « dont glucides disponibles » figure dans les tableaux de synthèse du "
     "livre et dans le fichier de calcul."),
    ("Comment nous avons compté le sel",
     "Le sodium vient de trois sources additionnées : le sel que vous ajoutez (1 g de sel = 393 mg de "
     "sodium), le sodium naturellement présent dans les aliments, et les cubes d'assaisonnement. Les cubes "
     "sont comptés, et c'est important : les analyses publiées au Sud-Bénin donnent une teneur moyenne en "
     "sel de 39 % (de 17,7 à 53,7 % selon les marques), ce qui fait environ 1 560 mg de sodium pour un cube "
     "de 10 g. Dans ce livre, la version de référence de chaque recette ne contient pas de cube : le goût "
     "est apporté par l'afitin, l'ail, l'oignon, le gingembre, le piment et le citron. Chaque fiche indique "
     "ce qu'ajouterait un cube. Le repère de l'Organisation mondiale de la Santé est de moins de 5 g de sel "
     "par jour, soit moins de 2 000 mg de sodium."),
    ("Ce que nous n'avons pas pu chiffrer",
     "Le sodium de l'afitin, du poisson fumé, du gari, de l'attiéké, du wagashi et des feuilles vertes n'a "
     "pas été déterminé dans les études que nous avons pu consulter : pour ces fiches, la valeur de sodium "
     "affichée est donc un minimum, et nous l'écrivons. Les aromates utilisés en petite quantité (piment, "
     "gingembre, ail, laurier, menthe, vanille, cannelle) et les calyces de bissap, qui ne sont pas consommés, "
     "sont comptés comme négligeables. Les vitamines ne sont pas publiées au niveau de la recette : "
     "l'extraction des tables sources ne nous a pas permis de les garantir aliment par aliment. Enfin, la "
     "table ouest-africaine la plus récente (FAO/INFOODS, West African Food Composition Table, 2019) n'a pas "
     "pu être consultée ; les valeurs de ce livre devront être révisées lorsqu'elle sera accessible."),
    ("Aucun index glycémique de plat béninois",
     "Il n'existe pas, à notre connaissance, de mesure publiée de l'index glycémique d'un plat béninois "
     "complet. Nous n'en publions donc aucun. Les études africaines disponibles portent sur des aliments "
     "isolés et montrent une chose utile : les plats mixtes — une pâte avec une sauce de légumes, un riz avec "
     "une sauce — donnent une réponse glycémique plus favorable que l'aliment féculent mangé seul. C'est la "
     "raison pour laquelle ce livre travaille d'abord la composition de l'assiette, et seulement ensuite la "
     "taille de la portion de féculent."),
    ("Quelle précision attendre",
     "Ces valeurs sont des estimations, pas des analyses de laboratoire. Trois choses varient : l'aliment "
     "lui-même (variété, saison, zone), la façon dont vous cuisinez (huile réellement versée, densité de la "
     "pâte, temps de réduction) et les mesures ménagères (le bol, la louche et la poignée ne sont pas des "
     "instruments de mesure). L'ordre de grandeur raisonnable est de plus ou moins 20 % sur l'énergie et les "
     "macronutriments, et de plus ou moins 30 % sur le sodium. C'est pourquoi tous les chiffres sont arrondis "
     "(énergie à 5 kcal, macronutriments au demi-gramme, sodium à 10 mg) et toujours présentés comme des "
     "repères à individualiser avec votre soignant."),
    ("Les repères utilisés dans ce livre",
     "Fibres : au moins 14 g pour 1 000 kcal (American Diabetes Association, Standards of Care 2025) et au "
     "moins 25 g par jour (OMS). Lipides : 15 à 30 % de l'énergie (OMS). Glucides : 45 à 75 % de l'énergie "
     "sur la journée (OMS) — aucun ratio unique n'est imposé par repas (ADA 2025). Sucres libres : moins de "
     "50 g par jour, idéalement moins de 25 g (OMS). Sel : moins de 5 g par jour (OMS). Une portion de "
     "protéine : 15 g de protéines ; une portion de féculent : 50 à 60 g de glucides ; une portion de fruit : "
     "15 g de glucides — critères retenus par le Guide alimentaire du Bénin (Levesque, Delisle et Agueh, "
     "Public Health Nutrition, 2014, mesuré sur 541 adultes du sud-Bénin)."),
]


def main():
    recettes, res, data = charger()
    os.makedirs(os.path.dirname(SORTIE), exist_ok=True)
    c = rl_canvas.Canvas(SORTIE, pagesize=PAGE)
    c.setTitle("MON ASSIETTE, MON DIABÈTE — Partie III, les 30 fiches")
    c.setAuthor("Marie-Edith GNACADJA")
    c.setSubject("Guide alimentaire africain pour les personnes vivant avec le diabète — fiches recettes "
                 "et valeurs nutritionnelles calculées")
    numero = 0

    # --- page de partie
    numero += 1
    layout.page_section(
        c, numero, "Partie III", "Les fiches",
        "Trente plats béninois, tels qu'on les mange, avec ce qu'ils apportent vraiment.",
        ROUGE_BRIQUE,
        "Chaque fiche tient en une double page. À gauche, le plat : ce qu'il est, d'où il vient, ce que "
        "les sources en disent, et votre assiette dessinée à l'échelle. À droite, la recette : les "
        "ingrédients en mesures ménagères, les gestes, la technique qui change tout, et la zone « ce que "
        "m'apporte ma portion » avec les valeurs calculées. Les six dernières fiches sont plus courtes : "
        "ce sont les dîners rapides, les collations, le dessert et la boisson. Toutes les valeurs sont des "
        "estimations, calculées à partir de tables publiques — la méthode est expliquée page « Comment "
        "nous avons calculé ces valeurs ».")
    c.showPage()

    # --- 24 doubles pages
    doubles = [r for r in recettes if r["num"] <= 24]
    for rec in doubles:
        numero += 1
        layout.page_gauche(c, rec, res[rec["id"]], numero)
        c.showPage()
        numero += 1
        layout.page_droite(c, rec, res[rec["id"]], numero)
        c.showPage()

    # --- page de section « petites fiches »
    numero += 1
    layout.page_section(
        c, numero, "Partie III (suite)", "Petites fiches",
        "Dîners rapides, collations, dessert et boisson : une page, l'essentiel.",
        INDIGO,
        "Ces six fiches répondent à des questions simples : que manger le soir quand on est seul et fatigué, "
        "quoi prendre entre les repas sans faire monter sa glycémie, comment finir un repas sur une note "
        "sucrée sans sucre ajouté, et par quoi remplacer le soda. Même méthode, même rigueur, format court.")
    c.showPage()

    # --- 6 petites fiches
    for rec in [r for r in recettes if r["num"] > 24]:
        numero += 1
        layout.petite_fiche(c, rec, res[rec["id"]], numero)
        c.showPage()

    # --- méthode (2 pages)
    numero += 1
    layout.double_page_method(c, numero, BLOCS_METHODE)
    c.showPage()

    c.save()
    if layout.TRONCATURES:
        print("Troncatures signalées au lecteur :")
        for t in layout.TRONCATURES:
            print("   ", t)
    else:
        print("Aucune troncature.")
    print(f"PDF écrit : {SORTIE}")
    print(f"{numero + 1} pages (dont la page de méthode)")
    return SORTIE


if __name__ == "__main__":
    main()
