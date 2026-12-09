# DOCUMENTS LIVRÉS — « Mon assiette, mon diabète »

Tous les documents finaux sont **dans cette branche**, dossier `guide/output/`
(plus la fiche technique d'impression dans `guide/09_impression/`).
Chemin direct sur GitHub :
`guide/output/` → https://github.com/edithgnaca1-stack/CAMPAGNE/tree/arena/1c8255b6-campagne/guide/output

| Document | Chemin dans la branche | Ce que c'est |
|---|---|---|
| Livre complet (PDF, rogné 190 × 240 mm) | `guide/output/MON_ASSIETTE_MON_DIABETE_livre.pdf` | 129 pages : liminaires, Parties I à V, 30 fiches en doubles pages, index alphabétique |
| Livre complet (PDF, fond perdu 5 mm) | `guide/output/MON_ASSIETTE_MON_DIABETE_livre_fond_perdu.pdf` | Version imprimeur : traits de coupe, /TrimBox 190 × 240 mm |
| Étendue de couverture | `guide/output/MON_ASSIETTE_MON_DIABETE_couverture_dos.pdf` | 4e │ dos (6,3 mm) │ 1re, offset 90 g |
| Livre complet (Word éditable) | `guide/output/MON_ASSIETTE_MON_DIABETE_livre.docx` | Compagnon éditable du livre, index inclus |
| Fiches recettes (PDF) | `guide/output/MON_ASSIETTE_MON_DIABETE_partie3_fiches.pdf` | 58 pages : les 30 fiches seules + méthode de calcul |
| Fiches recettes (Word éditable) | `guide/output/MON_ASSIETTE_MON_DIABETE_partie3_fiches.docx` | Compagnon éditable des fiches |
| Fiche technique d'impression | `guide/09_impression/SPEC_impression.md` | Formats, dos, papiers, contrôles pour l'imprimeur |
| Rapport qualité (18 points) | `guide/07_qc/RAPPORT_qc_18_points.md` | 30 fiches : 0 manquement, 0 avertissement |

## Regénérer les documents
```bash
python3 guide/05_calculs/run_calculs.py        # valeurs nutritionnelles
python3 guide/07_qc/qc_18_points.py            # contrôle des 30 fiches
python3 guide/06_graphisme/build_pdf.py        # fiches PDF
python3 guide/08_livre/make_index.py           # livre PDF + index (2 passes)
python3 guide/07_qc/export_docx.py             # fiches DOCX
python3 guide/08_livre/export_docx_livre.py    # livre DOCX
FOND_PERDU_MM=5 LIVRE_SORTIE=guide/output/MON_ASSIETTE_MON_DIABETE_livre_fond_perdu.pdf \
    python3 guide/08_livre/build_livre.py      # livre fond perdu
python3 guide/09_impression/prep_impression.py # traits de coupe + dos + spec
```

## Illustration en cours — lot 1 sur 3

**Il s’agit d’une version intermédiaire : 10 images culinaires sur 30 sont intégrées.**
Les recettes 1 à 10 possèdent leur propre image de synthèse photoréaliste dans
le PDF et le Word, sans lien externe. Les recettes 11 à 30 restent à illustrer.
Aucun emplacement vide ni faux nom de photographie n'a été ajouté à leur texte.

Le PDF compte 129 pages. Les 30 recettes sont présentées en doubles pages,
avec début sur un folio pair. Les schémas de composition restent présents à
côté des images culinaires. Une figure des capacités ménagères est ajoutée.
Le Word incorpore 48 médias : dix images culinaires, trente figures de portions,
sept figures pédagogiques de repas et une figure des mesures ménagères.
Ses sections recettes commencent sur une page paire, avec coupure vers les
détails de préparation. La pagination réelle dans Word doit encore être vérifiée.
Tous les paragraphes des fiches de l'ancien export sont conservés.

Le PDF utilise Tinos (substitut métrique de Times New Roman). Les chapitres
restent en 12/18 points ; les fiches ont des corps plus petits. Les images
culinaires portent la mention « Illustration culinaire de synthèse » et ne
sont pas des photographies documentaires de recettes effectivement réalisées.

Contrôle : `python3 guide/07_qc/verifier_images.py`.
État détaillé : `guide/07_qc/RAPPORT_images.md`.
Les exports de fiches seules ne constituent pas la livraison illustrée complète.
