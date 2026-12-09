# -*- coding: utf-8 -*-
"""
Exécute le calcul nutritionnel des 30 fiches et produit :
  05_calculs/resultats.json   — détail complet (par ingrédient, sources, hypothèses)
  05_calculs/resultats.csv    — tableau de synthèse par portion
  05_calculs/synthese_lisible.txt — contrôle qualité éditorial (bornes, alertes, repères)

Usage :  python3 05_calculs/run_calculs.py
"""
import importlib.util
import json
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
sys.path.insert(0, BASE)
import calc  # noqa: E402

RECETTE_FILES = [
    (os.path.join(ROOT, "04_recettes", "recettes_part1.py"), "RECETTES_1"),
    (os.path.join(ROOT, "04_recettes", "recettes_part2.py"), "RECETTES_2"),
    (os.path.join(ROOT, "04_recettes", "recettes_part3.py"), "RECETTES_3"),
]

# Repères officiels utilisés pour le contrôle qualité (niveau A)
REPERES = dict(
    energie_jour_femme=2000, energie_jour_homme=2500,          # OMS/FAO, adultes activité modérée
    glucides_pct_energie=(45, 75),                              # OMS, glucides totaux
    lipides_pct_energie=(15, 30),                               # OMS
    proteines_g_repas=(15, 40),                                 # 15 g = 1 portion guide béninois
    fibres_g_jour=25,                                           # OMS
    fibres_g_1000kcal=14,                                       # ADA 2025
    sel_g_jour=5,                                               # OMS
    sucres_libres_g_jour=50,                                    # OMS (<10 % énergie ; idéal 25 g)
)


def load_recipes():
    out = []
    for path, attr in RECETTE_FILES:
        spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        out += getattr(mod, attr)
    nums = [r["num"] for r in out]
    assert nums == list(range(1, len(out) + 1)), f"numérotation discontinue : {nums}"
    ids = [r["id"] for r in out]
    assert len(set(ids)) == len(ids), "identifiants de recette en double"
    return out


def qc(res, recipes):
    """Contrôle qualité : vérifie les bornes et signale les valeurs à relire."""
    alertes = []
    notes = []
    by_id = {r["id"]: r for r in recipes}
    for r in res:
        if r.get("mode") == "alternatives":
            continue
        p = r["par_portion"]
        n = by_id[r["recette"]]
        cat = n["categorie"]
        kcal = p["energie_kcal"]
        # 1. cohérence interne : somme des macronutriments vs énergie affichée
        atw = (4 * p["proteines_g"] + 9 * p["lipides_g"] + 4 * p["glucides_disponibles_g"]
               + 2 * p["fibres_g"])
        if kcal and abs(atw - kcal) / kcal > 0.10:
            alertes.append(f'{r["recette"]}: énergie {kcal} kcal vs Atwater {atw:.0f} kcal '
                           f'(écart {abs(atw-kcal)/kcal*100:.0f} %)')
        # 2. bornes physiologiques selon la nature de la fiche
        if cat in ("sauces",):
            lo, hi = 60, 600          # sauces servies avec un féculent : pas un repas complet
        elif cat in ("petits_dejeuners", "collations", "desserts", "boissons"):
            lo, hi = 10, 500
        else:
            lo, hi = 120, 950
        if not lo <= kcal <= hi:
            alertes.append(f'{r["recette"]}: {kcal} kcal/portion hors bornes attendues [{lo}-{hi}]')
        # 3. répartition énergétique (les oléagineux et les sauces sont gras par nature)
        pct_lip = 9 * p["lipides_g"] / kcal * 100 if kcal else 0
        seuil = 70 if cat in ("collations", "sauces", "desserts") else 45
        if pct_lip > seuil:
            msg = (f'{r["recette"]}: {pct_lip:.0f} % de l\'énergie sous forme de lipides (seuil {seuil} %)')
            if n.get("note_lipides"):
                notes.append(msg + " — ATTENDU : " + n["note_lipides"])
            else:
                alertes.append(msg)
        # 4. sodium
        if p["sodium_mg"] > 1200:
            alertes.append(f'{r["recette"]}: {p["sodium_mg"]} mg de sodium/portion (> 1 200 mg)')
        # 5. sucres libres
        if n.get("sucres_libres_g") and n["sucres_libres_g"] > 12:
            alertes.append(f'{r["recette"]}: {n["sucres_libres_g"]} g de sucres libres/portion')
        # 6. ingrédients non chiffrés
        if r["non_calcule"]:
            alertes.append(f'{r["recette"]}: non chiffré -> {r["non_calcule"]}')
        # 6b. sel : un repas dépassant 30 % du repère quotidien OMS doit le dire dans la fiche
        if p["equivalent_sel_g"] >= 1.5:
            notes.append(f'{r["recette"]}: {p["equivalent_sel_g"]} g de sel par portion '
                         f'({p["sel_pct_repere_oms"]} % du repère OMS de 5 g/jour) — la fiche doit le '
                         f'signaler et donner la valeur de la version sans cube')
        # 6c. sodium non déterminé dans la source pour certains ingrédients
        if r.get("sodium_non_chiffre"):
            notes.append(f'{r["recette"]}: sodium NON CHIFFRÉ pour {r["sodium_non_chiffre"]} — la valeur '
                         f'affichée ({p["sodium_mg"]} mg) est un minimum')
    # 7. audit des rendements déclarés : poids servi vs somme des ingrédients (eau égouttée déduite)
    for rec in recipes:
        if rec.get("alternatives"):
            continue
        somme = sum(float(i["g"]) for i in rec["ingredients"]) - float(rec.get("eau_egouttee_g", 0))
        ratio = rec["poids_total_cuit_g"] / somme if somme else 0
        if not 0.60 <= ratio <= 1.15:
            alertes.append(f'{rec["id"]}: rendement déclaré incohérent — {rec["poids_total_cuit_g"]} g servis '
                           f'pour {somme:.0f} g d\'ingrédients non égouttés (ratio {ratio:.2f})')
        pn = rec["poids_total_cuit_g"] / rec["portions"]
        if abs(rec["portion_repere"]["g"] - pn) / pn > 0.05:
            alertes.append(f'{rec["id"]}: portion repère {rec["portion_repere"]["g"]} g != portion calculée '
                           f'{pn:.0f} g (écart > 5 %)')
    return alertes, notes


def main():
    recipes = load_recipes()
    print(f"{len(recipes)} fiches chargées.")
    res = calc.compute_all(
        recipes,
        out_json=os.path.join(BASE, "resultats.json"),
        out_csv=os.path.join(BASE, "resultats.csv"),
    )
    alertes, notes = qc(res, recipes)

    lignes = []
    lignes.append("SYNTHÈSE DES VALEURS CALCULÉES PAR PORTION — MON ASSIETTE, MON DIABÈTE")
    lignes.append("=" * 118)
    lignes.append("Toutes les valeurs sont des ESTIMATIONS calculées à partir des tables FAO/INFOODS (2010) et "
                  "d'études africaines évaluées par des pairs. Voir NOTE_qualite_donnees.md.")
    lignes.append("")
    lignes.append(f'{"#":>3} {"plat":34} {"portion":>8} {"kcal":>6} {"gluc.":>6} {"dont disp.":>10} '
                  f'{"prot.":>6} {"lip.":>6} {"fibres":>7} {"Na mg":>7} {"sel g":>6} {"%OMS":>5} {"%É lip":>7}')
    lignes.append("-" * 112)
    by_id = {r["id"]: r for r in recipes}
    for r, rec in zip(res, recipes):
        if r.get("mode") == "alternatives":
            lignes.append(f'{rec["num"]:>3} {r["nom"][:33]:34} — tableau de portions alternatives —')
            for ln in r["lignes"]:
                lignes.append(f'{"":>3} {"   option : " + ln["nom"][:30]:34} {ln["portion_g"]:>7.0f} g '
                              f'{ln["energie_kcal"]:>6} {ln["glucides_g"]:>6.1f} {"":>10} '
                              f'{ln["proteines_g"]:>6.1f} {ln["lipides_g"]:>6.1f} {ln["fibres_g"]:>7.1f} '
                              f'{ln["sodium_mg"]:>7}')
            continue
        p = r["par_portion"]
        pct_lip = 9 * p["lipides_g"] / p["energie_kcal"] * 100 if p["energie_kcal"] else 0
        lignes.append(f'{rec["num"]:>3} {r["nom"][:33]:34} {p["poids_g"]:>7.0f} g {p["energie_kcal"]:>6} '
                      f'{p["glucides_g"]:>6.1f} {p["glucides_disponibles_g"]:>10.1f} '
                      f'{p["proteines_g"]:>6.1f} {p["lipides_g"]:>6.1f} {p["fibres_g"]:>7.1f} '
                      f'{p["sodium_mg"]:>7} {p["equivalent_sel_g"]:>6.2f} '
                      f'{p["sel_pct_repere_oms"]:>4} % {pct_lip:>6.0f} %')
    lignes.append("")
    lignes.append("REPÈRES UTILISÉS POUR LA RELECTURE (niveau A)")
    lignes.append("-" * 112)
    lignes.append(f'  Fibres : ≥ 14 g/1 000 kcal (ADA 2025) ; ≥ 25 g/jour (OMS).')
    lignes.append(f'  Lipides : 15 à 30 % de l\'énergie (OMS) — un repas à plus de 40 % est signalé.')
    lignes.append(f'  Glucides : 45 à 75 % de l\'énergie sur la journée (OMS) ; aucun ratio imposé par repas '
                  f'(ADA 2025).')
    lignes.append(f'  Sel : < 5 g/jour soit < 2 000 mg de sodium (OMS).')
    lignes.append(f'  Sucres libres : < 50 g/jour, idéalement < 25 g (OMS).')
    lignes.append(f'  Protéines : 15 g = 1 portion du Guide alimentaire du Bénin.')
    lignes.append("")
    lignes.append(f'CONTRÔLE AUTOMATIQUE — {len(alertes)} alerte(s) à corriger, {len(notes)} note(s) attendue(s)')
    lignes.append("-" * 112)
    for a in alertes:
        lignes.append("  ! " + a)
    if not alertes:
        lignes.append("  aucune")
    lignes.append("")
    lignes.append("VALEURS ÉLEVÉES ATTENDUES ET JUSTIFIÉES DANS LES FICHES")
    lignes.append("-" * 112)
    for nn in notes:
        lignes.append("  • " + nn)
    if not notes:
        lignes.append("  aucune")
    txt = "\n".join(lignes) + "\n"
    with open(os.path.join(BASE, "synthese_lisible.txt"), "w", encoding="utf-8") as fh:
        fh.write(txt)
    print(txt)
    with open(os.path.join(BASE, "resultats.json"), "w", encoding="utf-8") as fh:
        json.dump(dict(repere_officiel=REPERES, alertes=alertes, notes_attendues=notes, resultats=res), fh,
                  ensure_ascii=False, indent=1)
    print(f"{len(alertes)} alerte(s), {len(notes)} note(s) attendue(s) — voir 05_calculs/synthese_lisible.txt")


if __name__ == "__main__":
    main()
