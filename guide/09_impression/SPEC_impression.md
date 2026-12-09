# Fiche technique d'impression — Mon assiette, mon diabète

## Fichiers livrés
| Fichier | Usage |
|---|---|
| `output/MON_ASSIETTE_MON_DIABETE_livre.pdf` | intérieur rogné, 210 × 270 mm, 124 pages |
| `output/MON_ASSIETTE_MON_DIABETE_livre_fond_perdu.pdf` | intérieur avec fond perdu 5 mm, traits de coupe et /TrimBox |
| `output/MON_ASSIETTE_MON_DIABETE_couverture_dos.pdf` | étendue extérieure : 4e | dos | 1re, dos 6.0 mm (offset 90 g) |
| `output/MON_ASSIETTE_MON_DIABETE_livre.docx` | version éditable (relecture, corrections) |

## Format et pagination
- Format fini : **210 × 270 mm**, portrait ; fond perdu **5 mm** tous bords.
- Bloc intérieur : 124 pages, dont 1re de couverture et 4e intégrées au PDF
  pour consultation. Pour l'impression : retirer ces 2 pages du bloc
  → **122 pages intérieures** (une page blanche est ajoutée pour la
  parité, folio pair en regard de la 4e).
- Paginaire : cahiers assemblés ou dos carré collé au choix de l'imprimeur ;
  le PDF est paginé en pages simples, sans imposition (l'imposition est laissée
  à l'imprimeur, qui connaît sa presse).

## Dos (dos carré collé)
Feuillets = pages intérieures / 2 = 61. Épaisseur du bloc :
| Papier intérieur | Épaisseur (bulk) | Dos |
|---|---|---|
| offset 90 g | 1,1 cm³/g | 6.0 mm |
| offset 115 g | 1,1 cm³/g | 7.7 mm |
| offset 135 g | 1,3 cm³/g | 10.7 mm |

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
  perdu ; /TrimBox = 210 × 270 mm centré.
- Aucune zone de texte à moins de 8 mm du bord rogné (marges 16/20 mm).
- Folios : pairs à gauche, impairs à droite ; pas de folio sur les
  ouvertures de partie ni sur la couverture.
