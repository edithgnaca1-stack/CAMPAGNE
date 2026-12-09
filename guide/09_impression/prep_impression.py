"""ÉTAPE 9 — Préparation du paquet d'impression.

À partir du livre rogné et de sa version fond perdu (5 mm), produit :
  1. `output/..._livre_fond_perdu.pdf` complété : traits de coupe dans la marge
     perdue et /TrimBox au format fini 190 × 240 mm ;
  2. `output/..._couverture_dos.pdf` : étendue extérieure dos compris
     (4e | dos | 1re), dos calculé pour un offset 90 g ;
  3. `09_impression/SPEC_impression.md` : fiche technique pour l'imprimeur.
Usage : python3 09_impression/prep_impression.py
"""
import os

import pymupdf as fitz

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
OUT = os.path.join(RACINE, "output")
LIVRE = os.path.join(OUT, "MON_ASSIETTE_MON_DIABETE_livre.pdf")
FOND_PERDU = os.path.join(OUT, "MON_ASSIETTE_MON_DIABETE_livre_fond_perdu.pdf")
COUV_DOS = os.path.join(OUT, "MON_ASSIETTE_MON_DIABETE_couverture_dos.pdf")
SPEC = os.path.join(ICI, "SPEC_impression.md")

MM = 72 / 25.4
ROGNE = (190 * MM, 240 * MM)
BLEED = 5 * MM
COUV_RGB = (0x8A / 255, 0x2F / 255, 0x1D / 255)
OCRE_RGB = (0xD9 / 255, 0xA0 / 255, 0x3C / 255)
BLANC_RGB = (1, 1, 1)


def traits_et_trimbox():
    doc = fitz.open(FOND_PERDU)
    W, H = doc[0].rect.width, doc[0].rect.height
    b = BLEED
    o = 2 * MM  # retrait des traits avant le bord rogné
    for pg in doc:
        for x, y in ((b, b), (W - b, b), (b, H - b), (W - b, H - b)):
            # marque horizontale (le long du bord rogné horizontal)
            x0 = 0 if x == b else W - b + o
            x1 = b - o if x == b else W
            pg.draw_line(fitz.Point(x0, y), fitz.Point(x1, y),
                         color=(0, 0, 0), width=0.3)
            # marque verticale
            y0 = 0 if y == b else H - b + o
            y1 = b - o if y == b else H
            pg.draw_line(fitz.Point(x, y0), fitz.Point(x, y1),
                         color=(0, 0, 0), width=0.3)
        doc.xref_set_key(pg.xref, "TrimBox",
                         f"[{b:.2f} {b:.2f} {W - b:.2f} {H - b:.2f}]")
    doc.save(FOND_PERDU, incremental=True, encryption=fitz.PDF_ENCRYPT_KEEP)
    return doc.page_count


def epaisseurs(pages_interieurs):
    feuillets = (pages_interieurs + 1) // 2 + (pages_interieurs % 2 == 1)
    out = {}
    for g, bulk in ((90, 1.1), (115, 1.1), (135, 1.3)):
        caliper = g * bulk / 1000.0  # mm par feuillet
        out[g] = feuillets * caliper
    return out


def couverture_dos(n_pages):
    interieurs = n_pages - 2          # 1re et 4e imprimées à part
    if interieurs % 2:
        interieurs += 1               # page blanche à ajouter en fin de bloc
    dos_mm = epaisseurs(interieurs)[90]
    dos = dos_mm * MM
    src = fitz.open(LIVRE)
    doc = fitz.open()
    W = 190 * MM * 2 + dos + 2 * BLEED
    H = 240 * MM + 2 * BLEED
    pg = doc.new_page(width=W, height=H)
    pg.draw_rect(pg.rect, color=None, fill=COUV_RGB)
    # 4e à gauche, 1re à droite (pages rognées du livre)
    r4 = fitz.Rect(BLEED, BLEED, BLEED + 190 * MM, BLEED + 240 * MM)
    r1 = fitz.Rect(W - BLEED - 190 * MM, BLEED, W - BLEED, BLEED + 240 * MM)
    pg.show_pdf_page(r4, src, src.page_count - 1)
    pg.show_pdf_page(r1, src, 0)
    # titre au dos, lu de haut en bas
    rd = fitz.Rect(BLEED + 190 * MM, BLEED, BLEED + 190 * MM + dos, H - BLEED)
    pg.insert_textbox(rd, "MON ASSIETTE, MON DIABÈTE  ·  Marie-Edith GNACADJA",
                      rotate=270, fontsize=8, color=BLANC_RGB,
                      align=fitz.TEXT_ALIGN_CENTER)
    doc.save(COUV_DOS)
    return dos_mm, interieurs


def spec(n_pages, dos_mm, interieurs):
    txt = f"""# Fiche technique d'impression — Mon assiette, mon diabète

## Fichiers livrés
| Fichier | Usage |
|---|---|
| `output/MON_ASSIETTE_MON_DIABETE_livre.pdf` | intérieur rogné, 190 × 240 mm, {n_pages} pages |
| `output/MON_ASSIETTE_MON_DIABETE_livre_fond_perdu.pdf` | intérieur avec fond perdu 5 mm, traits de coupe et /TrimBox |
| `output/MON_ASSIETTE_MON_DIABETE_couverture_dos.pdf` | étendue extérieure : 4e | dos | 1re, dos {dos_mm:.1f} mm (offset 90 g) |
| `output/MON_ASSIETTE_MON_DIABETE_livre.docx` | version éditable (relecture, corrections) |

## Format et pagination
- Format fini : **190 × 240 mm**, portrait ; fond perdu **5 mm** tous bords.
- Bloc intérieur : {n_pages} pages, dont 1re de couverture et 4e intégrées au PDF
  pour consultation. Pour l'impression : retirer ces 2 pages du bloc
  → **{interieurs} pages intérieures** (une page blanche est ajoutée pour la
  parité, folio pair en regard de la 4e).
- Paginaire : cahiers assemblés ou dos carré collé au choix de l'imprimeur ;
  le PDF est paginé en pages simples, sans imposition (l'imposition est laissée
  à l'imprimeur, qui connaît sa presse).

## Dos (dos carré collé)
Feuillets = pages intérieures / 2 = {interieurs // 2}. Épaisseur du bloc :
| Papier intérieur | Épaisseur (bulk) | Dos |
|---|---|---|
| offset 90 g | 1,1 cm³/g | {epaisseurs(interieurs)[90]:.1f} mm |
| offset 115 g | 1,1 cm³/g | {epaisseurs(interieurs)[115]:.1f} mm |
| offset 135 g | 1,3 cm³/g | {epaisseurs(interieurs)[135]:.1f} mm |

Le fichier `couverture_dos.pdf` est calculé pour le 90 g ; redemander une
étendue si un autre papier est retenu.

## Couleurs et fonds
- Fonds pleine page : ivoire `#FBF6EC` (intérieur), brique `#8A2F1D`
  (couverture, ouvertures de parties I et III, 4e), olive `#3F6B3A`,
  indigo `#2E4A6B`, ocre `#D9A03C` (ouvertures de parties).
- Ces aplats doivent déborder dans le fond perdu : c'est le cas dans le
  fichier fond perdu ; ne pas réimposer de marge blanche au massicotage.
- Impression quadri recommandée ; vérifier le noir des textes (gris chaud
  `#2C2118`, pas de noir pur).

## Polices et tracés
- Polices incorporées (DejaVu Sans / Serif / Mono) : aucun achat de licence.
- Tous les éléments (assiettes, motifs tissés, filets) sont vectoriels.

## Contrôles attendus à réception
- Traits de coupe visibles aux quatre coins de chaque page du fichier fond
  perdu ; /TrimBox = 190 × 240 mm centré.
- Aucune zone de texte à moins de 8 mm du bord rogné (marges 16/20 mm).
- Folios : pairs à gauche, impairs à droite ; pas de folio sur les
  ouvertures de partie ni sur la couverture.
"""
    with open(SPEC, "w", encoding="utf-8") as f:
        f.write(txt)


def main():
    n = traits_et_trimbox()
    dos_mm, interieurs = couverture_dos(n)
    spec(n, dos_mm, interieurs)
    print(f"Paquet d'impression prêt : {n} pages, dos {dos_mm:.1f} mm "
          f"({interieurs} pages intérieures)")
    print("Fichiers :", FOND_PERDU, COUV_DOS, SPEC, sep="\n  ")


if __name__ == "__main__":
    main()
