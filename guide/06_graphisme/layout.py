# -*- coding: utf-8 -*-
"""
MISE EN PAGE — MON ASSIETTE, MON DIABÈTE (Partie III : les 30 fiches)
=====================================================================
Génère les doubles pages « plat / recette » conformes au modèle obligatoire de
l'ÉTAPE 2, les 6 petites fiches, la page de méthode et les pages de section.

Sortie : `guide/output/MON_ASSIETTE_MON_DIABETE_partie3_fiches.pdf`

Modèle de double page (ÉTAPE 2, §7) :
  PAGE DE GAUCHE = le plat     : numéro + section, nom, nom local, zone, phrase-choc,
                                 illustration d'assiette vectorielle, présentation,
                                 origine documentée (niveau B), pied de page.
  PAGE DE DROITE = la recette  : ingrédients en mesures ménagères, étapes, encadré
                                 technique, conseils, adaptations, puis ZONE C
                                 (valeurs calculées + « Mon assiette » + précautions).

Convention interne : `paragraphe()` renvoie la ligne de base de la ligne SUIVANTE
(c'est-à-dire le bas du bloc plus l'interligne), ce qui rend l'empilement sûr.
"""
import math
import re
import os
import sys

from reportlab.lib.colors import Color, HexColor
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfgen import canvas as rl_canvas

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)

from charte import (ALERTE, BLANC, BRUN, BRUN_35, BRUN_60, COULEURS_SECTION, CORPS,
                    CORPS_PETIT, FONTS, GROUPE_COULEUR, GROUPE_LABEL, INDIGO, INTERLIGNE,
                    IVOIRE, IVOIRE_FONCE, LABELS_SECTION, MARGE_BAS, MARGE_EXT,
                    MARGE_HAUT, MARGE_INT, OCRE, PAGE, ROUGE_BRIQUE, SABLE, SABLE_FONCE,
                    VERT_OLIVE, dessiner_casserole, dessiner_francs, dessiner_frigo_barre,
                    dessiner_horloge, enregistrer_polices)
import assiette
from visuels import photo_recette, CREDIT

F = enregistrer_polices()

TITRE_LIVRE = "MON ASSIETTE, MON DIABÈTE"
SOUS_TITRE = ("Le guide alimentaire africain pour vivre avec le diabète "
              "sans renoncer à sa culture")


# ------------------------------------------------------------------ journal de mise en page
TRONCATURES = []   # (fiche, bloc, nombre d'éléments omis) — imprimé par build_pdf


def noter_troncature(tag, bloc, n):
    if n:
        TRONCATURES.append((tag, bloc, n))


# ------------------------------------------------------------------ utilitaires texte
def largeur(txt, fonte, taille):
    return pdfmetrics.stringWidth(txt, fonte, taille)


def couper(txt, fonte, taille, max_l):
    """Coupe un texte en lignes tenant dans `max_l` points (césure aux espaces)."""
    mots = txt.split()
    lignes, cur = [], ""
    for m in mots:
        essai = (cur + " " + m).strip()
        if largeur(essai, fonte, taille) <= max_l:
            cur = essai
        else:
            if cur:
                lignes.append(cur)
            cur = m
            while largeur(cur, fonte, taille) > max_l and len(cur) > 1:
                k = len(cur)
                while k > 1 and largeur(cur[:k], fonte, taille) > max_l:
                    k -= 1
                lignes.append(cur[:k])
                cur = cur[k:]
    if cur:
        lignes.append(cur)
    return lignes


def _ecrire_ligne_justifiee(c, ligne, x, y, w, fonte, taille, justifie):
    if not justifie or len(ligne.split()) < 2:
        c.drawString(x, y, ligne)
        return
    mots = ligne.split()
    naturelle = largeur(ligne, fonte, taille)
    if not justifie or naturelle > w - 1:
        c.drawString(x, y, ligne)
        return
    espace = (w - sum(largeur(m, fonte, taille) for m in mots)) / (len(mots) - 1)
    if espace > taille * 0.9:      # dernière ligne ou ligne très courte : non justifiée
        c.drawString(x, y, ligne)
        return
    xx = x
    for i, m in enumerate(mots):
        c.drawString(xx, y, m)
        xx += largeur(m, fonte, taille) + espace


def paragraphe(c, txt, x, y, w, fonte=None, taille=CORPS, inter=None, couleur=BRUN,
               align="just", retrait=0):
    """Écrit un paragraphe ; renvoie la ligne de base de la ligne suivante."""
    fonte = fonte or F["serif"]
    inter = inter or taille * 1.5
    c.setFont(fonte, taille)
    c.setFillColor(couleur)
    lignes = couper(txt, fonte, taille, w - retrait)
    for i, ligne in enumerate(lignes):
        just = (align == "just") and (i < len(lignes) - 1)
        _ecrire_ligne_justifiee(c, ligne, x + retrait, y, w - retrait, fonte, taille, just)
        y -= inter
    return y - inter * 0.22        # ligne de base suivante + respiration


def tronquer_phrases(txt, fonte, taille, w, inter, dispo):
    """Réduit `txt` à ses phrases COMPLÈTES tenant dans `dispo` (une négation coupée
    inverserait le sens : on ne coupe jamais au milieu d'une phrase). Renvoie "" si
    même la première phrase ne tient pas."""
    if hauteur_texte(txt, fonte, taille, w, inter) <= dispo:
        return txt
    import re as _re
    out = ""
    for ph in _re.split(r"(?<=[.!?…])\s+", txt):
        cand = (out + " " + ph).strip()
        if hauteur_texte(cand, fonte, taille, w, inter) <= dispo:
            out = cand
        else:
            break
    return (out + " …") if out and out != txt else (out if out == txt else "")


def hauteur_texte(txt, fonte, taille, w, inter=None):
    inter = inter or taille * 1.5
    return len(couper(txt, fonte, taille, w)) * inter


def titre(c, txt, x, y, w, fonte=None, taille=13, couleur=BRUN, caps=True, filet=None):
    fonte = fonte or F["sans_bd"]
    t = txt.upper() if caps else txt
    c.setFont(fonte, taille)
    c.setFillColor(couleur)
    for l in couper(t, fonte, taille, w):
        c.drawString(x, y, l)
        y -= taille * 1.18
    if filet:
        c.setStrokeColor(filet)
        c.setLineWidth(0.9)
        c.line(x, y + taille * 0.45, x + w, y + taille * 0.45)
        y -= 4
    return y


def liste_puces(c, items, x, y, w, taille=CORPS_PETIT, couleur=BRUN, puce="\u2022",
                interligne=None, fonte=None, retrait_puce=8, y_min=None, couleur_puce=None,
                pied=None, tag=None):
    """Liste à puces ; si `y_min` est atteint, les puces restantes sont omises et, si
    `pied` est fourni, une note de bas de colonne l'indique honnêtement."""
    fonte = fonte or F["serif"]
    interligne = interligne or taille * 1.30
    couleur_puce = couleur_puce or ROUGE_BRIQUE
    omis = 0
    for it in items:
        if y_min is not None and y - hauteur_texte(it, fonte, taille, w - retrait_puce,
                                                    interligne) < y_min:
            omis += 1
            continue
        if omis:
            continue
        c.setFont(F["sans_bd"], taille)
        c.setFillColor(couleur_puce)
        c.drawString(x, y, puce)
        y = paragraphe(c, it, x + retrait_puce, y, w - retrait_puce, fonte=fonte,
                       taille=taille, inter=interligne, couleur=couleur, align="left")
        y -= interligne * 0.42
    if omis and tag:
        noter_troncature(tag, "liste", omis)
    if omis and pied:
        c.setFont(F["sans_it"], 6.4)
        c.setFillColor(BRUN_35)
        c.drawString(x, y - 1, pied.replace("{n}", str(omis)))
        y -= 9
    return y


def liste_numeros(c, items, x, y, w, taille=CORPS, couleur=BRUN, fonte=None, y_min=None,
                  pied=None, tag=None, debut=1):
    fonte = fonte or F["serif"]
    interligne = taille * 1.34
    omis = 0
    for idx, it in enumerate(items):
        i = idx + debut
        if y_min is not None and y - hauteur_texte(it, fonte, taille, w - 17,
                                                    interligne) < y_min:
            omis = len(items) - idx
            break
        c.setFont(F["sans_bd"], taille * 0.95)
        c.setFillColor(ROUGE_BRIQUE)
        c.drawRightString(x + 11, y, f"{i:02d}")
        y = paragraphe(c, it, x + 17, y, w - 17, fonte=fonte, taille=taille,
                       inter=interligne, couleur=couleur, align="left")
        y -= interligne * 0.15
    if omis:
        if tag:
            noter_troncature(tag, "étapes", omis)
        if pied:
            c.setFont(F["sans_it"], 6.4)
            c.setFillColor(BRUN_35)
            c.drawString(x, y - 1, pied.replace("{n}", str(omis)))
            y -= 9
    return y


# ------------------------------------------------------------------ habillage de page
def fond_page(c, couleur=IVOIRE):
    W, H = PAGE
    c.setFillColor(couleur)
    c.rect(0, 0, W, H, stroke=0, fill=1)


def bandeau(c, couleur, hauteur, y=None, texte=None, texte_couleur=IVOIRE, num=None):
    W, H = PAGE
    y = (H - hauteur) if y is None else y
    c.setFillColor(couleur)
    c.rect(0, y, W, hauteur, stroke=0, fill=1)
    if texte:
        c.setFont(F["sans_bd"], 8.6)
        c.setFillColor(texte_couleur)
        c.drawString(MARGE_EXT, y + hauteur / 2 - 3, texte.upper())
    if num is not None:
        c.setFont(F["sans_bd"], 15)
        c.setFillColor(texte_couleur)
        c.drawRightString(W - MARGE_EXT, y + hauteur / 2 - 5.5, f"{num:02d}")
    return y


def pied_page(c, gauche, numero, couleur=BRUN_35):
    W, H = PAGE
    y = MARGE_BAS * 0.42
    c.setFont(F["sans"], 6.8)
    c.setFillColor(couleur)
    if gauche:
        c.drawString(MARGE_EXT, y, TITRE_LIVRE)
        c.drawRightString(W - MARGE_INT, y, f"{numero}")
    else:
        c.drawString(MARGE_INT, y, f"{numero}")
        c.drawRightString(W - MARGE_EXT, y, "Partie III : Les recettes")


def pictos_ligne(c, x, y, recette):
    """Icônes : préparation, cuisson, coût, réfrigérateur."""
    r = 5.2
    c.setFont(F["sans"], 7.4)
    c.setFillColor(BRUN_60)
    dessiner_horloge(c, x + r, y + r * 0.5, r, BRUN_60)
    txt = f'{recette["temps_prep"]} min de préparation'
    c.drawString(x + 2 * r + 4, y, txt)
    x = x + 2 * r + 8 + largeur(txt, F["sans"], 7.4)
    dessiner_casserole(c, x + r, y + r * 0.35, r, BRUN_60)
    txt = f'{recette["temps_cuisson"]} min de cuisson'
    c.drawString(x + 2 * r + 4, y, txt)
    x = x + 2 * r + 8 + largeur(txt, F["sans"], 7.4)
    dessiner_francs(c, x + r * 0.5, y + r * 0.45, r, recette["cout"], BRUN_60)
    couts = {1: "très bon marché", 2: "bon marché", 3: "coût moyen"}
    txt = couts.get(recette["cout"], "")
    c.drawString(x + r * 3.2, y, txt)
    x = x + r * 3.2 + 8 + largeur(txt, F["sans"], 7.4)
    if recette.get("sans_frigo"):
        dessiner_frigo_barre(c, x + r, y + r * 0.45, r * 0.85, BRUN_60)
        c.drawString(x + 2 * r + 3, y, "se passe de réfrigérateur")
    return y


# ------------------------------------------------------------------ page de gauche
def page_gauche(c, rec, res, numero):
    W, H = PAGE
    fond_page(c)
    couleur = COULEURS_SECTION.get(rec["categorie"], ROUGE_BRIQUE)
    y = bandeau(c, couleur, 11 * mm, texte=LABELS_SECTION.get(rec["categorie"], rec["categorie"]),
                num=rec["num"])
    x = MARGE_EXT
    w = W - MARGE_EXT - MARGE_INT

    # --- nom du plat
    y -= 10 * mm
    nom = rec["nom"]
    taille_titre = 20 if len(nom) > 46 else (22 if len(nom) > 34 else 24)
    for ligne in couper(nom, F["sans_bd"], taille_titre, w):
        c.setFont(F["sans_bd"], taille_titre)
        c.setFillColor(BRUN)
        c.drawString(x, y, ligne)
        y -= taille_titre * 1.12
    y -= 1.2 * mm
    for ligne in couper(rec["nom_local"], F["sans_it"], 8.8, w):
        c.setFont(F["sans_it"], 8.8)
        c.setFillColor(couleur)
        c.drawString(x, y, ligne)
        y -= 10.6
    y -= 2.5 * mm

    # --- zone + icônes
    c.setFont(F["sans_bd"], 7.2)
    c.setFillColor(BRUN_60)
    c.drawString(x, y, "ZONE")
    dx = x + largeur("ZONE", F["sans_bd"], 7.2) + 6
    c.setFont(F["sans"], 7.2)
    c.setFillColor(BRUN)
    c.drawString(dx, y, rec["zone"][:70])
    y -= 5.4 * mm
    pictos_ligne(c, x, y, rec)
    y -= 5.5 * mm

    # --- phrase-choc
    ph = rec["phrase"]
    taille_ph = 11.8 if len(ph) < 92 else 10.6
    lignes = couper(ph, F["serif_bd"], taille_ph, w - 12)
    c.setStrokeColor(couleur)
    c.setLineWidth(2.4)
    c.line(x + 1, y + taille_ph * 0.72, x + 1, y - (len(lignes) - 1) * taille_ph * 1.24 - 2)
    c.setFont(F["serif_bd"], taille_ph)
    c.setFillColor(BRUN)
    for l in lignes:
        c.drawString(x + 8, y, l)
        y -= taille_ph * 1.24
    y -= 4 * mm

    # --- assiette + présentation + conseils, répartis dans l'espace disponible
    grp, portion = assiette.groupes(rec, res)
    bol = rec["categorie"] in ("petits_dejeuners", "boissons", "sauces") or rec.get("alternatives")
    rayon = 24 * mm
    cx = x + w / 2
    h_enc = 14 * mm
    bloc_y = MARGE_BAS          # aligné sur le bas de la zone C de la page de droite
    haut_bloc = bloc_y + h_enc
    pres = rec["presentation"]
    conseils = rec.get("conseils") or []
    adapt = rec.get("adaptations") or []
    n_leg = len([g for g in grp if grp[g] > 0]) if grp else 0

    txt_rep = ""
    pres = rec["presentation"]
    conseils = rec.get("conseils") or []
    adapt = rec.get("adaptations") or []
    prec = rec.get("precautions") or []
    assoc = rec.get("associations") or []
    txt_assoc = ", ".join(assoc[:6]) + "." if assoc else ""
    n_leg = len([g for g in grp if grp[g] > 0]) if grp else 0
    colw2 = (w - 6 * mm) / 2

    # ---- cascade adaptative : on serre progressivement jusqu'à ce que tout tienne
    taille_p, t_cons, t_prec = 9.0, 7.1, 6.8
    rayon, h_enc = 24 * mm, 14 * mm   # h_enc fixe : l'encadré sources se compose en 2 colonnes
    dispo_tot = y - (MARGE_BAS + h_enc) - 15

    def _h_rep():
        return (hauteur_texte(txt_rep, F["sans_it"], 6.6, w, 8.0) + 8) if txt_rep else 0

    def _h_plate():
        return ((2 * rayon + 2) + (23 + 9.5 * n_leg + 3) + _h_rep()) if grp else 4 * mm

    def _h_bloc(tc):
        # +3,1 respiration entre puces ; +0,64*inter : convention de fin de paragraphe
        kc = 3.1 + tc * 1.30 * 0.64
        hc = (13 + sum(hauteur_texte(it, F["serif"], tc, colw2 - 7, tc * 1.30) + kc
                       for it in conseils)) if conseils else 0
        ha = (13 + sum(hauteur_texte(it, F["serif"], tc, colw2 - 7, tc * 1.30) + kc
                       for it in adapt)) if adapt else 0
        return max(hc, ha)

    def _h_prec(tp):
        return 0

    def _h_assoc():
        return (20 + hauteur_texte(txt_assoc, F["sans"], 7.0, w, 9.0)) if assoc else 0

    def _extra():
        h_pres = hauteur_texte(pres, F["serif"], taille_p, w, taille_p * 1.34) \
            + taille_p * 1.34 * 0.22
        return (dispo_tot - (_h_plate() + 7 + h_pres + 8 + _h_bloc(t_cons) + 8
                             + _h_prec(t_prec) + 8 + _h_assoc()))

    for _ in range(40):
        e = _extra()
        if e >= 0:
            break
        if taille_p > 7.0:
            taille_p -= 0.2
        elif t_cons > 6.2:
            t_cons -= 0.2
        elif rayon > 20 * mm:
            rayon -= 1 * mm
        elif t_prec > 6.3:
            t_prec -= 0.2
        else:
            break
    extra = max(0.0, _extra())
    h_pres = hauteur_texte(pres, F["serif"], taille_p, w, taille_p * 1.34)
    h_bloc2 = _h_bloc(t_cons)
    h_prec = _h_prec(t_prec)
    h_assoc = _h_assoc()
    haut_bloc = MARGE_BAS + h_enc
    g1 = min(extra * 0.42, 40)
    g2 = min(extra - g1, 24)

    y -= g1
    photo = photo_recette(rec)
    if photo:
        # Même emprise verticale que l'ancienne figure : aucun texte sacrifié.
        hp = _h_plate()
        pw = w * 0.64
        ph = hp - 15
        c.drawImage(str(photo), x, y - ph, width=pw, height=ph,
                    preserveAspectRatio=True, anchor='c', mask='auto')
        c.setFont(F["sans_it"], 6.2)
        c.setFillColor(BRUN_60)
        c.drawString(x, y - ph - 9, CREDIT)
        if grp:
            rr = min(rayon, 17 * mm)
            cc = x + w * 0.825
            assiette.dessiner_assiette(c, cc, y - rr - 3, rr, grp,
                titre=f"Portion de {portion:.0f} g", bol=bol)
        y -= hp
    elif grp:
        cy = y - rayon - 2          # le cercle commence sous la ligne de base courante
        assiette.dessiner_assiette(c, cx, cy, rayon, grp,
                                   titre=f"Assiette de {portion:.0f} g" if not rec.get("alternatives")
                                   else "Une portion au choix",
                                   bol=bol)
        y = cy - rayon - 23 - 9.5 * n_leg - 3   # sous le titre + la légende réellement dessinés
        if txt_rep:
            y -= 5
            y = paragraphe(c, txt_rep, x, y, w, fonte=F["sans_it"], taille=6.6,
                           inter=8.0, couleur=BRUN_60, align="left")
    else:
        y -= 4 * mm
    y -= 7 + g2
    y = paragraphe(c, pres, x, y, w, fonte=F["serif"], taille=taille_p,
                   inter=taille_p * 1.34, couleur=BRUN)
    if conseils or adapt:
        y -= 8
        ya = y
        y1 = y2 = ya
        if conseils:
            c.setFont(F["sans_bd"], 8.4)
            c.setFillColor(couleur)
            c.drawString(x, ya, "CONSEILS")
            y1 = liste_puces(c, conseils, x, ya - 10.5, colw2, taille=t_cons, retrait_puce=7,
                             y_min=haut_bloc + h_assoc + 12,
                             pied="+ {n} conseil(s) dans la version numérique du guide.",
                             tag=f'fiche {rec["num"]:02d} · conseils')
        if adapt:
            c.setFont(F["sans_bd"], 8.4)
            c.setFillColor(VERT_OLIVE)
            c.drawString(x + colw2 + 6 * mm, ya, "VERSION ADAPTÉE AU DIABÈTE")
            y2 = liste_puces(c, adapt, x + colw2 + 6 * mm, ya - 10.5, colw2, taille=t_cons,
                             retrait_puce=7, y_min=haut_bloc + h_assoc + 12,
                             couleur_puce=VERT_OLIVE,
                             pied="+ {n} adaptation(s) dans la version numérique du guide.",
                             tag=f'fiche {rec["num"]:02d} · adaptations')
        y = min(y1, y2)
    if assoc:
        y -= 9
        c.setFont(F["sans_bd"], 8.4)
        c.setFillColor(INDIGO)
        c.drawString(x, y, "À SERVIR AVEC")
        y -= 10
        y = paragraphe(c, txt_assoc, x, y, w, fonte=F["sans"], taille=7.0, inter=9.0,
                       couleur=BRUN_60, align="left")

    # --- encadré sources (niveau B), ancré en bas
    c.setFillColor(IVOIRE_FONCE)
    c.setStrokeColor(SABLE_FONCE)
    c.setLineWidth(0.6)
    c.roundRect(x, bloc_y, w, h_enc, 2.5, stroke=1, fill=1)
    c.setFont(F["sans_bd"], 6.6)
    c.setFillColor(couleur)
    c.drawString(x + 5, bloc_y + h_enc - 8, "CE QUE DISENT LES SOURCES  ·  NIVEAU B")
    txt = rec["origine"]
    cw = (w - 16) / 2
    lignes = couper(txt, F["sans"], 6.2, cw)
    n_max = 3
    if len(lignes) > 2 * n_max:
        lignes = lignes[:2 * n_max]
        lignes[-1] = lignes[-1][:max(0, len(lignes[-1]) - 2)] + "…"
    yy = bloc_y + h_enc - 14.5
    c.setFont(F["sans"], 6.2)
    c.setFillColor(BRUN_60)
    for k, l in enumerate(lignes):
        col, rang = divmod(k, n_max)
        c.drawString(x + 5 + col * (cw + 6), yy - rang * 7.7, l)
    pied_page(c, True, numero)


# ------------------------------------------------------------------ page de droite
def tableau_ingredients(c, rec, x, y, w):
    """Liste des ingrédients en 2 colonnes : nom + mesure ménagère + grammes."""
    couleur = COULEURS_SECTION.get(rec["categorie"], ROUGE_BRIQUE)
    y = titre(c, "Ingrédients", x, y, w, fonte=F["sans_bd"], taille=11.5, couleur=couleur,
              filet=couleur)
    c.setFont(F["sans"], 7.0)
    c.setFillColor(BRUN_60)
    c.drawString(x, y - 2, f'Pour {rec["portions"]} personnes · poids de la partie comestible crue')
    y -= 13
    items = []
    for ing in rec["ingredients"]:
        nom = ing["nom"].split(" (")[0]
        if float(ing["g"]) == 0 and "facultatif" in ing["nom"].lower():
            items.append((nom, ing["mesure"], "fac.", True))
        else:
            items.append((nom, ing["mesure"], f'{ing["g"]:.0f} g', False))
    col_w = (w - 8) / 2
    par_col = math.ceil(len(items) / 2)
    taille_nom, taille_mes = 7.4, 6.6
    for k, (nom, mesure, g, opt) in enumerate(items):
        col = 0 if k < par_col else 1
        rang = k if k < par_col else k - par_col
        xx = x + col * (col_w + 8)
        yy = y - rang * 19
        # nom sur une seule ligne, tronqué si besoin
        n = nom
        while largeur(n, F["sans_bd"], taille_nom) > col_w - 32 and len(n) > 6:
            n = n[:-2]
        if n != nom:
            n = n.rsplit(" ", 1)[0] + "…"
        c.setFont(F["sans_it"] if opt else F["sans_bd"], taille_nom)
        c.setFillColor(BRUN_60 if opt else BRUN)
        c.drawString(xx, yy, n)
        c.setFont(F["mono"], 6.7)
        c.setFillColor(couleur if not opt else BRUN_35)
        c.drawRightString(xx + col_w, yy, g)
        m = mesure
        if largeur(m, F["sans_it"], taille_mes) > col_w:
            m = m[:int(len(m) * col_w / largeur(m, F["sans_it"], taille_mes))]
            m = m.rsplit(" ", 1)[0] + "…"
        c.setFont(F["sans_it"], taille_mes)
        c.setFillColor(BRUN_60)
        c.drawString(xx, yy - 8.0, m)
    return y - par_col * 19 - 2


def zone_c(c, rec, res, x, y, w, h):
    """ZONE C obligatoire : valeurs calculées, « Mon assiette », précautions.

    y = ligne du HAUT de la boîte ; la boîte descend jusqu'à y - h.
    """
    couleur = COULEURS_SECTION.get(rec["categorie"], ROUGE_BRIQUE)
    c.setFillColor(HexColor("#FFFFFF"))
    c.setStrokeColor(couleur)
    c.setLineWidth(1.1)
    c.roundRect(x, y - h, w, h, 3, stroke=1, fill=1)
    band = 6.2 * mm
    c.setFillColor(couleur)
    c.rect(x + 0.5, y - band, w - 1, band - 0.5, stroke=0, fill=1)
    c.setFont(F["sans_bd"], 8.0)
    c.setFillColor(BLANC)
    c.drawString(x + 6, y - band + 5.4, "CE QUE M'APPORTE MA PORTION  ·  VALEURS CALCULÉES")
    c.setFont(F["sans"], 6.3)
    c.drawRightString(x + w - 6, y - band + 5.4, "estimation")
    top = y - band - 7
    interieur = w - 12
    col1 = x + 6
    c2 = x + 6 + interieur * 0.295
    c3 = x + 6 + interieur * 0.635
    w1, w2, w3 = interieur * 0.280, interieur * 0.325, interieur * 0.345
    fond_col = y - h + 7                  # ligne la plus basse utilisable dans la boîte

    if res.get("mode") == "alternatives":
        yy = top - 4
        c.setFont(F["sans_bd"], 7.0)
        c.setFillColor(BRUN)
        c.drawString(col1, yy, "Une portion au choix (critère du Guide alimentaire du Bénin : "
                               "15 g de glucides) :")
        yy -= 10.5
        for ln in res["lignes"]:
            c.setFont(F["sans"], 6.9)
            c.setFillColor(BRUN)
            c.drawString(col1, yy, ln["nom"])
            c.setFont(F["mono"], 6.9)
            c.setFillColor(INDIGO)
            c.drawRightString(col1 + w1 * 1.62, yy,
                              f'{ln["portion_g"]:.0f} g · {ln["energie_kcal"]} kcal · '
                              f'{ln["glucides_g"]} g de glucides · {ln["fibres_g"]} g de fibres')
            yy -= 9.4
        c.setFont(F["sans_it"], 6.6)
        c.setFillColor(BRUN_60)
        for l in couper("Le fruit entier remplace le jus : ses fibres ralentissent l'absorption des "
                        "sucres. Le Guide alimentaire du Bénin recommande 2 à 3 portions de fruits par jour.",
                        F["sans_it"], 6.6, w - 12):
            c.drawString(col1, yy, l)
            yy -= 8.2
        return

    p = res["par_portion"]
    a = rec.get("assiette") or {}
    # ---- colonne 1 : six chiffres
    chiffres = [
        ("Énergie", f'{p["energie_kcal"]}', "kcal", OCRE),
        ("Glucides", f'{p["glucides_g"]:.1f}', "g", ROUGE_BRIQUE),
        ("Protéines", f'{p["proteines_g"]:.1f}', "g", INDIGO),
        ("Lipides", f'{p["lipides_g"]:.1f}', "g", VERT_OLIVE),
        ("Fibres", f'{p["fibres_g"]:.1f}', "g", VERT_OLIVE),
        ("Sodium", f'{p["sodium_mg"]:.0f}', "mg", ALERTE),
    ]
    yy = top - 2
    for i, (lib, val, unite, col) in enumerate(chiffres):
        rang, colonne = i // 2, i % 2
        xx = col1 + colonne * (w1 * 0.66)
        yv = yy - rang * 18.5
        c.setFont(F["sans"], 6.3)
        c.setFillColor(BRUN_60)
        c.drawString(xx, yv, lib.upper())
        c.setFont(F["mono_bd"], 11.6)
        c.setFillColor(col)
        c.drawString(xx, yv - 10.8, val)
        c.setFont(F["sans"], 6.3)
        c.setFillColor(BRUN_60)
        c.drawString(xx + largeur(val, F["mono_bd"], 11.6) + 2.5, yv - 10.8, unite)
    yy2 = yy - 3 * 18.5 - 1
    c.setFont(F["sans"], 6.2)
    c.setFillColor(BRUN_60)
    for l in couper(f'dont glucides disponibles : {p["glucides_disponibles_g"]:.1f} g · '
                    f'équivalent sel : {str(p["equivalent_sel_g"]).replace(".", ",")} g '
                    f'({p["sel_pct_repere_oms"]} % du repère OMS de 5 g par jour)',
                    F["sans"], 6.2, w1 * 1.06):
        c.drawString(col1, yy2, l)
        yy2 -= 7.4
    yy1 = yy2

    # ---- colonne 2 : mon assiette (phrases complètes uniquement)
    yy = top - 2
    c.setFont(F["sans_bd"], 7.3)
    c.setFillColor(couleur)
    c.drawString(c2, yy, "MON ASSIETTE")
    yy -= 9.5
    t2 = 6.6
    i2 = t2 * 1.18
    intro = a.get("intro") or ""
    if intro:
        txt = tronquer_phrases(intro, F["sans_it"], t2, w2, i2, yy - fond_col)
        if txt:
            yy = paragraphe(c, txt, c2, yy, w2, fonte=F["sans_it"], taille=t2, inter=i2,
                            couleur=BRUN_60, align="left") - 1.5
    for cle, lib, gk in (("feculent", "Féculent", "feculent"), ("legumes", "Légumes", "legume"),
                         ("proteine", "Protéine", "proteine"), ("mg", "Matière grasse",
                                                                 "matiere_grasse")):
        t = a.get(cle)
        if not t or yy - fond_col < 16:
            continue
        txt = tronquer_phrases(t, F["sans"], t2, w2, i2, yy - fond_col - 7.6)
        if not txt:
            continue          # jamais de titre orphelin
        c.setFont(F["sans_bd"], 6.4)
        c.setFillColor(GROUPE_COULEUR[gk])
        c.drawString(c2, yy, lib.upper())
        yy -= 7.6
        yy = paragraphe(c, txt, c2, yy, w2, fonte=F["sans"], taille=t2, inter=i2,
                        couleur=BRUN, align="left") - 1.5

    # ---- bas de colonne 1 : mise en garde « mon assiette »
    if a.get("precautions"):
        dispo = yy1 - fond_col
        if dispo > 16:
            txt = tronquer_phrases(a["precautions"], F["sans_it"], 6.2, w1, 7.6, dispo)
            if txt:
                paragraphe(c, txt, col1, yy1 - 4, w1, fonte=F["sans_it"], taille=6.2,
                           inter=7.6, couleur=BRUN_60, align="left")

    # ---- colonne 3 : À SAVOIR — précautions de la fiche (point 18) + façons de le manger
    yy = top - 2
    c.setFont(F["sans_bd"], 7.3)
    c.setFillColor(ALERTE)
    c.drawString(c3, yy, "À SAVOIR")
    yy -= 9.5
    prec = rec.get("precautions") or []
    t_prec = 6.3
    while t_prec > 6.0 and yy - sum(
            hauteur_texte(e, F["sans"], t_prec, w3 - 6, t_prec * 1.26) + t_prec * 1.26 * 0.64
            for e in prec) - 4 < fond_col:
        t_prec -= 0.1
    yy = liste_puces(c, prec, c3, yy, w3, taille=t_prec, interligne=t_prec * 1.26,
                     retrait_puce=6, y_min=fond_col + 2, couleur=BRUN, couleur_puce=ALERTE,
                     pied="+ {n} précaution(s) dans la version numérique du guide.",
                     tag=f'fiche {rec["num"]:02d} · précautions')
    opts = a.get("options") or []
    if opts and (yy - 8) > fond_col + 18:
        c.setFont(F["sans_bd"], 6.4)
        c.setFillColor(VERT_OLIVE)
        c.drawString(c3, yy, "TROIS FAÇONS DE LE MANGER")
        yy -= 8
        yy = liste_puces(c, opts, c3, yy, w3, taille=6.1, interligne=7.3, retrait_puce=6,
                         y_min=fond_col + 2, couleur_puce=VERT_OLIVE)


def page_droite(c, rec, res, numero):
    W, H = PAGE
    fond_page(c)
    couleur = COULEURS_SECTION.get(rec["categorie"], ROUGE_BRIQUE)
    x = MARGE_INT
    w = W - MARGE_INT - MARGE_EXT
    y = H - MARGE_HAUT

    c.setFont(F["sans"], 7.0)
    c.setFillColor(BRUN_35)
    c.drawString(x, y - 3, f'FICHE {rec["num"]:02d}  ·  '
                           f'{LABELS_SECTION.get(rec["categorie"], "")}'.upper())
    c.setFont(F["sans_bd"], 7.0)
    c.setFillColor(couleur)
    c.drawRightString(x + w, y - 3, rec["nom"][:44].upper())
    y -= 8 * mm

    y = tableau_ingredients(c, rec, x, y, w)
    y -= 5 * mm

    h_c = 54 * mm
    y_fin = MARGE_BAS + h_c + 6 * mm

    # ---- COMMENT FAIRE, pleine largeur : les étapes ne sont jamais tronquées
    tech = rec["technique_cuisson"]
    h_tech = hauteur_texte(tech, F["sans"], 7.2, w - 10, 8.2) + 10
    reserve = h_tech + 16
    c.setFont(F["sans_bd"], 11.0)
    c.setFillColor(couleur)
    c.drawString(x, y, "COMMENT FAIRE")
    c.setStrokeColor(couleur)
    c.setLineWidth(0.9)
    c.line(x, y - 4, x + w, y - 4)
    yy = y - 15
    etapes = rec["etapes"]
    n_et = len(etapes)
    taille_max = 9.2
    air_mid = 0.0
    if n_et >= 8:
        # deux colonnes à numérotation continue : le fil de la recette reste lisible
        colw3 = (w - 6 * mm) / 2
        taille_et = 8.4
        half = n_et // 2
        while True:
            inter_t = taille_et * 1.34
            lign = [max(1, round(hauteur_texte(e, F["serif"], taille_et, colw3 - 17,
                                               inter_t) / inter_t)) for e in etapes]
            tot_l, acc, half = sum(lign), 0, 1
            for k, nl in enumerate(lign):
                acc += nl
                if acc >= tot_l / 2:
                    half = k + 1
                    break
            half = min(max(half, 1), n_et - 1)
            h1 = sum(hauteur_texte(e, F["serif"], taille_et, colw3 - 17, inter_t)
                     for e in etapes[:half]) + half * taille_et * 0.50
            h2 = sum(hauteur_texte(e, F["serif"], taille_et, colw3 - 17, inter_t)
                     for e in etapes[half:]) + (n_et - half) * taille_et * 0.50
            if (yy - max(h1, h2) - reserve - 2) >= y_fin or taille_et <= 6.5:
                break
            taille_et -= 0.2
        ym = y_fin + reserve
        liste_numeros(c, etapes[:half], x, yy, colw3, taille=taille_et, y_min=ym,
                      pied="+ {n} étape(s) détaillée(s) dans la version numérique du guide.",
                      tag=f'fiche {rec["num"]:02d}')
        c.setFont(F["sans_it"], 6.4)
        c.setFillColor(BRUN_35)
        c.drawString(x + colw3 + 6 * mm, yy, "suite")
        liste_numeros(c, etapes[half:], x + colw3 + 6 * mm, yy, colw3, taille=taille_et,
                      y_min=ym, debut=half + 1,
                      pied="+ {n} étape(s) détaillée(s) dans la version numérique du guide.",
                      tag=f'fiche {rec["num"]:02d}')
        yy = ym
    else:
        taille_et = taille_max
        while taille_et > 6.7 and (yy - sum(
                hauteur_texte(e, F["serif"], taille_et, w - 17, taille_et * 1.34)
                for e in etapes) - n_et * taille_et * 0.50 - reserve - 2) < y_fin:
            taille_et -= 0.2
        h_et = sum(hauteur_texte(e, F["serif"], taille_et, w - 17, taille_et * 1.34)
                   for e in etapes) + n_et * taille_et * 0.50
        air = max(0.0, (yy - h_et - reserve - 2) - y_fin)
        yy -= min(air * 0.40, 44)          # le vide restant se répartit, la grille respire
        air = max(0.0, air - min(air * 0.40, 44))
        air_mid = min(air * 0.5, 26)
        yy = liste_numeros(c, etapes, x, yy, w, taille=taille_et, y_min=y_fin + reserve,
                           pied="+ {n} étape(s) détaillée(s) dans la version numérique du guide.",
                           tag=f'fiche {rec["num"]:02d}')
    yy -= 7 + air_mid

    # ---- encadré technique pleine largeur
    c.setFont(F["sans_bd"], 9.2)
    c.setFillColor(BRUN)
    c.drawString(x, yy, "LA TECHNIQUE QUI COMPTE")
    yy -= 11
    c.setFillColor(IVOIRE_FONCE)
    c.setStrokeColor(SABLE_FONCE)
    c.setLineWidth(0.6)
    c.roundRect(x, yy - h_tech, w, h_tech, 2.5, stroke=1, fill=1)
    paragraphe(c, tech, x + 5, yy - 9, w - 10, fonte=F["sans"], taille=7.2,
               inter=8.2, couleur=BRUN, align="left")

    zone_c(c, rec, res, x, MARGE_BAS + h_c, w, h_c)
    pied_page(c, False, numero)


# ------------------------------------------------------------------ petites fiches
def petite_fiche(c, rec, res, numero):
    """Une fiche sur une page simple (format compact)."""
    W, H = PAGE
    fond_page(c)
    couleur = COULEURS_SECTION.get(rec["categorie"], ROUGE_BRIQUE)
    x = MARGE_EXT
    w = W - 2 * MARGE_EXT
    bandeau(c, couleur, 9 * mm, y=H - 9 * mm, texte="Petite fiche  ·  " +
            LABELS_SECTION.get(rec["categorie"], ""), num=rec["num"])
    y = H - 9 * mm - 10 * mm
    for ligne in couper(rec["nom"], F["sans_bd"], 15, w):
        c.setFont(F["sans_bd"], 15)
        c.setFillColor(BRUN)
        c.drawString(x, y, ligne)
        y -= 16.5
    y -= 1
    for ligne in couper(rec["phrase"], F["sans_it"], 9.4, w):
        c.setFont(F["sans_it"], 9.4)
        c.setFillColor(couleur)
        c.drawString(x, y, ligne)
        y -= 12
    y -= 3 * mm
    pictos_ligne(c, x, y, rec)
    y -= 7 * mm

    colw = (w - 7 * mm) / 2
    yy = y
    c.setFont(F["sans_bd"], 9.4)
    c.setFillColor(couleur)
    c.drawString(x, yy, "INGRÉDIENTS")
    yy -= 11
    h_c = 48 * mm
    y_fin = MARGE_BAS + h_c + 5 * mm
    for ing in rec["ingredients"]:
        if ing["ref"] == "EAU" or float(ing["g"]) == 0:
            continue
        if yy < y_fin:
            c.setFont(F["sans_it"], 6.6)
            c.setFillColor(BRUN_35)
            c.drawString(x, yy, "…")
            break
        nom = ing["nom"].split(" (")[0]
        while largeur(nom, F["sans_bd"], 7.1) > colw - 30 and len(nom) > 6:
            nom = nom[:-2]
        if nom != ing["nom"].split(" (")[0]:
            nom = nom.rsplit(" ", 1)[0] + "…"
        c.setFont(F["sans_bd"], 7.1)
        c.setFillColor(BRUN)
        c.drawString(x, yy, nom)
        c.setFont(F["mono"], 6.7)
        c.setFillColor(couleur)
        c.drawRightString(x + colw, yy, f'{ing["g"]:.0f} g')
        yy -= 8.2
        c.setFont(F["sans_it"], 6.5)
        c.setFillColor(BRUN_60)
        m = ing["mesure"]
        if largeur(m, F["sans_it"], 6.5) > colw:
            m = m[:int(len(m) * colw / largeur(m, F["sans_it"], 6.5))].rsplit(" ", 1)[0] + "…"
        c.drawString(x, yy, m)
        yy -= 9.6

    xd = x + colw + 7 * mm
    yd = y
    c.setFont(F["sans_bd"], 9.4)
    c.setFillColor(couleur)
    c.drawString(xd, yd, "COMMENT FAIRE")
    yd -= 11
    etapes = rec["etapes"]
    taille = 7.5
    if yd - sum(hauteur_texte(e, F["serif"], taille, colw - 17, taille * 1.34)
                for e in etapes) < y_fin + 40:
        etapes = etapes[:8]
    yd = liste_numeros(c, etapes, xd, yd, colw, taille=taille, y_min=y_fin + 40)
    yd -= 4
    if yd > y_fin + 30:
        c.setFont(F["sans_bd"], 8.2)
        c.setFillColor(VERT_OLIVE)
        c.drawString(xd, yd, "EN PRATIQUE")
        yd -= 10
        liste_puces(c, rec["adaptations"][:3], xd, yd, colw, taille=7.0, retrait_puce=7,
                    y_min=y_fin + 4, couleur_puce=VERT_OLIVE)

    zone_c(c, rec, res, x, MARGE_BAS + h_c, w, h_c)
    pied_page(c, False, numero)


# ------------------------------------------------------------------ pages génériques
def page_section(c, numero, partie, titre_partie, sous_titre, couleur, texte):
    W, H = PAGE
    fond_page(c, couleur)
    c.setFillColor(BLANC)
    c.setFont(F["sans"], 10)
    c.drawString(MARGE_EXT, H - 32 * mm, partie.upper())
    lignes_t = couper(titre_partie, F["sans_bd"], 34, W - MARGE_EXT - MARGE_INT)
    c.setFont(F["sans_bd"], 34)
    for i, l in enumerate(lignes_t):
        c.drawString(MARGE_EXT, H - 52 * mm - i * 36, l)
    y = H - 52 * mm - 36 * len(lignes_t) - 6
    c.setFont(F["sans_it"], 11)
    c.setFillColor(HexColor("#F2E7DA"))
    for l in couper(sous_titre, F["sans_it"], 11, W - MARGE_EXT - MARGE_INT - 20 * mm):
        c.drawString(MARGE_EXT, y, l)
        y -= 14
    y -= 8
    for l in couper(texte, F["serif"], 9.6, W - MARGE_EXT - MARGE_INT - 30 * mm):
        c.setFillColor(HexColor("#FFFFFF"))
        c.drawString(MARGE_EXT, y, l)
        y -= 13.2
    c.setFont(F["sans_bd"], 60)
    c.setFillColor(Color(1, 1, 1, alpha=0.16))
    c.drawRightString(W - MARGE_EXT, MARGE_BAS + 6 * mm, f"{numero:02d}")


def double_page_method(c, numero, blocs):
    """Page « Comment nous avons calculé ces valeurs » (Partie V)."""
    W, H = PAGE
    fond_page(c)
    bandeau(c, INDIGO, 11 * mm, texte="Boîte à outils  ·  Transparence")
    x = MARGE_EXT
    w = W - MARGE_EXT - MARGE_INT
    y = H - 11 * mm - 13 * mm
    for l in couper("Comment nous avons calculé ces valeurs", F["sans_bd"], 21, w):
        c.setFont(F["sans_bd"], 21)
        c.setFillColor(BRUN)
        c.drawString(x, y, l)
        y -= 23
    y -= 3 * mm

    # pagination équilibrée : on coupe la liste de blocs en deux moitiés de hauteur proche
    hauteurs = [12 + hauteur_texte(corps, F["serif"], 8.6, w, 11.6) + 6 for _, corps in blocs]
    total = sum(hauteurs)
    acc, coupe, meilleur = 0, 1, None
    for k, h in enumerate(hauteurs[:-1], 1):
        acc += h
        ecart = abs(acc - total / 2)
        if meilleur is None or ecart < meilleur:
            meilleur, coupe = ecart, k

    for page, groupe in enumerate((blocs[:coupe], blocs[coupe:])):
        if page:
            c.showPage()
            fond_page(c)
            y = H - MARGE_HAUT - 4 * mm
        for titre_bloc, corps in groupe:
            c.setFont(F["sans_bd"], 9.4)
            c.setFillColor(ROUGE_BRIQUE)
            c.drawString(x, y, titre_bloc.upper())
            y -= 12
            y = paragraphe(c, corps, x, y, w, fonte=F["serif"], taille=8.6, inter=11.6) - 6
        pied_page(c, True, numero + page)


# ------------------------------------------------------------------ pages de texte flux
def _mesure_bloc(c, b, w):
    """Hauteur d'un bloc de texte, pour la pagination (aucun dessin)."""
    k = b[0]
    if k in ("image", "schema"):
        return w * b[2] + 10
    if k == "p":
        return hauteur_texte(b[1], F["serif"], CORPS, w, INTERLIGNE) + 4
    if k == "p_it":
        return hauteur_texte(b[1], F["sans_it"], CORPS, w, INTERLIGNE) + 4
    if k == "h2":
        return 26
    if k == "h3":
        return 18
    if k in ("ul", "ol"):
        return sum(hauteur_texte(it, F["serif"], CORPS_PETIT, w - 14, CORPS_PETIT * 1.32)
                   + 3 for it in b[1]) + 6
    if k == "encadre":
        tx = b[2]
        h = 16
        h += sum(hauteur_texte(t, F["serif"], 8.6, w - 14, 11.4) + 2
                 for t in (tx if isinstance(tx, list) else [tx]))
        return h + 8
    if k == "tableau":
        lignes, rel = b[2], b[3]
        cols = [w * r for r in rel]
        h = 16
        for lig in lignes:
            nl = max(len(couper(str(cell), F["sans"], 7.4, cols[j] - 4))
                     for j, cell in enumerate(lig))
            h += nl * 9.6 + 4
        return h + 6
    if k == "reteniens":
        return 24 + sum(hauteur_texte(it, F["serif"], 8.8, w - 26, 11.8) + 3
                        for it in b[1]) + 8
    if k == "demain":
        return 24 + hauteur_texte(b[1], F["serif"], 8.8, w - 12, 11.8) + 8
    if k == "citation":
        return hauteur_texte(b[1], F["serif_bd"], 12, w - 16, 15) + 12
    if k == "chiffres":
        return 42
    if k == "espace":
        return b[1]
    if k == "assiette":
        rayon = b[4] if len(b) > 4 else 26 * mm
        n_leg = len([g for g in b[1] if b[1][g] > 0])
        return 2 * rayon + 2 + 23 + 9.5 * n_leg + 6
    return 0


def _dessine_bloc(c, b, x, y, w, couleur):
    """Dessine un bloc dont le haut est à la ligne y ; renvoie la nouvelle ligne."""
    k = b[0]
    if k == "schema":
        from pedagogie import dessiner_bloc
        dessiner_bloc(c,b[1],x,y,w)
        return y-w*b[2]-10
    if k == "image":
        h = w * b[2]
        c.drawImage(b[1], x, y - h, width=w, height=h, mask='auto')
        return y - h - 10
    if k == "p":
        return paragraphe(c, b[1], x, y, w, fonte=F["serif"], taille=CORPS,
                          inter=INTERLIGNE, couleur=BRUN) - 4
    if k == "p_it":
        return paragraphe(c, b[1], x, y, w, fonte=F["sans_it"], taille=CORPS,
                          inter=INTERLIGNE, couleur=BRUN_60) - 4
    if k == "h2":
        y -= 6
        c.setFont(F["sans_bd"], 13.0)
        c.setFillColor(couleur)
        c.drawString(x, y, b[1])
        return y - 16
    if k == "h3":
        c.setFont(F["sans_bd"], 9.6)
        c.setFillColor(BRUN)
        c.drawString(x, y, b[1].upper())
        return y - 12.5
    if k == "ul":
        y = liste_puces(c, b[1], x, y, w, taille=CORPS_PETIT, retrait_puce=12,
                        couleur=BRUN, couleur_puce=couleur)
        return y - 6
    if k == "ol":
        y = liste_numeros(c, b[1], x, y, w, taille=CORPS_PETIT)
        return y - 6
    if k == "encadre":
        ti, tx = b[1], b[2]
        col = b[3] if len(b) > 3 else couleur
        h = _mesure_bloc(c, b, w)
        c.setFillColor(IVOIRE_FONCE)
        c.setStrokeColor(col)
        c.setLineWidth(0.8)
        c.roundRect(x, y - h, w, h, 2.5, stroke=1, fill=1)
        c.setFillColor(col)
        c.rect(x + 0.4, y - 12.5, w - 0.8, 12.1, stroke=0, fill=1)
        c.setFont(F["sans_bd"], 7.6)
        c.setFillColor(BLANC)
        c.drawString(x + 5, y - 9, ti.upper())
        yy = y - 20
        for t in (tx if isinstance(tx, list) else [tx]):
            yy = paragraphe(c, t, x + 7, yy, w - 14, fonte=F["serif"], taille=8.6,
                            inter=11.4, couleur=BRUN, align="left") - 2
        return y - h - 8
    if k == "tableau":
        entetes, lignes, rel = b[1], b[2], b[3]
        cols = [w * r for r in rel]
        c.setFont(F["sans_bd"], 7.4)
        c.setFillColor(BRUN_60)
        xx = x
        for j, htxt in enumerate(entetes):
            c.drawString(xx + 2, y, htxt.upper())
            xx += cols[j]
        c.setStrokeColor(SABLE_FONCE)
        c.setLineWidth(0.6)
        c.line(x, y - 4, x + w, y - 4)
        yy = y - 14
        for lig in lignes:
            nl = max(len(couper(str(cell), F["sans"], 7.4, cols[j] - 4))
                     for j, cell in enumerate(lig))
            xx = x
            for j, cell in enumerate(lig):
                c.setFont(F["sans_bd"] if j == 0 else F["sans"], 7.4)
                c.setFillColor(BRUN if j == 0 else BRUN_60)
                for i, l in enumerate(couper(str(cell), F["sans"], 7.4, cols[j] - 4)):
                    if re.fullmatch(r"[≈<>≤≥ +−0-9.,%/–-]+(?: ?(?:g|mg|kcal|ml|L))?", str(cell)):
                        c.drawRightString(xx+cols[j]-4, yy-i*9.6, l)
                    else:
                        c.drawString(xx+2, yy-i*9.6, l)
                xx += cols[j]
            yy -= nl * 9.6 + 4
        c.line(x, yy + 6, x + w, yy + 6)
        return yy - 8
    if k == "reteniens":
        h = _mesure_bloc(c, b, w)
        c.setFillColor(IVOIRE_FONCE)
        c.setStrokeColor(VERT_OLIVE)
        c.setLineWidth(0.9)
        c.roundRect(x, y - h, w, h, 2.5, stroke=1, fill=1)
        c.setFont(F["sans_bd"], 8.6)
        c.setFillColor(VERT_OLIVE)
        c.drawString(x + 6, y - 10, "À RETENIR")
        liste_puces(c, b[1], x + 6, y - 22, w - 12, taille=8.8, retrait_puce=10,
                    couleur=BRUN, couleur_puce=VERT_OLIVE)
        return y - h - 8
    if k == "demain":
        h = _mesure_bloc(c, b, w)
        c.setFillColor(IVOIRE_FONCE)
        c.setStrokeColor(ROUGE_BRIQUE)
        c.setLineWidth(0.9)
        c.roundRect(x, y - h, w, h, 2.5, stroke=1, fill=1)
        c.setFont(F["sans_bd"], 8.6)
        c.setFillColor(ROUGE_BRIQUE)
        c.drawString(x + 6, y - 10, "CE QUE JE FAIS D\xc8S DEMAIN")
        paragraphe(c, b[1], x + 6, y - 21, w - 12, fonte=F["serif"], taille=8.8,
                   inter=11.8, couleur=BRUN, align="left")
        return y - h - 8
    if k == "citation":
        lignes = couper(b[1], F["serif_bd"], 12, w - 16)
        c.setStrokeColor(couleur)
        c.setLineWidth(2.2)
        c.line(x + 1, y + 3, x + 1, y - (len(lignes) - 1) * 15 - 9)
        c.setFont(F["serif_bd"], 12)
        c.setFillColor(BRUN)
        for l in lignes:
            c.drawString(x + 8, y, l)
            y -= 15
        return y - 8
    if k == "chiffres":
        n = len(b[1])
        cw = w / n
        for i, (val, lab, col) in enumerate(b[1]):
            xx = x + i * cw
            c.setFont(F["mono_bd"], 15)
            c.setFillColor(col)
            c.drawString(xx, y - 8, val)
            for j, l in enumerate(couper(lab, F["sans"], 6.6, cw - 6)):
                c.setFont(F["sans"], 6.6)
                c.setFillColor(BRUN_60)
                c.drawString(xx, y - 17 - j * 7.6, l)
        return y - 42
    if k == "espace":
        return y - b[1]
    if k == "assiette":
        grp, titre, bol = b[1], b[2], b[3]
        rayon = b[4] if len(b) > 4 else 26 * mm
        assiette.dessiner_assiette(c, x + w / 2, y - rayon, rayon, grp, titre=titre,
                                   bol=bol)
        n_leg = len([g for g in grp if grp[g] > 0])
        return y - (2 * rayon + 2 + 23 + 9.5 * n_leg + 6)
    return y


def _entete_flux(c, running, couleur):
    W, H = PAGE
    fond_page(c)
    c.setFont(F["sans"], 6.8)
    c.setFillColor(BRUN_35)
    c.drawString(MARGE_EXT, H - MARGE_HAUT + 4, running.upper())
    c.setStrokeColor(couleur)
    c.setLineWidth(0.7)
    c.line(MARGE_EXT, H - MARGE_HAUT + 1, W - MARGE_INT, H - MARGE_HAUT + 1)
    return H - MARGE_HAUT - 12


def _coupe_tableau(c, b, w, h_dispo):
    """Coupe un tableau en (partie tenant dans h_dispo, reste) ; None si impossible."""
    entetes, lignes, rel = b[1], b[2], b[3]
    k = 0
    while k < len(lignes) and _mesure_bloc(
            c, ("tableau", entetes, lignes[:k + 1], rel), w) <= h_dispo:
        k += 1
    if k == 0 or k == len(lignes):
        return None
    return (("tableau", entetes, lignes[:k], rel),
            ("tableau", entetes, lignes[k:], rel))


def _scinde_blocs(c, blocs, w, h_max):
    
    out = []
    h_cible = h_max * 0.8  # premiers morceaux calables après un chapeau
    for b in blocs:
        if b[0] == "tableau" and _mesure_bloc(c, b, w) > h_max:
            entetes, lignes, rel = b[1], b[2], b[3]
            morceaux, cur = [], []
            for lg in lignes:
                essai = cur + [lg]
                if cur and _mesure_bloc(c, ("tableau", entetes, essai, rel), w) > h_cible:
                    morceaux.append(("tableau", entetes, cur, rel))
                    cur = [lg]
                else:
                    cur = essai
            if cur:
                morceaux.append(("tableau", entetes, cur, rel))
            out.extend(morceaux)
        else:
            out.append(b)
    return out


def _decoupe_flux(c, blocs, w, y0, y_min, y_suite):
    """Découpe les blocs en pages (listes d'indices) sans dessiner.

    Contrôle des veuves : une dernière page presque vide récupère le dernier
    bloc de la page précédente, jusqu'à atteindre un contenu minimal."""
    blocs = list(blocs)  # copie : la découpe ne doit pas modifier la liste source
    hauteurs = [_mesure_bloc(c, b, w) for b in blocs]
    pages, cur, y = [], [], y0
    file = list(range(len(blocs)))
    while file:
        i = file.pop(0)
        b = blocs[i]
        h = hauteurs[i]
        if y - h < y_min:
            if b[0] == "tableau" and (y - y_min) > 70:
                coupe = _coupe_tableau(c, b, w, y - y_min)
                if coupe:
                    part, reste = coupe
                    blocs[i], hauteurs[i] = reste, _mesure_bloc(c, reste, w)
                    blocs.append(part)
                    hauteurs.append(_mesure_bloc(c, part, w))
                    file.insert(0, i)
                    file.insert(0, len(blocs) - 1)
                    continue
            if cur:
                pages.append(cur)
                cur, y = [], y_suite
                file.insert(0, i)
                continue
        cur.append(i)
        y -= h
    pages.append(cur)
    while len(pages) > 1:
        used = sum(hauteurs[i] for i in pages[-1])
        if used >= 170 or len(pages[-2]) < 2:
            break
        pages[-1].insert(0, pages[-2].pop())
    pages = [pg for pg in pages if pg]
    return pages, blocs


def _dessine_pages(c, pages, blocs, running, numero, couleur, y0):
    """Dessine les pages découpées ; renvoie le numéro de page suivant."""
    W, H = PAGE
    w = W - MARGE_EXT - MARGE_INT
    for k, idx in enumerate(pages):
        if k:
            pied_page(c, True, numero)
            c.showPage()
            numero += 1
            y = _entete_flux(c, running, couleur)
        else:
            y = y0
        for i in idx:
            y = _dessine_bloc(c, blocs[i], MARGE_EXT, y, w, couleur)
    pied_page(c, True, numero)
    c.showPage()
    return numero + 1


def flux_texte(c, blocs, running, numero, couleur=ROUGE_BRIQUE):
    """Flux de blocs avec pagination automatique. Renvoie le numéro de page suivant."""
    W, H = PAGE
    w = W - MARGE_EXT - MARGE_INT
    y_min = MARGE_BAS + 8
    y0 = _entete_flux(c, running, couleur)
    y_suite = H - MARGE_HAUT - 12
    pages, blocs = _decoupe_flux(c, blocs, w, y0, y_min, y_suite)
    return _dessine_pages(c, pages, blocs, running, numero, couleur, y0)


def page_chapitre(c, num, titre, chapeau, couleur, running):
    """Ouverture de chapitre ; renvoie la ligne de départ du flux."""
    W, H = PAGE
    y = _entete_flux(c, running, couleur)
    y -= 14
    c.setFont(F["mono_bd"], 46)
    c.setFillColor(couleur)
    c.drawString(MARGE_EXT, y, f"{num:02d}")
    w = W - MARGE_EXT - MARGE_INT
    yy = y - 6
    c.setFont(F["sans_bd"], 21)
    c.setFillColor(BRUN)
    for l in couper(titre, F["sans_bd"], 21, w - 26 * mm):
        c.drawString(MARGE_EXT + 26 * mm, yy, l)
        yy -= 23
    yy -= 4
    c.setFont(F["sans_it"], 10)
    c.setFillColor(BRUN_60)
    for l in couper(chapeau, F["sans_it"], 10, w):
        c.drawString(MARGE_EXT, yy, l)
        yy -= 13.5
    return yy - 10


def flux_apres_chapitre(c, blocs, running, numero, couleur, num_chap, titre, chapeau):
    """Page d'ouverture de chapitre puis flux ; renvoie le numéro de page suivant."""
    W, H = PAGE
    w = W - MARGE_EXT - MARGE_INT
    y0 = page_chapitre(c, num_chap, titre, chapeau, couleur, running)
    y_min = MARGE_BAS + 8
    y_suite = H - MARGE_HAUT - 12
    pages, blocs = _decoupe_flux(c, blocs, w, y0, y_min, y_suite)
    return _dessine_pages(c, pages, blocs, running, numero, couleur, y0)

# Rendu courant des recettes : la version précédente reste seulement comme historique
# technique. Les bilans nutritionnels de portion ne sont plus composés.
def page_gauche(c, rec, res, numero):
    from recettes_mise_en_page import page
    return page(c, rec, res, numero, 'gauche')


def page_droite(c, rec, res, numero):
    from recettes_mise_en_page import page
    return page(c, rec, res, numero, 'droite')
