"""
Moteur de calcul nutritionnel — MON ASSIETTE, MON DIABÈTE
==========================================================
Lit les tables de composition vérifiées (FAO/INFOODS 2010 + sources complémentaires
évaluées par des pairs) et calcule les valeurs nutritionnelles par portion servie
pour chaque recette, en documentant chaque hypothèse.

Règles :
- Les ingrédients sont saisis en POIDS CRU DE LA PARTIE COMESTIBLE, c'est-à-dire sans os, sans arêtes, sans
  peau non consommée et sans épluchures : les tables FAO/INFOODS sont exprimées par 100 g de partie comestible.
  Le poids tel qu'acheté et le rendement de préparation figurent dans le champ "mesure" de chaque ingrédient.
  Rendements appliqués (documentés dans NOTE_qualite_donnees.md) : poisson entier écaillé vidé -> chair 65 % ;
  poulet en morceaux avec os, peau retirée -> chair 65 % ; igname et patate douce -> 81 % épluchées ;
  plantain -> 65 % de pulpe ; carotte -> 90 % épluchée. Les pertes de parage inférieures à 10 % (queues de
  gombo, tiges de feuilles, haricots verts) ne sont pas déduites : biais d'environ +1 à 3 % sur les valeurs,
  déclaré comme négligeable.
- La composition utilisée est celle de l'aliment cru correspondant.
- Le poids total après cuisson est une hypothèse de rendement explicite par recette.
- Énergie : valeur publiée si disponible ; sinon facteurs d'Atwater (4/4/9 ; fibres 2).
- Sodium : sel ajouté compté à 39,3 mg de Na par mg... (1 g NaCl = 393 mg Na).
- Aucune valeur n'est inventée : tout ingrédient non chiffrable est listé en "non_calcule".
"""
import csv, json, os

BASE = os.path.dirname(os.path.abspath(__file__))
FAO_CSV = os.path.join(BASE, "composition_fao2010.csv")
COMP_CSV = os.path.join(BASE, "composition_sources_complementaires.csv")

# ---------------------------------------------------------------- ingrédients "techniques"
# Documentés ici car non présents dans les tables : contribution nulle ou hypothèse déclarée.
# IMPORTANT : comme pour les tables FAO, toutes les valeurs ci-dessous sont exprimées
# PAR 100 G d'ingrédient (le calcul applique valeur x poids / 100).
TECH = {
    "EAU":   dict(label="Eau", kcal=0, prot=0, lip=0, cho=0, fib=0, na=0,
                  note="Contribution nulle. Le poids de l'eau est intégré au rendement de cuisson."),
    "SEL":   dict(label="Sel (chlorure de sodium)", kcal=0, prot=0, lip=0, cho=0, fib=0, na=39300,
                  note="100 g de sel = 39 300 mg de sodium, soit 393 mg de sodium par gramme de sel "
                       "(masse molaire de NaCl : 39,3 % de sodium). Repère OMS : < 5 g de sel/jour."),
    "CUBE":  dict(label="Cube d'assaisonnement (10 g)", kcal=150, prot=6.0, lip=4.0, cho=15.0, fib=0, na=15600,
                  note="Hypothèse : sel moyen 39,00 % au Sud-Bénin (Dossou-Yovo et al., IJIAS 2016) => un cube "
                       "de 10 g apporte 3,9 g de sel = 1 560 mg de sodium, soit 15 600 mg/100 g. Fourchette "
                       "plausible 1,7 à 5,4 g de sel par cube (jusqu'à 2 400 mg de sodium pour un cube "
                       "togolais à 64 % de sel) : la valeur retenue est donc un MINIMUM. Énergie comptée à "
                       "150 kcal/100 g (1,5 kcal/g : sel, glutamate, sucre, graisse, amidon), soit 15 kcal "
                       "pour un cube de 10 g."),
    "PIMENT": dict(label="Piment frais", kcal=0, prot=0, lip=0, cho=0, fib=0, na=0,
                  note="Quantité < 10 g par recette : contribution non chiffrée, considérée comme négligeable "
                       "(aucune valeur ouest-africaine fiable accessible)."),
    "GINGEMBRE": dict(label="Gingembre frais", kcal=0, prot=0, lip=0, cho=0, fib=0, na=0,
                  note="Quantité < 10 g par recette : contribution non chiffrée, négligeable."),
    "AIL":   dict(label="Ail", kcal=136, prot=6.1, lip=0.2, cho=25.8, fib=3.0, na=17,
                  note="FAO/INFOODS 2010, code 04_015."),
    "BICARB": dict(label="Bicarbonate / levure / kanwa", kcal=0, prot=0, lip=0, cho=0, fib=0, na=27400,
                  note="100 g de bicarbonate de sodium = 27 400 mg de sodium, soit 274 mg par gramme. "
                       "Quantité utilisée dans les recettes : 1 à 2 g."),
    "FEUILLES_LAURIER": dict(label="Aromates (laurier, thym local)", kcal=0, prot=0, lip=0, cho=0, fib=0, na=0,
                  note="Quantité < 2 g : contribution négligeable."),
    "BISSAP": dict(label="Calyces séchés d'oseille de Guinée (bissap)", kcal=0, prot=0, lip=0, cho=0, fib=0, na=0,
                  note="Infusion : les calyces séchés (10 à 20 g par litre) ne sont pas consommés. Aucune valeur "
                       "de composition ouest-africaine accessible pour l'infusion ; contribution en énergie et "
                       "en glucides considérée comme nulle (hypothèse déclarée). La FAO/INFOODS 2010 ne contient "
                       "que les feuilles de roselle (code 04_016, 42 kcal/100 g), non les calyces."),
    "MENTHE": dict(label="Menthe, vanille, cannelle, arômes", kcal=0, prot=0, lip=0, cho=0, fib=0, na=0,
                  note="Quantité < 3 g : contribution négligeable, non chiffrée."),
    "CITRON": dict(label="Jus de citron (voir FAO 05_014 pour le fruit entier)", kcal=36, prot=0.7, lip=0.5,
                  cho=6.3, fib=2.1, na=5, note="FAO/INFOODS 2010, code 05_014 (fruit entier)."),
}


def _f(v):
    if v is None:
        return None
    v = str(v).strip()
    if v == "":
        return None
    try:
        return float(v)
    except ValueError:
        return None


def load_tables():
    """Retourne {ref: dict(nutriments)} pour toutes les sources vérifiées."""
    db = {}
    with open(FAO_CSV, encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            db[row["code"]] = dict(
                label=row["aliment_fr"], source=row["source"],
                kcal=_f(row["energie_kcal"]), prot=_f(row["proteines_g"]), lip=_f(row["lipides_g"]),
                cho=_f(row["glucides_dispo_g"]), fib=_f(row["fibres_g"]), na=_f(row["na_mg"]),
                niveau="A - table FAO/INFOODS",
            )
    with open(COMP_CSV, encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            db[row["id"]] = dict(
                label=row["aliment"], source=row["source_complete"],
                kcal=_f(row["energie_kcal"]), prot=_f(row["proteines_g"]), lip=_f(row["lipides_g"]),
                cho=_f(row["glucides_dispo_g"]), fib=_f(row["fibres_g"]), na=_f(row["sodium_mg"]),
                niveau="B - étude évaluée par des pairs", note=row["note_methode"],
                confiance=row["confiance"],
            )
    for k, v in TECH.items():
        db[k] = dict(label=v["label"], source="Ingrédient technique — hypothèse documentée",
                     kcal=v["kcal"], prot=v["prot"], lip=v["lip"], cho=v["cho"], fib=v["fib"],
                     na=v["na"], niveau="C - hypothèse documentée", note=v["note"])
    return db


def atwater(prot, lip, cho, fib):
    p = prot or 0.0
    l = lip or 0.0
    c = cho or 0.0
    f = fib or 0.0
    return 4.0 * p + 9.0 * l + 4.0 * c + 2.0 * f


def compute_alternatives(recipe, db):
    """Fiche « tableau de portions alternatives » : chaque ingrédient est une option indépendante."""
    lignes = []
    for ing in recipe["ingredients"]:
        row = db[ing["ref"]]
        g = float(ing["g"])
        kcal = row["kcal"] if row.get("kcal") is not None else atwater(
            row.get("prot"), row.get("lip"), row.get("cho"), row.get("fib"))
        lignes.append(dict(
            nom=ing["nom"], portion_g=g, mesure=ing["mesure"],
            energie_kcal=round(kcal * g / 100.0),
            glucides_g=round(((row.get("cho") or 0) + (row.get("fib") or 0)) * g / 100.0, 1),
            proteines_g=round((row.get("prot") or 0) * g / 100.0, 1),
            lipides_g=round((row.get("lip") or 0) * g / 100.0, 1),
            fibres_g=round((row.get("fib") or 0) * g / 100.0, 1),
            sodium_mg=round((row.get("na") or 0) * g / 100.0),
            source=row["label"]))
    return dict(recette=recipe["id"], nom=recipe["nom"], mode="alternatives", lignes=lignes,
                portions=recipe["portions"], poids_total_cuit_g=recipe.get("poids_total_cuit_g"),
                hypothese_rendement=recipe.get("hypothese_rendement", ""), non_calcule=[],
                detail=[], total={}, par_portion={})


def compute(recipe, db):
    """Calcule la composition d'une recette et par portion servie."""
    if recipe.get("alternatives"):
        return compute_alternatives(recipe, db)
    tot = dict(kcal=0.0, prot=0.0, lip=0.0, cho=0.0, fib=0.0, na=0.0)
    detail, non_calcule, sources, na_non_chiffre = [], [], [], []
    for ing in recipe["ingredients"]:
        ref = ing["ref"]
        g = float(ing["g"])
        if ref not in db:
            non_calcule.append(f'{ing["nom"]} (référence {ref} absente des tables consultées)')
            continue
        row = db[ref]
        missing = [k for k in ("kcal", "prot", "lip", "cho") if row.get(k) is None]
        if missing:
            non_calcule.append(f'{ing["nom"]} ({", ".join(missing)} non disponible dans la source)')
        kcal = row["kcal"]
        if kcal is None:
            kcal = atwater(row.get("prot"), row.get("lip"), row.get("cho"), row.get("fib"))
        # frac_consomme : fraction des nutriments de l'ingrédient réellement consommée
        # (ex. rétention de protéines dans l'okara filtré du soja). 1,0 par défaut.
        fr = float(ing.get("frac_consomme", 1.0))
        if fr != 1.0:
            sources_note = ing.get("frac_note", "")
        contrib = dict(kcal=kcal * g / 100.0 * fr, prot=(row.get("prot") or 0) * g / 100.0 * fr,
                       lip=(row.get("lip") or 0) * g / 100.0 * fr, cho=(row.get("cho") or 0) * g / 100.0 * fr,
                       fib=(row.get("fib") or 0) * g / 100.0 * fr, na=(row.get("na") or 0) * g / 100.0 * fr)
        for k in tot:
            tot[k] += contrib[k]
        if row.get("na") is None:
            na_non_chiffre.append(ing["nom"])
        detail.append(dict(nom=ing["nom"], g=g, ref=ref, source_label=row["label"],
                           frac_consomme=fr, frac_note=ing.get("frac_note", ""), **contrib))
        sources.append(dict(ref=ref, aliment=row["label"], niveau=row["niveau"],
                            source=row.get("source", ""), note=row.get("note", ""),
                            confiance=row.get("confiance", "")))
    n = int(recipe["portions"])
    portion_g = round(recipe["poids_total_cuit_g"] / n, 1)
    per = {k: v / n for k, v in tot.items()}
    return dict(
        recette=recipe["id"], nom=recipe["nom"], portions=n,
        poids_total_cuit_g=recipe["poids_total_cuit_g"],
        hypothese_rendement=recipe.get("hypothese_rendement", ""),
        total={k: round(v, 1) for k, v in tot.items()},
        par_portion=dict(
            poids_g=portion_g,
            energie_kcal=round(per["kcal"]),
            glucides_g=round(per["cho"] + per["fib"], 1),
            glucides_disponibles_g=round(per["cho"], 1),
            proteines_g=round(per["prot"], 1),
            lipides_g=round(per["lip"], 1),
            fibres_g=round(per["fib"], 1),
            sodium_mg=round(per["na"] / 10.0) * 10,
            equivalent_sel_g=round(per["na"] * 2.54 / 1000.0, 2),
            sel_pct_repere_oms=round(per["na"] * 2.54 / 1000.0 / 5.0 * 100),
        ),
        sodium_non_chiffre=na_non_chiffre,
        repere_fibres_14g_1000kcal=round(14 * per["kcal"] / 1000.0, 1),
        detail=detail, non_calcule=non_calcule, sources=sources,
    )


def compute_all(recipes, out_json=None, out_csv=None):
    db = load_tables()
    res = [compute(r, db) for r in recipes]
    if out_json:
        with open(out_json, "w", encoding="utf-8") as fh:
            json.dump(res, fh, ensure_ascii=False, indent=1)
    if out_csv:
        with open(out_csv, "w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["id", "plat", "portions", "portion_g", "energie_kcal", "glucides_tot_g",
                        "glucides_dispo_g", "proteines_g", "lipides_g", "fibres_g",
                        "sodium_mg", "sel_equivalent_g", "sel_pct_repere_oms",
                        "ingredients_non_chiffres", "sodium_non_chiffre"])
            for r in res:
                if r.get("mode") == "alternatives":
                    for ln in r["lignes"]:
                        w.writerow([f'{r["recette"]}#{ln["nom"]}', f'{r["nom"]} — option : {ln["nom"]}',
                                    1, ln["portion_g"], ln["energie_kcal"], ln["glucides_g"], "",
                                    ln["proteines_g"], ln["lipides_g"], ln["fibres_g"],
                                    ln["sodium_mg"], "", "", ln["source"], ""])
                    continue
                p = r["par_portion"]
                w.writerow([r["recette"], r["nom"], r["portions"], p["poids_g"], p["energie_kcal"],
                            p["glucides_g"], p["glucides_disponibles_g"], p["proteines_g"],
                            p["lipides_g"], p["fibres_g"], p["sodium_mg"], p["equivalent_sel_g"],
                            p["sel_pct_repere_oms"], " ; ".join(r["non_calcule"]),
                            " ; ".join(r.get("sodium_non_chiffre", []))])
    return res


if __name__ == "__main__":
    db = load_tables()
    print(f"{len(db)} références de composition chargées")
    for k in ("04_017", "T7", "SEL", "CUBE"):
        print(k, "->", db[k]["label"], db[k].get("kcal"))
