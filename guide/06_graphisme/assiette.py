# -*- coding: utf-8 -*-
"""
ILLUSTRATION D'ASSIETTE VECTORIELLE — vue du dessus
===================================================
Conforme à la charte (ÉTAPE 2) : « illustration d'assiette vectorielle vue du dessus
(bol 250 ml et assiette Ø 22 cm) avec secteurs proportionnels aux grammes réels ».

MÉTHODE (documentée, reproductible)
-----------------------------------
1. Chaque ingrédient portant une référence de composition est classé dans un des cinq
   groupes du Guide alimentaire du Bénin : féculent, légume, protéine, matière grasse, fruit.
2. Les ingrédients non alimentaires (eau, sel), les aromates de moins de 20 g (piment, ail,
   gingembre, afitin, laurier, menthe, vanille, calyces de bissap) et le sucre ajouté sont
   EXCLUS du dessin : ils ne représentent pas une part visible de l'assiette.
3. Les grammes crus des ingrédients restants sont mis à l'échelle du POIDS DE LA PORTION
   (poids total cuit ÷ nombre de portions) : la cuisson modifie la teneur en eau, pas la
   proportion relative des familles dans l'assiette. L'aire de chaque secteur est donc
   proportionnelle à la part de chaque famille dans la portion servie.
4. Les oléagineux (arachide, graines de melon, amandes de palme) sont classés en
   « matière grasse » quand la quantité dépasse 40 g par recette, sinon en « protéine
   végétale » — leur double nature est signalée dans la fiche.
"""
import math

from reportlab.lib.colors import HexColor

from charte import (BRUN, BRUN_35, BRUN_60, GROUPE_COULEUR, GROUPE_LABEL, IVOIRE,
                    SABLE, SABLE_FONCE, VERT_OLIVE, enregistrer_polices, FONTS)

F = enregistrer_polices()

# ---------------------------------------------------------------- classification
PREFIXES = {
    "01_": "feculent",       # céréales
    "02_": "feculent",       # tubercules et plantain
    "03_": "proteine",       # légumineuses
    "04_": "legume",         # légumes (ail traité comme aromate)
    "05_": "fruit",          # fruits
    "06_": "oleagineux",     # traité à part
    "07_": "proteine",       # viandes
    "08_": "proteine",       # œufs
    "09_": "proteine",       # poissons
    "10_": "proteine",       # lait et produits laitiers
    "11_": "matiere_grasse",  # huiles
}
COMPLEMENTAIRES = {
    "T1": "feculent", "T2": "feculent", "T7": "feculent", "T8": "feculent",
    "T9": "feculent", "T10": "feculent",
    "T3": "proteine", "T4": "proteine", "T11": "legume", "T5": "legume",
}
EXCLUS = {"EAU", "SEL", "PIMENT", "GINGEMBRE", "AIL", "BICARB", "FEUILLES_LAURIER",
          "BISSAP", "MENTHE", "CITRON", "13_002", "T6", "CUBE"}
AROMATES_REF = {"04_015"}   # ail (table FAO) — quantité toujours < 20 g


def groupes(recette, resultat=None):
    """Retourne {groupe: grammes par portion} pour l'illustration d'assiette."""
    portion = (recette["poids_total_cuit_g"] / recette["portions"]) if not recette.get("alternatives") else 0
    bruts = {}
    total_brut = 0.0
    for ing in recette["ingredients"]:
        ref = ing["ref"]
        g = float(ing["g"])
        if ref in EXCLUS or ref in AROMATES_REF or g <= 0:
            continue
        if g < 20 and ref not in COMPLEMENTAIRES and not ref.startswith(("07_", "08_", "09_", "11_", "03_")):
            # aromate ou condiment en quantité non visible dans l'assiette
            if ref.startswith("06_"):
                continue
            if ref.startswith("04_") and g < 20:
                continue
        if ref.startswith("06_"):
            grp = "matiere_grasse" if g >= 40 else "proteine"
        else:
            grp = PREFIXES.get(ref[:3]) or COMPLEMENTAIRES.get(ref)
        if grp is None:
            continue
        bruts[grp] = bruts.get(grp, 0.0) + g
        total_brut += g
    if total_brut <= 0:
        return {}, portion
    if portion > 0:
        echelle = portion / total_brut
    else:
        echelle = 1.0 / recette["portions"]
    return {k: round(v * echelle) for k, v in bruts.items()}, portion


def _secteurs(c, cx, cy, r, valeurs, couleurs, r_int=0.0, decalage=90.0):
    """Dessine des secteurs circulaires proportionnels à `valeurs`."""
    total = float(sum(valeurs)) or 1.0
    ang = decalage
    for v, col in zip(valeurs, couleurs):
        extent = -360.0 * v / total
        c.setFillColor(col)
        c.setStrokeColor(IVOIRE)
        c.setLineWidth(1.2)
        if r_int > 0:
            c.saveState()
            p = c.beginPath()
            p.moveTo(cx + r_int * math.cos(math.radians(ang)), cy + r_int * math.sin(math.radians(ang)))
            p.lineTo(cx + r * math.cos(math.radians(ang)), cy + r * math.sin(math.radians(ang)))
            p.arcTo(cx - r, cy - r, cx + r, cy + r, ang, extent)
            p.lineTo(cx + r_int * math.cos(math.radians(ang + extent)),
                     cy + r_int * math.sin(math.radians(ang + extent)))
            p.arcTo(cx - r_int, cy - r_int, cx + r_int, cy + r_int, ang + extent, -extent)
            p.close()
            c.drawPath(p, fill=1, stroke=1)
            c.restoreState()
        else:
            c.wedge(cx - r, cy - r, cx + r, cy + r, ang, extent, stroke=1, fill=1)
        ang += extent


def dessiner_assiette(c, cx, cy, rayon, grp, titre="Ma portion", legende=True, bol=False):
    """Assiette vue du dessus, secteurs proportionnels aux grammes de chaque famille."""
    ordre = ["feculent", "legume", "proteine", "matiere_grasse", "fruit"]
    presentes = [g for g in ordre if grp.get(g, 0) > 0]
    # 1. assiette (bord)
    c.setFillColor(IVOIRE)
    c.setStrokeColor(SABLE_FONCE)
    c.setLineWidth(1.1)
    c.circle(cx, cy, rayon, stroke=1, fill=1)
    c.setFillColor(HexColor("#FFFFFF"))
    c.circle(cx, cy, rayon * 0.86, stroke=0, fill=1)
    # 2. contenu
    if bol:
        # bol de 250 ml : cercle plus petit, vue du dessus, contenu liquide
        rb = rayon * 0.62
        c.setFillColor(SABLE)
        c.setStrokeColor(SABLE_FONCE)
        c.circle(cx, cy, rb, stroke=1, fill=1)
        c.setFillColor(HexColor("#F7F1E4"))
        c.circle(cx, cy, rb * 0.9, stroke=0, fill=1)
        if presentes:
            c.saveState()
            p = c.beginPath()
            p.circle(cx, cy, rb * 0.88)
            c.clipPath(p, stroke=0, fill=0)
            _secteurs(c, cx, cy, rb * 0.88, [grp[g] for g in presentes],
                      [GROUPE_COULEUR[g] for g in presentes])
            c.restoreState()
    else:
        rc = rayon * 0.80
        c.saveState()
        p = c.beginPath()
        p.circle(cx, cy, rc)
        c.clipPath(p, stroke=0, fill=0)
        _secteurs(c, cx, cy, rc, [grp[g] for g in presentes],
                  [GROUPE_COULEUR[g] for g in presentes])
        c.restoreState()
        c.setFillColor(HexColor("#FFFFFF"))
        c.setStrokeColor(SABLE_FONCE)
        c.setLineWidth(0.7)
        c.circle(cx, cy, rc * 0.16, stroke=1, fill=1)
    # 3. légende
    if legende:
        y = cy - rayon - 10
        c.setFont(F["sans_bd"], 7.2)
        c.setFillColor(BRUN)
        c.drawCentredString(cx, y, titre.upper())
        y -= 11
        total = sum(grp[g] for g in presentes) or 1
        for g in presentes:
            c.setFillColor(GROUPE_COULEUR[g])
            c.setStrokeColor(GROUPE_COULEUR[g])
            c.rect(cx - rayon * 0.85, y - 2.4, 6, 6, stroke=0, fill=1)
            c.setFont(F["sans"], 7.0)
            c.setFillColor(BRUN_60)
            txt = f'{GROUPE_LABEL[g]} — {grp[g]:.0f} g ({grp[g] / total * 100:.0f} %)'
            c.drawString(cx - rayon * 0.85 + 10, y - 1, txt)
            y -= 9.5
    return presentes


def dessiner_repere_portion(c, x, y, largeur, recette, resultat):
    """Encadré « portion repère » : poids, mesure ménagère, texte d'individualisation."""
    pr = recette["portion_repere"]
    p = resultat["par_portion"]
    c.setFillColor(SABLE)
    c.setStrokeColor(SABLE_FONCE)
    c.setLineWidth(0.8)
    c.roundRect(x, y, largeur, 46, 3, stroke=1, fill=1)
    c.setFont(F["sans_bd"], 8.0)
    c.setFillColor(BRUN)
    c.drawString(x + 8, y + 32, "MA PORTION REPÈRE")
    c.setFont(F["mono_bd"], 12.5)
    c.setFillColor(HexColor("#2E4A6B"))
    c.drawString(x + 8, y + 16, f'{p["poids_g"]:.0f} g')
    c.setFont(F["sans"], 7.4)
    c.setFillColor(BRUN_60)
    mesure = pr["mesure"]
    if len(mesure) > 62:
        mesure = mesure[:60].rsplit(" ", 1)[0] + "…"
    c.drawString(x + 52, y + 20, mesure)
    c.setFont(F["sans_it"], 6.9)
    c.drawString(x + 52, y + 9, "Repère à individualiser avec votre soignant.")
    return y - 6
