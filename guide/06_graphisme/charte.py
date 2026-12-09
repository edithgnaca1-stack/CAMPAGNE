# -*- coding: utf-8 -*-
"""
CHARTE GRAPHIQUE IMPLÉMENTÉE — MON ASSIETTE, MON DIABÈTE
========================================================
Traduction exécutable de `02_conception/ETAPE2_conception_editoriale.md`.

Format, marges, grille, palette, typographies, couleurs de section, pictogrammes.

SUBSTITUTION TYPOGRAPHIQUE (déclarée) : l'environnement de production ne dispose pas d'un
accès aux polices commerciales Poppins/Montserrat ni à une serif humaniste licenciée.
Les polices libres installées sont utilisées :
  - Titres, UI, chiffres : **Bitstream Vera Sans** (Vera.ttf / VeraBd.ttf / VeraIt.ttf) —
    sans-serif humaniste à géométrie régulière, métriquement proche d'une grotesque moderne.
  - Corps de texte : **DejaVu Serif** (DejaVuSerif.ttf / DejaVuSerif-Bold.ttf) — serif
    humaniste, forte couverture Unicode (accents français, « », —, ×, ≈, µ).
  - Chiffres tabulaires des tableaux nutritionnels : **DejaVu Sans Mono**.
Le remplacement par Poppins (titres) et une serif humaniste du commerce (corps) se fait en
changeant uniquement les constantes FONTS_* ci-dessous : aucune mise en page n'est codée en dur.
"""
import os

from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# ------------------------------------------------------------------ format
LARGEUR_MM = 210
HAUTEUR_MM = 270
# Fond perdu optionnel (impression) : FOND_PERDU_MM=5 étend la page de 5 mm
# par bord ; toutes les marges suivent, le contenu reste identique au rogné.
BLEED_MM = float(os.environ.get("FOND_PERDU_MM", "0"))
PAGE = ((LARGEUR_MM + 2 * BLEED_MM) * mm, (HAUTEUR_MM + 2 * BLEED_MM) * mm)

MARGE_EXT = (16 + BLEED_MM) * mm      # petit fond
MARGE_INT = (20 + BLEED_MM) * mm      # gouttière (reliure)
MARGE_HAUT = (15 + BLEED_MM) * mm
MARGE_BAS = (18 + BLEED_MM) * mm

COLONNES = 12
GOUTTIERE = 4 * mm


def grille(largeur_utile):
    """Largeur d'une colonne de la grille de 12 colonnes."""
    return (largeur_utile - (COLONNES - 1) * GOUTTIERE) / COLONNES


def contenu_rect(page_index, gauche=True):
    """Rectangle de contenu (x, y, largeur, hauteur) selon le côté de la page.

    page_index : numéro de page dans le document (0 = première).
    Dans une double page, la page de gauche (verso) a sa gouttière à droite,
    la page de droite (recto) a sa gouttière à gauche.
    """
    W, H = PAGE
    if gauche:
        x = MARGE_EXT
    else:
        x = MARGE_INT
    y = MARGE_BAS
    return x, y, W - x - (MARGE_INT if gauche else MARGE_EXT), H - MARGE_HAUT - MARGE_BAS


# ------------------------------------------------------------------ palette
IVOIRE = HexColor("#FBF6EC")      # fond papier
BRUN = HexColor("#2C2118")        # texte courant
ROUGE_BRIQUE = HexColor("#C8462B")  # accent principal, titres de section
VERT_OLIVE = HexColor("#3F6B3A")  # légumes, validation
OCRE = HexColor("#D9A03C")        # féculents, énergie
INDIGO = HexColor("#2E4A6B")      # protéines, information
ALERTE = HexColor("#A3231C")      # précautions, alertes
SABLE = HexColor("#E4DAC7")       # fonds d'encadrés
BLANC = HexColor("#FFFFFF")

# déclinaisons techniques
IVOIRE_FONCE = HexColor("#F3EBDB")
BRUN_60 = HexColor("#6E6259")
BRUN_35 = HexColor("#A79C93")
SABLE_FONCE = HexColor("#D6C9B0")

# ------------------------------------------------------------------ couleurs de section (12)
COULEURS_SECTION = {
    "petits_dejeuners": HexColor("#D9A03C"),   # ocre
    "cereales":         HexColor("#C08A2E"),   # ocre brun
    "tubercules":       HexColor("#A9682F"),   # terre
    "legumineuses":     HexColor("#7A7A32"),   # olive jaune
    "sauces":           HexColor("#C8462B"),   # rouge brique
    "poissons":         HexColor("#2E4A6B"),   # indigo
    "viandes":          HexColor("#8C3A2B"),   # brique foncé
    "legumes":          HexColor("#3F6B3A"),   # vert olive
    "diners":           HexColor("#4A6B7A"),   # bleu ardoise
    "collations":       HexColor("#8A9A3B"),   # vert amande
    "desserts":         HexColor("#B5643C"),   # cannelle
    "boissons":         HexColor("#7A3B57"),   # grenat
}

LABELS_SECTION = {
    "petits_dejeuners": "Petits-déjeuners",
    "cereales": "Céréales et pâtes",
    "tubercules": "Tubercules et plantain",
    "legumineuses": "Légumineuses",
    "sauces": "Sauces",
    "poissons": "Poissons",
    "viandes": "Viandes et volailles",
    "legumes": "Légumes",
    "diners": "Dîners légers",
    "collations": "Collations",
    "desserts": "Desserts",
    "boissons": "Boissons",
}

# ------------------------------------------------------------------ couleurs de l'assiette
GROUPE_COULEUR = {
    "feculent": OCRE,
    "legume": VERT_OLIVE,
    "proteine": INDIGO,
    "matiere_grasse": ROUGE_BRIQUE,
    "fruit": HexColor("#B5643C"),
}
GROUPE_LABEL = {
    "feculent": "Féculent",
    "legume": "Légumes",
    "proteine": "Protéine",
    "matiere_grasse": "Matière grasse",
    "fruit": "Fruit",
}

# ------------------------------------------------------------------ typographies
_VERA = "/usr/local/lib/python3.11/dist-packages/reportlab/fonts"
_DEJAVU = "/usr/share/fonts/truetype/dejavu"
_POLICES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "polices")

FONTS = {
    "sans":       "Tinos",
    "sans_bd":    "Tinos-Bold",
    "sans_it":    "Tinos-Italic",
    "sans_bd_it": "Tinos-BoldItalic",
    "serif":      "Tinos",
    "serif_bd":   "Tinos-Bold",
    "mono":       "DejaVuSansMono",
    "mono_bd":    "DejaVuSansMono-Bold",
}

_enregistrees = False


def enregistrer_polices():
    global _enregistrees
    if _enregistrees:
        return FONTS
    specs = [
        ("DejaVuSans", os.path.join(_DEJAVU, "DejaVuSans.ttf")),
        ("DejaVuSans-Bold", os.path.join(_DEJAVU, "DejaVuSans-Bold.ttf")),
        ("Vera", os.path.join(_VERA, "Vera.ttf")),
        ("Vera-Bold", os.path.join(_VERA, "VeraBd.ttf")),
        ("Vera-Italic", os.path.join(_VERA, "VeraIt.ttf")),
        ("Vera-BoldItalic", os.path.join(_VERA, "VeraBI.ttf")),
        ("DejaVuSerif", os.path.join(_DEJAVU, "DejaVuSerif.ttf")),
        ("DejaVuSerif-Bold", os.path.join(_DEJAVU, "DejaVuSerif-Bold.ttf")),
        ("DejaVuSansMono", os.path.join(_DEJAVU, "DejaVuSansMono.ttf")),
        ("DejaVuSansMono-Bold", os.path.join(_DEJAVU, "DejaVuSansMono-Bold.ttf")),
    ]
    specs += [(nom, os.path.join(_POLICES, fichier)) for nom, fichier in [
        ("Tinos", "Tinos-Regular.ttf"), ("Tinos-Bold", "Tinos-Bold.ttf"),
        ("Tinos-Italic", "Tinos-Italic.ttf"), ("Tinos-BoldItalic", "Tinos-BoldItalic.ttf")]]
    for nom, chemin in specs:
        if os.path.exists(chemin):
            pdfmetrics.registerFont(TTFont(nom, chemin))
        else:
            raise FileNotFoundError(f"Police introuvable : {chemin}")
    from reportlab.lib.fonts import addMapping
    addMapping("DejaVuSans", 0, 0, "DejaVuSans")
    addMapping("DejaVuSans", 1, 0, "DejaVuSans-Bold")
    addMapping("DejaVuSans", 0, 1, "Vera-Italic")
    addMapping("DejaVuSans", 1, 1, "Vera-BoldItalic")
    addMapping("Vera", 0, 0, "Vera")
    addMapping("Vera", 1, 0, "Vera-Bold")
    addMapping("Vera", 0, 1, "Vera-Italic")
    addMapping("Vera", 1, 1, "Vera-BoldItalic")
    _enregistrees = True
    return FONTS


# ------------------------------------------------------------------ corps de texte
CORPS = 12            # pt — corps de texte (charte : 9,5 à 10 pt)
INTERLIGNE = CORPS * 1.5
CORPS_PETIT = 8.2
INTERLIGNE_PETIT = CORPS_PETIT * 1.3
TITRE_FICHE = 25       # pt — nom du plat
TITRE_SECTION = 30
SOUS_TITRE = 11.5
LEGENDE = 7.6
CHIFFRE_NUTRITION = 15

# ------------------------------------------------------------------ pictogrammes
def dessiner_horloge(c, x, y, r, couleur=BRUN):
    c.saveState()
    c.setStrokeColor(couleur); c.setLineWidth(0.9); c.setFillColor(HexColor("#00000000"))
    c.circle(x, y, r, stroke=1, fill=0)
    c.setLineWidth(0.9)
    c.line(x, y, x, y + r * 0.58)
    c.line(x, y, x + r * 0.42, y - r * 0.18)
    c.restoreState()


def dessiner_francs(c, x, y, r, n, couleur=BRUN):
    """n pièces empilées (1 à 3) pour le niveau de coût."""
    c.saveState()
    for i in range(3):
        actif = i < n
        c.setFillColor(couleur if actif else HexColor("#00000000"))
        c.setStrokeColor(couleur); c.setLineWidth(0.8)
        c.circle(x + i * r * 0.85, y, r * 0.42, stroke=1, fill=1 if actif else 0)
    c.restoreState()


def dessiner_casserole(c, x, y, r, couleur=BRUN):
    c.saveState()
    c.setStrokeColor(couleur); c.setLineWidth(1.0); c.setFillColor(HexColor("#00000000"))
    c.rect(x - r, y - r * 0.55, r * 1.7, r * 1.0, stroke=1, fill=0)
    c.line(x + r * 0.7, y, x + r * 1.35, y)
    c.setLineWidth(0.8)
    for dx in (-r * 0.45, 0, r * 0.45):
        c.line(x + dx, y + r * 0.55, x + dx, y + r * 0.95)
    c.restoreState()


def dessiner_frigo_barre(c, x, y, r, couleur=BRUN):
    """Flocon barré = « se passe de réfrigérateur »."""
    c.saveState()
    c.setStrokeColor(couleur); c.setLineWidth(1.0)
    for a in range(3):
        ang = a * 60.0
        import math
        dx = r * math.cos(math.radians(ang)); dy = r * math.sin(math.radians(ang))
        c.line(x - dx, y - dy, x + dx, y + dy)
    c.setLineWidth(1.4); c.setStrokeColor(ALERTE)
    c.line(x - r * 1.1, y - r * 1.1, x + r * 1.1, y + r * 1.1)
    c.restoreState()


def dessiner_livre(c, x, y, r, couleur=BRUN):
    c.saveState()
    c.setStrokeColor(couleur); c.setLineWidth(0.9); c.setFillColor(HexColor("#00000000"))
    c.rect(x - r, y - r * 0.75, r * 2, r * 1.5, stroke=1, fill=0)
    c.line(x, y - r * 0.75, x, y + r * 0.75)
    c.restoreState()


ICONES = {
    "temps": dessiner_horloge,
    "cout": dessiner_francs,
    "cuisson": dessiner_casserole,
    "sans_frigo": dessiner_frigo_barre,
}
