"""Calcule l'index alphabétique du livre à partir du PDF généré.

Principe : on construit d'abord le livre avec un index vide (pages stables en
amont), puis on cherche chaque terme (et ses variantes locales) dans le texte
imprimé page par page ; les folios trouvés sont écrits dans
`08_livre/index_lignes.json`, qu'un second build incorpore.
Usage : python3 08_livre/make_index.py   (fait les deux builds lui-même)
"""
import json
import os
import subprocess
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
PDF = os.path.join(RACINE, "output", "MON_ASSIETTE_MON_DIABETE_livre.pdf")
SORTIE_JSON = os.path.join(ICI, "index_lignes.json")

TERMES = [
    ("Afitin (soumbala)", ["afitin", "soumbala", "néré"]),
    ("Akassa", ["akassa"]),
    ("Alloco", ["alloco"]),
    ("Amarante (gboma)", ["gboma", "amarante"]),
    ("Ananas", ["ananas"]),
    ("Arachide", ["arachide"]),
    ("Attiéké", ["attiéké"]),
    ("Aubergine", ["aubergine"]),
    ("Avocat", ["avocat"]),
    ("Banane", ["banane"]),
    ("Bissap", ["bissap", "hibiscus"]),
    ("Bol repère (250 ml)", ["bol moyen", "bol repère", "250 ml"]),
    ("Budget (manger moins cher)", ["budget", "moins cher", "économique"]),
    ("Carotte", ["carotte"]),
    ("Charge glycémique", ["charge glycémique"]),
    ("Cube d'assaisonnement", ["cube"]),
    ("Crincrin (corchorus)", ["crincrin", "corchorus"]),
    ("Diabète gestationnel", ["gestationnel"]),
    ("Egusi (graines de melon)", ["egusi"]),
    ("Équivalences ménagères", ["équivalence"]),
    ("Fibres", ["fibres"]),
    ("Feuilles de manioc", ["feuilles de manioc"]),
    ("Fonio", ["fonio"]),
    ("Foufou", ["foufou"]),
    ("Fruit (portion)", ["portion de fruit", "fruit entier"]),
    ("Gari", ["gari"]),
    ("Gingembre", ["gingembre"]),
    ("Glossaire", ["glossaire"]),
    ("Gombo", ["gombo"]),
    ("Grossesse et allaitement", ["grossesse", "allaitante", "enceinte"]),
    ("Glucides disponibles", ["glucides disponibles"]),
    ("Huile de palme rouge", ["palme rouge"]),
    ("Hypoglycémie (règle 15-15)", ["hypoglycémie", "15-15"]),
    ("Igname", ["igname"]),
    ("Index glycémique", ["index glycémique"]),
    ("Insuline", ["insuline"]),
    ("Jeûne et fêtes", ["jeûne", "ramadan"]),
    ("Louche", ["louche"]),
    ("Maïs", ["maïs"]),
    ("Mangue", ["mangue"]),
    ("Manioc", ["manioc"]),
    ("Matières grasses (mesurer)", ["matière grasse", "matières grasses"]),
    ("Moringa", ["moringa"]),
    ("Niébé", ["niébé"]),
    ("Niveaux d'affirmation A/B/C", ["niveau a", "niveau b", "niveau c"]),
    ("Œuf", ["œuf"]),
    ("Oignon, ail, piment", ["oignon"]),
    ("Orange et agrumes", ["orange", "mandarine"]),
    ("Paume (portion de protéine)", ["paume"]),
    ("Papaye", ["papaye"]),
    ("Patate douce", ["patate douce"]),
    ("Plantain", ["plantain"]),
    ("Poisson fumé", ["fumé"]),
    ("Poisson frais", ["poisson frais", "poisson"]),
    ("Poignée et pouce (mesures)", ["poignée", "pouce entier"]),
    ("Portion repère", ["portion repère", "portions repères"]),
    ("Poulet et volaille", ["poulet"]),
    ("Règle des 15-15", ["15-15"]),
    ("Riz", ["riz"]),
    ("Sel et sodium", ["sodium", "sel :"]),
    ("Sorgho", ["sorgho"]),
    ("Taro et macabo", ["taro", "macabo"]),
    ("Tomate", ["tomate"]),
    ("Verre bamboo (215 ml)", ["bamboo"]),
    ("Vernonia (ndolé)", ["vernonia", "ndolé"]),
    ("Voandzou", ["voandzou"]),
    ("Wagashi", ["wagashi"]),
    ("Méthode de l'assiette", ["méthode de l'assiette", "moitié légumes"]),
    ("Ménus de la semaine", ["menus de la semaine", "modèle 1 800", "modèle 2 000"]),
    ("Gargotes et repas de rue", ["gargote", "rue"]),
    ("Cérémonies et fêtes", ["cérémon", "fête"]),
    ("Conservation sans frigo", ["sans réfrigérateur", "sans frigo", "conservation"]),
    ("Calcul des valeurs (méthode)", ["atwater", "facteurs d'atwater"]),
]


def pages_par_terme():
    import pymupdf
    doc = pymupdf.open(PDF)
    textes = []
    for i, pg in enumerate(doc):
        t = pg.get_text()
        tl = t.lower()
        if (t.strip().upper().startswith("SOMMAIRE")
                or "partie v · outil 09" in tl
                or "index alphabétique : aliments" in tl):
            textes.append("")
        else:
            textes.append(tl)
    lignes = []
    for label, variantes in TERMES:
        pages = []
        for i, t in enumerate(textes):
            if any(v in t for v in variantes):
                pages.append(i + 1)
        if pages:
            lignes.append([label, ", ".join(str(p) for p in pages[:9]) +
                           ("…" if len(pages) > 9 else "")])
    lignes.sort(key=lambda l: _cle(l[0]))
    return lignes


def _cle(s):
    import unicodedata
    return unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore")


def main():
    for _ in range(2):  # build 1 : index vide -> build 2 : index rempli
        subprocess.run([sys.executable, os.path.join(ICI, "build_livre.py")],
                       check=True, cwd=ICI)
        lignes = pages_par_terme()
        with open(SORTIE_JSON, "w", encoding="utf-8") as f:
            json.dump(lignes, f, ensure_ascii=False, indent=1)
        print(f"index : {len(lignes)} termes")
    return SORTIE_JSON


if __name__ == "__main__":
    main()
