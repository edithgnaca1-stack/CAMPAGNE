# ÉTAPE 5 — Résultats des calculs nutritionnels
## Valeurs par portion des 30 fiches, contrôles de qualité et lecture éditoriale

> Fichiers produits : `resultats.json` (détail complet par ingrédient, sources, hypothèses),
> `resultats.csv` (synthèse), `synthese_lisible.txt` (tableau + contrôles), `NOTE_qualite_donnees.md`
> (traçabilité et limites).
> Reproduction : `python3 05_calculs/run_calculs.py`

---

## 1. Rappel de la méthode appliquée

1. **Hiérarchie des sources** : table FAO/INFOODS *Composition of Selected Foods from West Africa*
   (2010) d'abord ; à défaut, étude africaine évaluée par des pairs ; à défaut, hypothèse explicite
   écrite dans le code (`TECH`) et reprise dans la fiche.
2. **Pesée en grammes de la partie comestible crue** (sans os, arêtes, peau non consommée, épluchures) ;
   le poids tel qu'acheté et le rendement figurent dans la fiche.
3. **Formes cuites de la table utilisées quand l'aliment est bouilli puis égoutté** (patate douce 02_014,
   plantain 02_008) : elles intègrent déjà les pertes hydrosolubles.
4. **Énergie** : valeur publiée si disponible, sinon facteurs d'Atwater (protéines 4, lipides 9,
   glucides disponibles 4, fibres 2 kcal/g).
5. **Sodium** : sel ajouté × 393 mg/g + sodium propre des aliments + cubes comptés
   (10 g de cube = 3,9 g de sel = 1 560 mg de Na). Équivalent sel = sodium × 2,54.
6. **Rendement de cuisson** : hypothèse explicite par fiche, contrôlée automatiquement.
7. **Arrondis et mention « estimation »** : énergie 5 kcal, macronutriments 0,5 g, sodium 10 mg.

### 1.1 Décision éditoriale prise à cette étape : le cube d'assaisonnement
Le premier calcul complet a montré qu'**un plat familial cuisiné avec du sel ET un cube apporte
1,5 à 2,2 g de sel par portion, soit 30 à 44 % du repère quotidien de l'OMS en un seul repas** —
alors même que ces fiches se présentent comme des versions adaptées. Un livre destiné à des personnes
vivant avec le diabète (et souvent avec une hypertension associée) ne peut pas publier une « version
allégée » à 44 % du repère de sel.

**Décision : dans les 30 fiches, la version de référence calculée ne contient pas de cube.**
Le cube reste présent dans la liste des ingrédients, en **option chiffrée** : chaque fiche indique
explicitement le surcoût en sodium d'un cube de 10 g (généralement **+390 mg par portion**). Le goût
est assuré par l'**afitin** (graines de néré fermentées, 36,8 g de protéines/100 g, pas de sel ajouté),
l'ail, l'oignon, le gingembre, le piment et le citron. Cette décision est cohérente avec :
- l'OMS : **< 5 g de sel par jour** (< 2 000 mg de sodium) ;
- l'ADA 2025 (§5) : limiter les aliments ultratransformés et le sodium ;
- les mesures publiées : les cubes vendus en Afrique de l'Ouest contiennent **39 % de sel au Sud-Bénin**
  (Dossou-Yovo *et al.*, *IJIAS* 2016) et jusqu'à **64 % au Nord-Togo** (Adjangba *et al.*, 2020),
  contre un repère OMS de 15 g/100 g ; 100 % des cubes analysés au Togo contiennent du glutamate.

Résultat après décision : **28 fiches sur 29 apportent ≤ 1,25 g de sel (25 % du repère OMS) par portion**,
maximum **1,30 g** (fiche 20, poisson braisé et sauce piment).

---

## 2. Tableau des valeurs calculées par portion

*Toutes les valeurs sont des **estimations**. Incertitude globale : ± 20 % sur l'énergie et les
macronutriments, ± 30 % sur le sodium. Voir `NOTE_qualite_donnees.md` § 5.*

| # | Fiche | Portion | Énergie | Glucides totaux | dont disponibles | Protéines | Lipides | Fibres | Sodium | Sel équivalent | % repère sel OMS | % énergie lipides |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **1** | Koko — bouillie de maïs fermenté, peu sucrée | 538 g | **237 kcal** | 43.9 g | 43.1 g | 6.4 g | 4.2 g | 0.8 g | 50 mg | 0,12 g | 2 % | 16 % |
| **2** | Bouillie de soja non sucrée (soja koko) | 250 g | **124 kcal** | 11.4 g | 6.5 g | 10.4 g | 5.2 g | 4.9 g | 70 mg | 0,17 g | 3 % | 38 % |
| **3** | Pâte de maïs blanche et sauce gombo frais | 475 g | **450 kcal** | 71.3 g | 67.6 g | 20.0 g | 10.2 g | 3.7 g | 270 mg | 0,68 g | 14 % | 20 % |
| **4** | Amiwo — pâte rouge de maïs à l'huile de palme, version allégée | 362 g | **432 kcal** | 62.4 g | 59.5 g | 13.2 g | 15.1 g | 2.9 g | 240 mg | 0,61 g | 12 % | 31 % |
| **5** | Akassa et sauce crincrin à l'afitin | 462 g | **309 kcal** | 37.3 g | 34.9 g | 16.1 g | 11.1 g | 2.4 g | 290 mg | 0,73 g | 15 % | 32 % |
| **6** | Riz au gras béninois enrichi en légumes | 525 g | **631 kcal** | 96.7 g | 89.1 g | 31.4 g | 14.9 g | 7.6 g | 410 mg | 1,03 g | 21 % | 21 % |
| **7** | Gari soaki amélioré — gari mouillé au poisson et aux légumes | 300 g | **357 kcal** | 55.6 g | 53.5 g | 14.6 g | 9.9 g | 2.1 g | 100 mg | 0,26 g | 5 % | 25 % |
| **8** | Ablo — gâteau vapeur de riz et de maïs, peu sucré | 156 g | **195 kcal** | 43.4 g | 42.2 g | 4.0 g | 0.8 g | 1.2 g | 380 mg | 0,97 g | 19 % | 4 % |
| **9** | Igname bouillie et sauce tomate à l'œuf | 438 g | **404 kcal** | 70.6 g | 60.7 g | 11.4 g | 10.9 g | 9.9 g | 290 mg | 0,74 g | 15 % | 24 % |
| **10** | Foufou d'igname (télibo) et sauce graine légère | 588 g | **762 kcal** | 99.5 g | 84.1 g | 28.4 g | 31.5 g | 15.3 g | 280 mg | 0,71 g | 14 % | 37 % |
| **11** | Patate douce à chair jaune et sauce aux feuilles vertes | 445 g | **368 kcal** | 64.6 g | 55.9 g | 12.8 g | 8.4 g | 8.7 g | 280 mg | 0,71 g | 14 % | 21 % |
| **12** | Plantain mûr bouilli et poisson braisé | 388 g | **535 kcal** | 89.7 g | 83.5 g | 30.9 g | 7.4 g | 6.1 g | 480 mg | 1,22 g | 24 % | 12 % |
| **13** | Niébé en sauce tomate (haricots à la béninoise) | 375 g | **353 kcal** | 57.4 g | 47.4 g | 18.3 g | 7.9 g | 10.0 g | 220 mg | 0,56 g | 11 % | 20 % |
| **14** | Sauce arachide au poulet, version maîtrisée | 475 g | **425 kcal** | 21.8 g | 16.2 g | 29.1 g | 26.2 g | 5.6 g | 270 mg | 0,7 g | 14 % | 55 % |
| **15** | Sauce gombo séché au poisson fumé (févi kpla) | 300 g | **159 kcal** | 8.7 g | 6.9 g | 11.4 g | 9.0 g | 1.8 g | 110 mg | 0,27 g | 5 % | 51 % |
| **16** | Sauce gboma (amarante) à l'huile rouge | 225 g | **180 kcal** | 15.3 g | 9.5 g | 11.6 g | 9.2 g | 5.8 g | 200 mg | 0,52 g | 10 % | 46 % |
| **17** | Sauce de feuilles de manioc (précuisson obligatoire) | 375 g | **331 kcal** | 34.8 g | 27.8 g | 23.4 g | 12.5 g | 7.0 g | 200 mg | 0,51 g | 10 % | 34 % |
| **18** | Sauce tomate-oignon-piment de base (le fond de la cuisine béninoise) | 200 g | **108 kcal** | 11.5 g | 8.7 g | 3.1 g | 6.1 g | 2.8 g | 310 mg | 0,78 g | 16 % | 51 % |
| **19** | Sauce egusi aux feuilles vertes (graine de melon) | 450 g | **388 kcal** | 13.9 g | 9.6 g | 34.4 g | 22.6 g | 4.3 g | 290 mg | 0,73 g | 15 % | 52 % |
| **20** | Poisson braisé, sauce piment-tomate et crudités | 375 g | **300 kcal** | 22.5 g | 18.6 g | 36.8 g | 7.9 g | 3.8 g | 510 mg | 1,3 g | 26 % | 24 % |
| **21** | Sauce claire au poisson frais | 350 g | **171 kcal** | 8.8 g | 6.7 g | 21.4 g | 6.1 g | 2.1 g | 360 mg | 0,91 g | 18 % | 32 % |
| **22** | Poulet en sauce tomate (version allégée du « poulet DG ») | 550 g | **350 kcal** | 16.9 g | 11.9 g | 36.7 g | 16.2 g | 5.0 g | 450 mg | 1,15 g | 23 % | 42 % |
| **23** | Wagashi grillé aux légumes (fromage peulh) | 300 g | **273 kcal** | 15.0 g | 11.5 g | 12.2 g | 19.1 g | 3.5 g | 220 mg | 0,56 g | 11 % | 63 % |
| **24** | Assiette de légumes locaux vapeur à l'afitin et à l'huile rouge | 312 g | **164 kcal** | 22.0 g | 14.5 g | 6.8 g | 7.0 g | 7.5 g | 230 mg | 0,59 g | 12 % | 38 % |
| **25** | Attiéké, poisson braisé et sauce oignon-tomate | 348 g | **480 kcal** | 78.1 g | 74.6 g | 27.5 g | 8.2 g | 3.5 g | 370 mg | 0,94 g | 19 % | 15 % |
| **26** | Omelette aux légumes et petite portion de pâte | 350 g | **369 kcal** | 39.3 g | 36.7 g | 18.1 g | 16.1 g | 2.6 g | 360 mg | 0,93 g | 19 % | 39 % |
| **27** | **Fruits de saison en portions repères** | *tableau de 7 portions au choix* | | | | | | | | | | |
| | ↳ Mangue mûre (pulpe) | 100 g | 62 kcal | 15.3 g | — | 0.6 g | 0.2 g | 2.0 g | 5 mg | — | — | — |
| | ↳ Papaye mûre | 150 g | 57 kcal | 14.4 g | — | 0.8 g | 0.1 g | 2.9 g | 4 mg | — | — | — |
| | ↳ Ananas | 150 g | 84 kcal | 20.2 g | — | 0.6 g | 0.5 g | 2.1 g | 3 mg | — | — | — |
| | ↳ Orange | 100 g | 45 kcal | 10.6 g | — | 0.8 g | 0.3 g | 1.7 g | 3 mg | — | — | — |
| | ↳ Banane | 75 g | 75 kcal | 18.1 g | — | 1.0 g | 0.2 g | 1.4 g | 2 mg | — | — | — |
| | ↳ Goyave | 100 g | 58 kcal | 15.1 g | — | 1.0 g | 0.4 g | 5.0 g | 3 mg | — | — | — |
| | ↳ Pastèque | 200 g | 60 kcal | 13.4 g | — | 1.0 g | 0.4 g | 0.6 g | 4 mg | — | — | — |
| **28** | Arachides grillées (collation protéinée) | 50 g | **289 kcal** | 12.3 g | 9.2 g | 12.1 g | 22.5 g | 3.1 g | 100 mg | 0,25 g | 5 % | 70 % |
| **29** | Banane rôtie à la cannelle (dessert sans sucre ajouté) | 110 g | **113 kcal** | 27.3 g | 25.1 g | 1.5 g | 0.4 g | 2.2 g | 0 mg | 0,01 g | 0 % | 3 % |
| **30** | Bissap peu sucré (infusion d'oseille de Guinée) | 215 g | **19 kcal** | 4.8 g | 4.8 g | 0.0 g | 0.0 g | 0.1 g | 0 mg | 0,0 g | 0 % | 0 % |

---

## 3. Lecture éditoriale des résultats

### 3.1 Ce que disent les chiffres sur les 21 fiches-repas
| Indicateur | Minimum | Maximum | Moyenne | Repère de référence |
|---|---:|---:|---:|---|
| Énergie par repas | 124 kcal | 762 kcal | 366 kcal | 2 000 kcal/jour (femme), 2 500 (homme), activité modérée — OMS/FAO |
| Glucides totaux | 8.8 g | 99.5 g | 49 g | 45 à 75 % de l'énergie sur la journée — OMS |
| Protéines | 4.0 g | 36.8 g | 19 g | 15 g = 1 portion — Guide alimentaire du Bénin |
| Lipides | 0.8 g | 31.5 g | 12 g | 15 à 30 % de l'énergie — OMS |
| Fibres | 0.8 g | 15.3 g | 5 g | ≥ 14 g/1 000 kcal (ADA 2025) ; ≥ 25 g/jour (OMS) |
| Sodium | 50 mg | 510 mg | 292 mg | < 2 000 mg/jour — OMS |

**Points forts du corpus**
- **Aucun repas ne dépasse 766 kcal** (fiche 10, foufou d'igname et sauce graine, explicitement présentée
  comme un plat d'occasion). 18 fiches-repas sont sous 500 kcal.
- **12 fiches sur 29 atteignent ou dépassent 15 g de protéines** par portion, critère officiel
  d'une portion protéique du guide béninois — sans viande importée ni complément industriel.
- **Sodium maîtrisé partout** : maximum 510 mg par portion, soit 26 % du repère quotidien OMS.
- **Les plats les plus riches en fibres sont les plats traditionnels** : foufou + sauce graine (15,3 g),
  niébé en sauce (10,0 g), igname bouillie + sauce tomate-œuf (9,9 g), patate douce + feuilles (8,7 g).

**Points de vigilance à traiter dans le texte du livre**
- **7 fiches-repas sur 21 atteignent le repère ADA de 14 g de fibres pour 1 000 kcal.**
  Les fiches de pâtes et de bouillies (koko, amiwo, akassa, ablo, riz au gras) sont structurellement
  pauvres en fibres parce que les farines utilisées sont raffinées et que la portion de légumes reste
  modeste. **Conséquence éditoriale** : la rubrique « Mon assiette » de ces fiches doit insister sur
  l'ajout de légumes-feuilles et sur la possibilité d'utiliser une farine complète ; la Partie II
  consacre un chapitre aux fibres avec ces chiffres.
- **Les fibres publiées sont des « fibres brutes »** (méthode Weende) dans la plupart des entrées
  africaines : les valeurs réelles de fibres alimentaires sont **supérieures** à celles du tableau.
  Signalétique obligatoire à côté de chaque valeur.
- **Les plats à base d'oléagineux restent denses** : sauce arachide (55 % de l'énergie sous forme de
  lipides), sauce egusi (52 %), wagashi grillé (63 %), arachides grillées (70 %). Ces fiches assument
  leur densité, affichent la portion maîtrisée et renvoient à la Partie IV (matières grasses).
- **Le sodium affiché est un minimum** pour 17 fiches, parce que le sodium de l'afitin, du poisson fumé,
  du gari, de l'attiéké, du wagashi et des feuilles vertes **n'a pas été déterminé** dans les sources
  consultées. Le tableau et les fiches le disent.

### 3.2 Écarts entre repère officiel et portion réellement consommée
Les mesures béninoises (Levesque, Delisle & Agueh, *Public Health Nutrition* 2014, n = 541, sud-Bénin)
donnent des portions réellement consommées très supérieures aux repères du guide : pâte de maïs
**587,4 g** (repère 185 g), akassa **345,2 g** (repère 185 g), riz cuit **259,1 g** (repère 220 g),
gari **104,3 g** (repère 60 g), teloubo **364,7 g** (repère 175 g).

Les portions calculées dans ce livre se situent **entre les deux** : 250 à 263 g de pâte (fiches 3, 10),
250 g d'akassa (fiche 5), 220 g de riz cuit (fiche 6), 60 g de gari sec (fiche 7), 198 g de plantain
(fiche 12), 208 g de patate douce (fiche 11). **Ce choix est assumé** : proposer d'emblée le repère
officiel à un lecteur qui mange trois fois plus produirait un rejet ; proposer la portion réellement
consommée ne répondrait pas à l'objectif glycémique. Chaque fiche affiche donc le repère officiel,
la portion calculée et la portion habituelle, avec la phrase « c'est la composition de l'assiette qui
change d'abord, pas seulement sa taille ».

---

## 4. Contrôles automatiques exécutés (`run_calculs.py`)

| Contrôle | Résultat |
|---|---|
| Références de composition manquantes | **0** (51 références utilisées, toutes présentes) |
| Ingrédients non chiffrables (`non_calcule`) | **0** sur 30 fiches |
| Écart énergie publiée vs Atwater recalculé (> 10 %) | **0** |
| Énergie hors bornes selon le type de fiche | **0** |
| Rendement déclaré incohérent (poids servi ÷ ingrédients non égouttés hors [0,60 – 1,15]) | **0** |
| Portion repère ≠ portion calculée (> 5 %) | **0** |
| Sodium > 1 200 mg par portion | **0** (max 510 mg) |
| Lipides > 45 % de l'énergie hors fiches attendues | **0 alerte**, 3 notes justifiées |
| Numérotation continue 1 → 30, identifiants uniques | **OK** |

**20 notes attendues** sont listées dans `synthese_lisible.txt` : 17 concernent le sodium non déterminé
dans la source pour au moins un ingrédient, 3 concernent la densité lipidique normale des oléagineux et
du fromage local. Aucune n'est une erreur ; toutes sont reprises dans les fiches concernées.

---

## 5. Limites affichées dans le livre

1. **WAFCT 2019 non relue** (fichier inaccessible) : la base est la table FAO/INFOODS 2010.
2. **Aucun index glycémique de plat béninois** n'est publié : le livre raisonne en « profil glycémique
   attendu » et ne donne **aucun chiffre d'IG** pour un plat local.
3. **Vitamines non publiées au niveau de la recette** (colonnes vitaminiques désalignées dans
   l'extraction du PDF de la table FAO 2010 pour une partie des aliments).
4. **Sodium partiellement non chiffré** (afitin, poisson fumé, gari, attiéké, wagashi, feuilles vertes) :
   les valeurs sont des **minimums**.
5. **Variabilité réelle des aliments** : le wagashi analysé au sud-Bénin contient 21,0 ± 2,3 % de lipides
   (*Dairy* 2024) contre 6,3 à 6,9 % dans d'autres études béninoises ; l'attiéké publié varie de 156 à
   215 kcal/100 g. Les fiches concernées affichent la fourchette.
6. **Mesures ménagères** : le bol de 250 ml, la louche et la poignée ne sont pas des instruments de
   mesure. Les grammes sont donnés pour permettre l'apprentissage, puis remplacés par des repères visuels.
