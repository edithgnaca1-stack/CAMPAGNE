# DOCUMENTS LIVRÉS — « Mon assiette, mon diabète »

Tous les documents finaux sont **dans cette branche**, dossier `guide/output/`
(plus la fiche technique d'impression dans `guide/09_impression/`).
Chemin direct sur GitHub :
`guide/output/` → https://github.com/edithgnaca1-stack/CAMPAGNE/tree/arena/1c8255b6-campagne/guide/output

| Document | Chemin dans la branche | Ce que c'est |
|---|---|---|
| Livre complet (PDF, rogné 190 × 240 mm) | `guide/output/MON_ASSIETTE_MON_DIABETE_livre.pdf` | 128 pages : liminaires, Parties I à V, 30 fiches en doubles pages, index alphabétique |
| Livre complet (PDF, fond perdu 5 mm) | `guide/output/MON_ASSIETTE_MON_DIABETE_livre_fond_perdu.pdf` | Version imprimeur : traits de coupe, /TrimBox 190 × 240 mm |
| Étendue de couverture | `guide/output/MON_ASSIETTE_MON_DIABETE_couverture_dos.pdf` | 4e │ dos (6,2 mm) │ 1re, offset 90 g |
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

## Révision éditoriale et typographique

Le PDF complet révisé compte 128 pages et présente les 30 recettes en doubles
pages (début de recette sur un folio pair). Le texte courant des chapitres est
composé en 12 points, interligne 18 points. Les tableaux, encadrés et fiches
conservent des corps plus petits : l’exigence de 12 points n’y est pas appliquée
uniformément. Le PDF incorpore Tinos (substitut métrique libre de Times New Roman).
Le Word utilise Times New Roman 12 points et un interligne de 1,5 ; il reste
recomposable, et ne reproduit pas les doubles pages fixes du PDF. Les renvois
de l’index du Word correspondent aux folios du PDF. Les photos de plats citées
dans les données sources sont absentes ; les illustrations vectorielles des
assiettes ont été conservées dans le PDF, sans leur substituer de fausses photos.
