"""Images incorporées aux exports ; aucun téléchargement au moment de la lecture."""
from pathlib import Path
from io import BytesIO
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
import pymupdf
from charte import enregistrer_polices, BRUN, GROUPE_COULEUR, GROUPE_LABEL
import assiette

BASE = Path(__file__).resolve().parent
PHOTOS = BASE / 'photos'
FIGURES = BASE / 'figures'
CREDIT = 'Illustration culinaire de synthèse · suggestion de présentation'


def photo_recette(rec):
    p = PHOTOS / f'{rec["num"]:02d}.jpg'
    return p if p.exists() else None


def _png(buffer, chemin):
    doc = pymupdf.open(stream=buffer.getvalue(), filetype='pdf')
    doc[0].get_pixmap(matrix=pymupdf.Matrix(2, 2), alpha=False).save(str(chemin))
    doc.close()
    return chemin


def figure_assiette(grp, titre='Composition de la portion', bol=False, nom='assiette'):
    FIGURES.mkdir(parents=True, exist_ok=True)
    chemin = FIGURES / f'{nom}.png'
    f = enregistrer_polices()
    b = BytesIO()
    c = Canvas(b, pagesize=(440, 125))
    assiette.dessiner_assiette(c, 65, 67, 47, grp, bol=bol, legende=False)
    c.setFillColor(BRUN)
    c.setFont(f['sans_bd'], 11)
    c.drawString(130, 106, titre[:65])
    y = 86
    for cle, g in grp.items():
        if g <= 0:
            continue
        c.setFillColor(GROUPE_COULEUR[cle]); c.rect(132, y-2, 8, 8, fill=1, stroke=0)
        c.setFillColor(BRUN); c.setFont(f['sans'], 10)
        c.drawString(148, y, f'{GROUPE_LABEL[cle]} : {g:.0f} g')
        y -= 14
    c.setFont(f['sans_it'], 8)
    c.drawString(15, 8, 'Schéma de composition ; les volumes réels varient avec la cuisson.')
    c.save()
    return _png(b, chemin)


def figure_mesures():
    """Repères de capacité publiés ; les masses dépendent de l'aliment."""
    FIGURES.mkdir(parents=True, exist_ok=True)
    chemin = FIGURES / 'mesures_menageres.png'
    f = enregistrer_polices()
    b = BytesIO(); c = Canvas(b, pagesize=(440, 190))
    c.setFillColor(BRUN); c.setStrokeColor(BRUN)
    c.setFont(f['sans_bd'], 13); c.drawString(15, 170, 'Mesures ménagères : des capacités, pas des poids')
    # Coupes graduées, dessin coté avec niveaux repérés.
    for x, width, height, label, vol in [(30, 90, 70, 'Bol repère', '250 ml'), (175, 52, 85, 'Verre bamboo', '215 ml')]:
        c.setLineWidth(1.3)
        p = c.beginPath(); p.moveTo(x, 130); p.lineTo(x+8, 130-height)
        p.lineTo(x+width-8, 130-height); p.lineTo(x+width, 130); c.drawPath(p)
        c.setLineWidth(.6); c.line(x+3, 117, x+width-3, 117)
        c.setFont(f['sans_bd'], 11); c.drawCentredString(x+width/2, 28, label)
        c.setFont(f['sans'], 11); c.drawCentredString(x+width/2, 13, vol)
    c.ellipse(305, 100, 351, 127, fill=0, stroke=1); c.line(351, 113, 410, 113)
    c.setFont(f['sans_bd'], 10); c.drawCentredString(357, 79, 'Cuillère à soupe rase')
    c.setFont(f['sans'], 10); c.drawCentredString(357, 64, '15 ml, repère de capacité')
    c.setFont(f['sans_it'], 9); c.drawCentredString(357, 42, 'Ne pas confondre ml et g.')
    c.save(); return _png(b, chemin)
