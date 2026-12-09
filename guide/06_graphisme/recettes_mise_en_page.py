"""Fiches en deux pages : contenus pratiques, sans bilan nutritionnel de portion."""
import re
from html import escape
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_JUSTIFY
from reportlab.platypus import Paragraph, Table, TableStyle, Spacer, Image
from reportlab.lib.units import mm
from charte import PAGE, MARGE_EXT, MARGE_INT, MARGE_HAUT, MARGE_BAS, BRUN, BRUN_60, BLANC, SABLE_FONCE, COULEURS_SECTION, ROUGE_BRIQUE
from visuels import photo_recette, CREDIT

CONTROLES = []


def ingredient_texte(ing):
    nom, g, mesure = ing['nom'], float(ing['g']), ing['mesure']
    if g == 0:
        return f'{nom} : facultatif, non ajouté à la préparation de référence.'
    if nom.startswith('Eau') and g >= 1000:
        q = f'{g/1000:g}'.replace('.', ',') + ' litre' + ('s' if g > 1000 else '')
    elif nom.startswith('Eau'):
        q = f'{g:g} ml'
    else:
        q = f'{g:g} g'
    return f'{nom} : {q}, soit {mesure}.'


def pratique(txt):
    """Retire les bilans de nutriments d'une portion, pas les quantités d'aliments."""
    txt = re.sub(r'\s*[≈=]\s*[\d., à+–-]+\s*(?:g|mg|kcal)\s*(?:de |d’|d\x27)(?:glucides|protéines|fibres|sodium)[^.]*', '', txt)
    return txt


def paragraph(txt, size=10, bold=False, color=BRUN, gap=3, justify=False):
    from layout import F
    st = ParagraphStyle('recette', fontName=F['sans_bd'] if bold else F['serif'], fontSize=size, leading=size*1.28,
                        textColor=color, spaceAfter=gap, alignment=TA_JUSTIFY if justify else TA_LEFT)
    return Paragraph(escape(txt), st)


def morceaux(rec, cote, taille):
    from layout import F
    width = PAGE[0] - MARGE_EXT - MARGE_INT
    col = COULEURS_SECTION.get(rec['categorie'], ROUGE_BRIQUE)
    def p(t, bold=False, gap=3): return paragraph(t, taille, bold, col if bold else BRUN, gap)
    def h(t): return paragraph(t, taille+1, True, col, 4)
    flow = []
    if cote == 'gauche':
        flow += [paragraph(f'{rec["num"]:02d} · {rec["nom"]}', 17, True, BRUN, 5),
                 paragraph(rec['nom_local'], 9, color=BRUN_60),
                 paragraph(f'Zone : {rec["zone"]}', 9, color=BRUN_60),
                 paragraph(f'{rec["temps_prep"]} min de préparation · {rec["temps_cuisson"]} min de cuisson · {rec["portions"]} personnes', 9, color=BRUN_60)]
        photo = photo_recette(rec)
        if photo:
            from PIL import Image as PILImage
            with PILImage.open(photo) as im:
                ratio=im.height/im.width
            iw=width; ih=iw*ratio
            if ih > 72*mm:
                ih=72*mm; iw=ih/ratio
            obj=Image(str(photo),width=iw,height=ih);obj.hAlign='CENTER'
            flow += [Spacer(1,4),obj,paragraph(CREDIT,7.4,color=BRUN_60,gap=5)]
        flow += [p(rec['phrase'],True),p(rec['presentation'])]
        def items(titre, valeurs):
            return [h(titre)]+[p('• '+pratique(t)) for t in valeurs if t]
        cols=[items('Conseils',rec['conseils']),items('Version adaptée au diabète',rec['adaptations'])]
        tab=Table([cols],colWidths=[width/2,width/2])
        tab.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
        flow += [Spacer(1,5),tab,h('À servir avec'),p(', '.join(rec['associations'])+'.')]
    else:
        flow += [paragraph(f'{rec["num"]:02d} · {rec["nom"]}',13,True,col,6),
                 h('Ingrédients'),paragraph(f'Pour {rec["portions"]} personnes ; poids de la partie comestible crue.',9,color=BRUN_60)]
        # Aucune justification scientifique dans ces cellules : nom, quantité, mesure.
        rows=[[p('Ingrédient',True),p('Quantité',True),p('Mesure ménagère',True)]]
        for ing in rec['ingredients']:
            g=float(ing['g'])
            if ing['nom'].startswith('Eau'):
                quant=f'{g/1000:g} L' if g>=1000 else f'{g:g} ml'
            else:quant=f'{g:g} g' if g else 'facultatif'
            mes=ing['mesure'] if g else 'non ajouté'
            rows.append([p(ing['nom']),p(quant),p(mes)])
        tab=Table(rows,colWidths=[width*.47,width*.13,width*.40],repeatRows=1)
        tab.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,0),.5,col),('LEFTPADDING',(0,0),(-1,-1),2),('RIGHTPADDING',(0,0),(-1,-1),4),('TOPPADDING',(0,0),(-1,-1),1),('BOTTOMPADDING',(0,0),(-1,-1),1)]))
        flow += [tab,Spacer(1,6),h('Comment faire')]
        for i,texte in enumerate(rec['etapes'],1):
            flow.append(p(f'{i}. {texte}'))
        flow += [Spacer(1,4),h('La technique qui compte'),p(rec['technique_cuisson']),h('Précautions')]
        for t in rec['precautions']:
            # Les apports chiffrés de sodium par portion ont été retirés du rendu.
            if t.startswith('Sel : ≈'):
                t='Sel : limiter le sel ajouté et éviter le cube, surtout en cas d’hypertension ou de maladie rénale. Le poisson fumé peut également être salé.'
            flow.append(p('• '+t))
        a=rec.get('assiette') or {}
        if a.get('precautions') and a['precautions'] not in rec['precautions']:
            flow.append(p(a['precautions']))
        # Les options pratiques restent, sans répéter les calculs de portion.
        if a.get('options'):
            flow += [h('Variantes de repas')]+[p('• '+pratique(t)) for t in a['options']]
    return flow


def page(c,rec,res,numero,cote):
    import layout
    layout.fond_page(c)
    w=PAGE[0]-MARGE_EXT-MARGE_INT
    x=MARGE_EXT if cote=='gauche' else MARGE_INT
    top=PAGE[1]-MARGE_HAUT
    available=top-MARGE_BAS-10
    taille=10.5
    while True:
        flow=morceaux(rec,cote,taille)
        dims=[obj.wrap(w,available) for obj in flow]
        required=sum(h+getattr(obj,'spaceAfter',0) for obj,(_,h) in zip(flow,dims))
        if required<=available or taille<=8.0:
            break
        taille=round(taille-.25,2)
    if required>available:
        raise ValueError(f'Fiche {rec["num"]} {cote} : dépassement {required-available:.1f} points')
    CONTROLES.append({'recette':rec['num'],'cote':cote,'corps':taille,'hauteur':round(required,1),'disponible':round(available,1)})
    y=top
    for obj,(_,h) in zip(flow,dims):
        obj.drawOn(c,x,y-h)
        y-=h+getattr(obj,'spaceAfter',0)
    layout.pied_page(c,cote=='gauche',numero)
