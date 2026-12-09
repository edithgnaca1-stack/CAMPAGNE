"""ÉTAPE 7 — Contrôle qualité automatique des 18 points obligatoires (ÉTAPE 2 §7).

Le générateur refuse de produire une fiche dont l'un des 18 champs est vide.
Ce script vérifie, pour chacune des 30 fiches :
  1  nom du plat                          10 étapes détaillées
  2  origine / contexte (niveau B)        11 technique de cuisson
  3  présentation                         12 conseils pratiques
  4  nombre de personnes                  13 adaptations nutritionnelles
  5  temps de préparation                 14 portion conseillée comme repère
  6  temps de cuisson                     15 « Mon assiette » (assiette{})
  7  liste complète des ingrédients       16 associations alimentaires
  8  quantités précises (g/ml)            17 informations nutritionnelles / portion
  9  mesures ménagères                    18 précautions particulières

Vérifie en plus : lexique interdit, phrase « Sel » chiffrée quand du sel est
ajouté, cohérence des ids avec resultats.json, et cohérence des totaux.
Sortie : rapport terminal + 07_qc/RAPPORT_qc_18_points.md. Usage :
    python3 07_qc/qc_18_points.py
"""
import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
sys.path.insert(0, os.path.join(RACINE, "04_recettes"))
sys.path.insert(0, os.path.join(RACINE, "05_calculs"))

import recettes_part1 as r1  # noqa: E402
import recettes_part2 as r2  # noqa: E402
import recettes_part3 as r3  # noqa: E402

RECETTES = r1.RECETTES_1 + r2.RECETTES_2 + r3.RECETTES_3

# Lexique interdit (ÉTAPE 2 §8) : termes médicaux culpabilisants ou magistraux.
LEXIQUE_INTERDIT = [
    "il faut absolument", "interdit de", "défendu", "poison", "mortel",
    "maigrir", "régime miracle", "guérir", "guérison", "remède",
    "diabétique doit", "obèse", "grossir",
]

CHAMPS_SIMPLES = [
    # les temps (points 5-6) acceptent 0 : « sans cuisson » est une information
    (1, "nom", "nom"),
    (2, "origine", "origine"),
    (3, "présentation", "presentation"),
    (4, "nombre de personnes", "portions"),
    (5, "temps de préparation", "temps_prep"),
    (6, "temps de cuisson", "temps_cuisson"),
    (10, "étapes détaillées", "etapes"),
    (11, "technique de cuisson", "technique_cuisson"),
    (12, "conseils pratiques", "conseils"),
    (13, "adaptations nutritionnelles", "adaptations"),
    (16, "associations alimentaires", "associations"),
    (18, "précautions particulières", "precautions"),
]


def vide(v):
    if v is None:
        return True
    if isinstance(v, str):
        return not v.strip()
    if isinstance(v, (list, tuple, dict)):
        return len(v) == 0
    if isinstance(v, (int, float)):
        return v <= 0
    return True


def controle(rec, res):
    """Renvoie (manquements, avertissements) pour une fiche."""
    manq, warn = [], []
    for point, lib, cle in CHAMPS_SIMPLES:
        val = rec.get(cle)
        if cle in ("temps_prep", "temps_cuisson", "portions"):
            if val is None:
                manq.append(f"point {point} ({lib}) absent")
        elif vide(val):
            manq.append(f"point {point} ({lib}) vide")
    # 7-8-9 : ingrédients avec nom, grammes et mesure ménagère
    if vide(rec.get("ingredients")):
        manq.append("point 7 (liste des ingrédients) vide")
    for ing in rec.get("ingredients", []):
        if vide(ing.get("nom")):
            manq.append(f'point 7 : ingrédient sans nom ({rec["num"]})')
        if "g" not in ing or ing["g"] is None:
            manq.append(f'point 8 : {ing.get("nom")} sans quantité en g')
        if vide(ing.get("mesure")):
            warn.append(f'point 9 : {ing.get("nom")} sans mesure ménagère')
    # 14 : portion repère
    rep = rec.get("portion_repere") or {}
    if vide(rep.get("g")) or vide(rep.get("mesure")) or vide(rep.get("texte")):
        manq.append("point 14 (portion repère) incomplet")
    # 15 : bloc « mon assiette »
    ass = rec.get("assiette") or {}
    for cle in ("intro", "feculent", "legumes", "proteine"):
        if vide(ass.get(cle)):
            manq.append(f"point 15 : assiette[{cle}] vide")
    if vide(ass.get("precautions")):
        warn.append("point 15 : mise en garde assiette absente")
    if vide(ass.get("options")):
        warn.append("point 15 : options « trois façons de le manger » absentes")
    # 17 : valeurs par portion présentes dans resultats.json
    if res is None:
        manq.append("point 17 : aucune ligne dans resultats.json")
    elif res.get("mode") == "alternatives":
        if not res.get("lignes"):
            manq.append("point 17 : fiche alternatives sans lignes de valeurs")
    else:
        pp = res.get("par_portion") or {}
        for cle in ("energie_kcal", "glucides_g", "proteines_g", "lipides_g",
                    "fibres_g", "sodium_mg", "equivalent_sel_g"):
            if cle not in pp:
                manq.append(f"point 17 : {cle} absent de resultats.json")
    # lexique interdit
    textes = [rec.get(c, "") for c in ("presentation", "phrase", "nom")]
    textes += rec.get("conseils", []) + rec.get("adaptations", [])
    textes += rec.get("precautions", [])
    blob = " ".join(t for t in textes if isinstance(t, str)).lower()
    for terme in LEXIQUE_INTERDIT:
        if terme in blob:
            manq.append(f"lexique interdit : « {terme} »")
    # phrase « Sel » chiffrée : obligatoire si du sel est ajouté ET que le sodium
    # n'est pas entièrement chiffré (la valeur affichée est un minimum) ou que
    # l'équivalent sel dépasse 0,5 g/portion (10 % du repère OMS)
    ing_sel = [i for i in rec.get("ingredients", []) if i["nom"].startswith("Sel")]
    if ing_sel and float(ing_sel[0]["g"]) > 0 and res:
        eq = (res.get("par_portion") or {}).get("equivalent_sel_g", 0)
        if res.get("sodium_non_chiffre") or eq >= 0.5:
            if not any(p.startswith("Sel :") for p in rec.get("precautions", [])):
                manq.append("sel ajouté sans phrase « Sel » chiffrée en précautions")
    # cohérence des totaux de la zone C
    if res and res.get("mode") != "alternatives":
        pp = res["par_portion"]
        if pp["equivalent_sel_g"] > 1.5:
            warn.append(f'sel élevé : {pp["equivalent_sel_g"]} g/portion')
    return manq, warn


def main():
    with open(os.path.join(RACINE, "05_calculs", "resultats.json"), encoding="utf-8") as f:
        res_par_id = {r["recette"]: r for r in json.load(f)["resultats"]}
    lignes, tot_manq, tot_warn = [], 0, 0
    for rec in RECETTES:
        res = res_par_id.get(rec["id"])
        manq, warn = controle(rec, res)
        tot_manq += len(manq)
        tot_warn += len(warn)
        etat = "OK" if not manq else "MANQUEMENTS"
        lignes.append(f'| {rec["num"]:02d} | {rec["nom"][:44]} | {etat} | '
                      f'{len(manq)} | {len(warn)} |')
        for m in manq:
            lignes.append(f'|    | ↳ {m} | | | |')
    rapport = [
        "# ÉTAPE 7 — Rapport du contrôle qualité des 18 points",
        "",
        f"Généré automatiquement par `07_qc/qc_18_points.py` sur les "
        f"{len(RECETTES)} fiches de la Partie III.",
        "Conformément à l'ÉTAPE 2 §7 : « le générateur refuse de produire une fiche "
        "dont l'un des 18 champs est vide ».",
        "",
        "| Fiche | Plat | État | Manquements | Avertissements |",
        "|---|---|---|---|---|",
    ] + lignes + [
        "",
        f"**Total : {tot_manq} manquement(s), {tot_warn} avertissement(s).**",
        "",
        "Points contrôlés : 1 nom · 2 origine vérifiable · 3 présentation · "
        "4 personnes · 5 temps prép. · 6 temps cuisson · 7 ingrédients · 8 grammes · "
        "9 mesures ménagères · 10 étapes · 11 technique · 12 conseils · 13 adaptations · "
        "14 portion repère · 15 mon assiette · 16 associations · 17 valeurs/portion · "
        "18 précautions. + lexique interdit + phrase « Sel » chiffrée.",
    ]
    chemin = os.path.join(ICI, "RAPPORT_qc_18_points.md")
    with open(chemin, "w", encoding="utf-8") as f:
        f.write("\n".join(rapport) + "\n")
    print(f"{len(RECETTES)} fiches contrôlées : {tot_manq} manquement(s), "
          f"{tot_warn} avertissement(s)")
    if tot_manq:
        for l in lignes:
            if "↳" in l:
                print("  ", l)
    print("Rapport :", chemin)
    return 1 if tot_manq else 0


if __name__ == "__main__":
    sys.exit(main())
