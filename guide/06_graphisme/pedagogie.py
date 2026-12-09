"""Schémas pédagogiques originaux, texte vectoriel dans le PDF et PNG incorporé au Word."""
from io import BytesIO
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
import pymupdf
from charte import enregistrer_polices

DOSSIER = Path(__file__).resolve().parent / 'figures'
LARGEUR, HAUTEUR = 640, 280
F = enregistrer_polices()
BRUN=HexColor('#342D26'); VERT=HexColor('#436847'); BLEU=HexColor('#324F71'); ROUGE=HexColor('#922F23'); GRIS=HexColor('#F4F1E9')


def texte(c, s, x, y, w, size=13, bold=False, couleur=BRUN):
    f=F['sans_bd'] if bold else F['sans']
    c.setFont(f,size);c.setFillColor(couleur)
    for line in simpleSplit(s,f,size,w):
        c.drawString(x,y,line);y-=size*1.25
    return y


def carte(c,x,y,w,h,titre,corps,col=BLEU):
    c.setFillColor(GRIS);c.setStrokeColor(col);c.setLineWidth(.8)
    c.roundRect(x,y-h,w,h,5,stroke=1,fill=1)
    yy=texte(c,titre,x+12,y-24,w-24,15,True,col)-8
    size=13
    while len(simpleSplit(corps,F['sans'],size,w-24))*size*1.25 > yy-(y-h+12) and size>10:
        size-=.5
    texte(c,corps,x+12,yy,w-24,size)


def fleche(c,x1,y1,x2,y2,col=VERT):
    import math
    c.setStrokeColor(col);c.setFillColor(col);c.setLineWidth(2)
    c.line(x1,y1,x2,y2);a=math.atan2(y2-y1,x2-x1)
    p=c.beginPath();p.moveTo(x2,y2);p.lineTo(x2-9*math.cos(a-.4),y2-9*math.sin(a-.4));p.lineTo(x2-9*math.cos(a+.4),y2-9*math.sin(a+.4));p.close();c.drawPath(p,fill=1,stroke=0)


TITRES={
'insuline':'Glucose, insuline et cellules',
'types_diabete':'Trois situations, un suivi adapté',
'assiette_equilibree':'Composer le repas avec les aliments du marché',
'portions_main':'Des repères à adapter à la personne',
'hypoglycemie':'Hypoglycémie : reconnaître et agir',
'cuissons':'Comparer les modes de cuisson',
'quotidien':'Préparer les repas de la semaine',
'securite':'Conserver les aliments sans prendre de risque',
'etiquette':'Lire une étiquette en trois regards',
}


def dessiner(c,nom):
    c.setFillColor(HexColor('#FFFFFF'));c.rect(0,0,LARGEUR,HAUTEUR,fill=1,stroke=0)
    texte(c,TITRES[nom],15,255,610,20,True)
    if nom=='insuline':
        carte(c,15,220,165,145,'1. Après le repas','Une partie des aliments est transformée en glucose. Celui-ci passe dans le sang.')
        carte(c,237,220,165,145,'2. L’insuline','Cette hormone est fabriquée par le pancréas. Elle aide les cellules à utiliser le glucose.')
        carte(c,459,220,165,145,'3. Dans la cellule','Le glucose peut être utilisé comme énergie. Si l’insuline manque ou agit mal, il reste trop élevé dans le sang.')
        fleche(c,185,145,230,145);fleche(c,408,145,451,145)
        texte(c,'Image pédagogique simplifiée : l’insuline n’est pas une clé matérielle.',15,39,610,11)
    elif nom=='types_diabete':
        for x,t,txt in [(15,'Type 1','Déficit majeur en insuline. L’insuline est indispensable au traitement.'),(226,'Type 2','Résistance à l’insuline et sécrétion insuffisante. Le traitement dépend de la situation.'),(437,'Pendant la grossesse','Le diabète gestationnel nécessite un suivi de la mère et de l’enfant, y compris après la grossesse.')]:
            carte(c,x,220,188,165,t,txt)
        texte(c,'Ces situations peuvent concerner des personnes de profils différents.',15,28,610,11)
    elif nom=='assiette_equilibree':
        cx,cy,r=157,130,92
        c.setFillColor(VERT);c.wedge(cx-r,cy-r,cx+r,cy+r,90,180,fill=1,stroke=0)
        c.setFillColor(HexColor('#CEA047'));c.wedge(cx-r,cy-r,cx+r,cy+r,270,90,fill=1,stroke=0)
        c.setFillColor(BLEU);c.wedge(cx-r,cy-r,cx+r,cy+r,0,90,fill=1,stroke=0)
        c.setStrokeColor(BRUN);c.circle(cx,cy,r,fill=0,stroke=1)
        carte(c,293,220,330,170,'Une règle visuelle','½ légumes et feuilles ; ¼ féculent ; ¼ aliment riche en protéines. La matière grasse de cuisson reste mesurée. De l’eau pour accompagner le repas.',VERT)
        texte(c,'La taille de l’assiette et les quantités se discutent avec l’équipe soignante.',15,12,610,11)
    elif nom=='portions_main':
        # Ustensiles et silhouettes de mains, avec la zone de mesure visible.
        c.setLineWidth(1.6); c.setStrokeColor(BRUN)
        # Bol : niveau de remplissage explicitement coté.
        c.setFillColor(GRIS)
        p=c.beginPath();p.moveTo(25,191);p.curveTo(35,100,130,100,140,191);p.close();c.drawPath(p,fill=1,stroke=1)
        c.line(28,179,137,179)
        texte(c,'250 ml',56,150,90,14,True,VERT)
        # Louche : manche et coupe concave, pas de volume imposé.
        c.setFillColor(GRIS);c.ellipse(184,121,265,171,fill=1,stroke=1)
        c.line(248,162,277,221);c.line(253,160,282,219)
        # Paume : doigts et pouce distincts ; ombrage de la paume sans les doigts.
        c.setFillColor(GRIS)
        for fx,fy,fh in [(339,174,44),(355,177,55),(371,177,59),(387,174,48)]:
            c.roundRect(fx,fy,13,fh,6,fill=1,stroke=1)
        c.roundRect(337,119,65,71,18,fill=1,stroke=1)
        p=c.beginPath();p.moveTo(340,141);p.curveTo(325,149,312,179,321,184);p.curveTo(329,189,339,167,347,166);c.drawPath(p,stroke=1,fill=1)
        c.setFillColor(HexColor('#D9E4D7'));c.roundRect(347,131,45,43,12,fill=1,stroke=0)
        # Poignée creuse : contour de la main portant des feuilles.
        c.setFillColor(GRIS)
        p=c.beginPath();p.moveTo(477,145);p.curveTo(468,178,488,191,498,172);p.curveTo(517,151,548,151,565,170);p.curveTo(587,191,602,169,589,147);p.curveTo(570,110,500,108,477,145);c.drawPath(p,fill=1,stroke=1)
        c.setFillColor(VERT)
        for xx,yy in [(511,171),(531,181),(550,171)]:
            p=c.beginPath();p.moveTo(xx,yy-16);p.curveTo(xx-25,yy,xx-17,yy+22,xx,yy+14);p.curveTo(xx+21,yy+17,xx+22,yy-3,xx,yy-16);c.drawPath(p,fill=1,stroke=0)
        for x,t,txt in [(15,'Bol repère','Capacité de 250 ml ; la masse dépend de l’aliment.'),(170,'Louche','Capacité variable : l’étalonner avec le bol.'),(325,'Paume','Sans les doigts, un repère de portion de protéine.'),(480,'Poignée creuse','Un repère visuel pour les feuilles ou les légumes.')]:
            texte(c,t,x,95,145,14,True,VERT);texte(c,txt,x,75,142,12)
        texte(c,'La taille des mains varie. Ces dessins ne donnent pas une équivalence universelle en grammes.',15,12,610,10)
    elif nom=='hypoglycemie':
        carte(c,15,220,180,152,'Signes d’alerte','Sueurs, tremblements, faim, faiblesse ou confusion. Vérifier la glycémie si possible.',ROUGE)
        carte(c,229,220,180,152,'Consciente et peut avaler','15 g de sucre rapide, puis attendre 15 minutes et contrôler. Répéter si la glycémie reste basse.',ROUGE)
        carte(c,443,220,180,152,'Ne peut pas avaler','Rien par la bouche. Alerter les secours. Glucagon prescrit si disponible, administré par une personne formée.',ROUGE)
        # Deux conduites distinctes selon la capacité d'avaler, pas une succession.
        texte(c,'Sous 0,70 g/L : agir. En cas de malaise grave, demander une aide urgente. Source : CDC, 2024.',15,28,610,11)
    elif nom=='cuissons':
        for x,t,txt in [(15,'Eau ou vapeur','Mesurer l’eau et adapter la durée au légume. Les feuilles de manioc nécessitent une préparation spécifique.'),(226,'Braisage','Surveiller la cuisson, limiter la carbonisation et cuire le poisson ou la viande à cœur.'),(437,'Friture','L’aliment absorbe de la matière grasse. Mesurer l’huile et éviter de la laisser fumer.')]:
            carte(c,x,220,188,165,t,txt,VERT)
    elif nom=='quotidien':
        for x,t,txt in [(15,'Prévoir','Choisir quelques plats familiaux. Vérifier les aliments déjà disponibles avant les achats.'),(226,'Acheter','Associer légumes, féculents et protéines locales. Privilégier les produits de saison.'),(437,'Servir','Adapter les quantités à chaque personne. Le plat reste familial ; les portions sont individuelles.')]:
            carte(c,x,220,188,165,t,txt,VERT)
    elif nom=='securite':
        carte(c,15,220,290,165,'Temps et température','Ne pas laisser un plat cuit plus de 2 heures à température ambiante. Réfrigérer rapidement, de préférence sous 5 °C. Sans froid, préparer pour une consommation immédiate.',ROUGE)
        carte(c,333,220,290,165,'Cuisine propre','Séparer le cru et le cuit. Utiliser de l’eau sûre. Cuire à cœur et réchauffer complètement. L’ombre ou un récipient fermé ne remplacent pas le froid.',VERT)
        texte(c,'Source : OMS, Cinq clefs pour des aliments plus sûrs.',15,28,610,11)
    elif nom=='etiquette':
        for x,t,txt in [(15,'1. Ingrédients','Lire la liste dans l’ordre. Repérer sucres ajoutés, sirops et sel, sans se limiter au nom commercial.'),(226,'2. Même base','Comparer les produits pour 100 g ou 100 ml. Une portion indiquée par le fabricant peut être petite.'),(437,'3. Sel et sucres','Distinguer sel et sodium. Examiner la quantité réellement consommée et la fréquence.')]:
            carte(c,x,220,188,165,t,txt,VERT)


def bloc(nom):
    DOSSIER.mkdir(exist_ok=True,parents=True)
    buf=BytesIO();c=Canvas(buf,pagesize=(LARGEUR,HAUTEUR));dessiner(c,nom);c.save()
    (DOSSIER/f'{nom}.pdf').write_bytes(buf.getvalue())
    doc=pymupdf.open(stream=buf.getvalue(),filetype='pdf');doc[0].get_pixmap(matrix=pymupdf.Matrix(2,2),alpha=False).save(str(DOSSIER/f'{nom}.png'));doc.close()
    return ('schema',nom,HAUTEUR/LARGEUR)


def dessiner_bloc(c,nom,x,y,w):
    c.saveState();c.translate(x,y-w*HAUTEUR/LARGEUR);c.scale(w/LARGEUR,w/LARGEUR);dessiner(c,nom);c.restoreState()
