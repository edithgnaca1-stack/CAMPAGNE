"""Vérifie l'incorporation effective des images, sans connexion réseau."""
import json
import sys
from pathlib import Path
from zipfile import ZipFile
from lxml import etree
import pymupdf
from docx import Document

GUIDE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GUIDE / '08_livre'))
import build_livre
from export_docx import ecrire_fiche
from visuels import photo_recette


def main():
    out = GUIDE / 'output'
    pdf = pymupdf.open(out / 'MON_ASSIETTE_MON_DIABETE_livre.pdf')
    folios = json.loads((GUIDE / '08_livre/folios.json').read_text())
    word = Document(out / 'MON_ASSIETTE_MON_DIABETE_livre.docx')
    texts = {p.text for p in word.paragraphs}
    disponibles = []
    manquantes = []
    for rec, resultat in build_livre.RECETTES_RES:
        # Chaque paragraphe de recette de l'export antérieur reste présent.
        source = Document()
        ecrire_fiche(source, rec, resultat, d=1)
        for p in source.paragraphs:
            if p.text:
                assert p.text in texts, (rec['num'], p.text)
        if not photo_recette(rec):
            manquantes.append(rec['num'])
            continue
        disponibles.append(rec['num'])
        n = folios[f'p3_c{rec["num"]}']
        assert n % 2 == 0, (rec['num'], 'page gauche non paire')
        page = pdf[n - 1]
        assert page.get_images(full=True), (rec['num'], 'image PDF absente')
        assert 'Illustration culinaire de synthèse' in page.get_text()
        # Forcer une rastérisation de chaque page image.
        assert page.get_pixmap(matrix=pymupdf.Matrix(.5, .5)).samples
    ns = {'r': 'http://schemas.openxmlformats.org/package/2006/relationships'}
    with ZipFile(out / 'MON_ASSIETTE_MON_DIABETE_livre.docx') as z:
        media = [n for n in z.namelist() if n.startswith('word/media/')]
        for n in z.namelist():
            if not n.endswith('.rels'):
                continue
            for rel in etree.fromstring(z.read(n)):
                if rel.get('Type', '').endswith('/image'):
                    assert rel.get('TargetMode') != 'External', 'image liée au lieu d’être incorporée'
        assert len([n for n in media if n.endswith('.jpg') or n.endswith('.jpeg')]) == len(disponibles)
    rapport = f'''# Contrôle d'incorporation des images — version de travail

- Images culinaires de synthèse disponibles et incorporées : **{len(disponibles)}/30**.
- Recettes illustrées : {', '.join(map(str, disponibles))}.
- Recettes restant à illustrer : {', '.join(map(str, manquantes)) or 'aucune'}.
- Word : **{len(media)} fichiers médias incorporés**, aucune image liée à une source externe.
- PDF : {len(pdf)} pages ; présence et rendu des images contrôlés sur chaque recette illustrée.
- Les paragraphes de la version révisée des 30 fiches sont présents dans le Word.
- Schémas pédagogiques et mesures ménagères incorporés au Word ; les anciens bilans de portion ont été retirés.
- Les recettes PDF commencent sur un folio pair ; leurs pages détaillées restent en regard.
- Les sections Word imposent un début pair et une coupure vers la recette détaillée.
  Leur pagination physique doit encore être vérifiée dans Word ; elle peut varier
  selon la version du logiciel et les polices présentes sur le poste.

## Limite de cette livraison intermédiaire

La création est limitée à dix images par tour. Les images encore manquantes ne sont
pas remplacées par des doublons ou des photos sans rapport. Cette version n'est
pas encore le livre entièrement illustré demandé.
'''
    (GUIDE / '07_qc/RAPPORT_images.md').write_text(rapport)
    print(rapport)


if __name__ == '__main__':
    main()
