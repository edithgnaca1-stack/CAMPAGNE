# NOTE DE QUALITÉ DES DONNÉES
## Tables de composition, hypothèses et limites déclarées — ÉTAPES 4 et 5

> Cette note accompagne `resultats.json`, `resultats.csv` et `synthese_lisible.txt`.
> Elle est la trace d'audit des 30 fiches : ce qui est mesuré, ce qui est calculé, ce qui est
> estimé, et ce qui n'a pas pu être chiffré. Elle est destinée à être résumée au lecteur dans la
> page « Comment nous avons calculé ces valeurs » (Partie V du livre).

---

## 1. Sources de composition utilisées

| Niveau | Source | Fichier | Entrées | Usage |
|---|---|---|---|---|
| **A** | FAO/INFOODS, *Composition of Selected Foods from West Africa*, 2010 (173 aliments × 30 constituants, moyennes de 7 pays d'Afrique de l'Ouest, valeurs par 100 g de **partie comestible**) | `composition_fao2010.csv` | **90** | Base principale : céréales, tubercules, légumineuses, oléagineux, légumes, fruits, poissons, viandes, œuf, lait, huiles, sucre |
| **B** | Études africaines évaluées par des pairs (revue systématique sur le gari 2026 ; *Food and Nutrition Sciences* 2016 sur l'attiéké ; *Dairy* 2024;5:22 sur le wagashi ; *J. Mater. Environ. Sci.* 2023 sur le poisson fumé ; *PMC13685202* 2026 et *South African J. Clinical Nutrition* 2019 sur les feuilles vertes ; *IJIAS* 2016 et *Open J. Nutr. Food Sci.* 2020 sur les cubes) | `composition_sources_complementaires.csv` | **11** (T1–T11) | Aliments absents de la table FAO 2010 : gari, attiéké, wagashi, poisson fumé, gboma/amarante, cube, farine et pâte de maïs, akassa, bouillie de maïs, base tomate maison |
| **C** | Hypothèses documentées en interne (ingrédients « techniques ») | `calc.py`, dictionnaire `TECH` | **11** | Eau, sel, piment, gingembre, ail, bicarbonate, aromates, calyces de bissap, menthe/vanille/cannelle, jus de citron, cube |

**Hiérarchie appliquée** : FAO/INFOODS d'abord ; à défaut, étude africaine à comité de lecture avec
population et méthode identifiables ; à défaut, hypothèse explicite écrite dans le code et reprise
dans la fiche. Aucun chiffre n'est inventé.

### 1.1 Limite majeure assumée : WAFCT 2019
La table FAO/INFOODS *West African Food Composition Table* 2019 (Vincent A., Grande F., …
Charrondière U.R., FAO 2020, 556 p., ISBN 978-92-5-132223-9) est la référence la plus récente pour
l'Afrique de l'Ouest. **Le fichier n'a pas pu être téléchargé depuis l'environnement de travail**
(accès restreint) : elle n'a donc pas été relue ligne à ligne. La table 2010, accessible et
intégralement transcrite, a servi de base. Conséquence : quelques aliments béninois récents
(aliments fortifiés, plats de gargote standardisés) ne sont pas couverts. **Cette limite est affichée
dans le livre**, et la page de méthode indique que les valeurs doivent être révisées dès qu'un accès
à la WAFCT 2019 sera possible.

### 1.2 Vitamines non reprises
Dans le PDF de la table FAO 2010, l'extraction automatique du texte a **désaligné les colonnes de
vitamines** pour plusieurs aliments (codes 02_005–02_016, 04_001–04_003, 05_008–05_019). Par
prudence, **aucune valeur de vitamine issue de ces lignes n'a été reprise** dans le CSV, sauf
recoupement avec une autre source publiée. Les macronutriments, les minéraux majeurs (Ca, Fe, Na)
et l'énergie de ces lignes ont été vérifiés par contrôle de cohérence (voir § 4) et sont exploitables.
Conséquence éditoriale : le livre ne publie **pas** de tableau de vitamines par recette ; il publie
énergie, glucides, protéines, lipides, fibres et sodium, et renvoie aux aliments pour les
micronutriments.

---

## 2. Règles de saisie des recettes

### 2.1 Poids de la partie comestible
Les tables FAO/INFOODS sont exprimées **par 100 g de partie comestible**. Le champ `g` de chaque
ingrédient contient donc le poids de la partie réellement consommée, **à l'état cru**, et non le
poids tel qu'acheté. Le poids d'achat et le rendement figurent dans le champ `mesure`.

Rendements de préparation appliqués (documentés, non mesurés en cuisine dans cette session) :

| Aliment tel qu'acheté | Partie comestible retenue | Justification |
|---|---|---|
| Poisson entier écaillé, vidé | **65 %** (chair) | Rendement usuel des poissons ronds entiers (tête, arêtes, queue) |
| Poulet en morceaux avec os, peau retirée | **65 %** (chair) | Rendement usuel d'un poulet découpé |
| Igname, patate douce | **81 %** (épluché) | Perte de peau et de parties abîmées |
| Plantain | **65 %** (pulpe) | Perte de peau |
| Carotte | **90 %** (épluché) | Perte de peau et des deux extrémités |

Les **pertes de parage inférieures à 10 %** (queues de gombo, tiges de feuilles vertes, extrémités de
haricots verts, peau d'aubergine) ne sont **pas déduites** : biais d'environ **+1 à 3 %** sur les
valeurs affichées, déclaré comme négligeable devant l'incertitude globale (voir § 5).

### 2.2 Formes cuites préférées aux formes crues quand la table les fournit
Lorsque l'aliment est bouilli **et égoutté**, la composition de la forme bouillie est utilisée avec le
poids cuit, car elle intègre déjà la perte de nutriments hydrosolubles dans l'eau jetée :

| Fiche | Aliment | Référence utilisée |
|---|---|---|
| 11 | Patate douce à chair jaune bouillie | FAO **02_014** (106 kcal/100 g) |
| 12 | Plantain mûr bouilli | FAO **02_008** (156 kcal/100 g) |

Lorsque l'aliment est cuit **dans son eau de cuisson qui est consommée** (riz au gras par absorption,
niébé en sauce, bouillies, pâtes), la composition de la forme **crue/sèche** est utilisée avec le
poids sec : aucun nutriment n'est perdu, l'eau de cuisson étant intégrée au rendement déclaré.

**Cas non couvert** : il n'existe **aucune entrée « igname bouillie » ni « foufou d'igname »** dans la
table FAO 2010. Pour les fiches 9 et 10, la composition de l'igname crue (02_019, 128 kcal/100 g) est
appliquée au poids épluché. Cela **surestime légèrement** l'énergie et les minéraux hydrosolubles
passés dans l'eau de cuisson égouttée. Biais déclaré, non chiffré (aucun facteur de rétention
accessible n'a été utilisé plutôt que d'en inventer un).

### 2.3 Fraction consommée (`frac_consomme`)
Quand une partie de l'ingrédient est éliminée pendant la préparation, le champ `frac_consomme`
 minore la contribution nutritionnelle. Une seule fiche l'utilise :

- **Fiche 2 (bouillie de soja)** : `frac_consomme = 0,75` — le soja est mixé puis **filtré** ;
  environ 25 % des protéines et des solides restent dans l'okara, qui n'est pas consommé dans cette
  version. Hypothèse déclarée, non mesurée : elle **minore** les valeurs affichées (principe de
  prudence). La fiche indique par ailleurs que l'okara peut être réutilisé.

### 2.4 Eau de cuisson égouttée (`eau_egouttee_g`)
Le poids de l'eau de cuisson jetée est déclaré séparément pour que l'audit des rendements
(§ 4) compare le poids servi aux ingrédients **réellement présents dans l'assiette**. Fiches
concernées : 9, 10, 11, 12.

---

## 3. Calculs

| Grandeur | Méthode |
|---|---|
| **Énergie** | Valeur **publiée** dans la table lorsqu'elle existe ; sinon facteurs d'Atwater : protéines 4 kcal/g, lipides 9 kcal/g, glucides disponibles 4 kcal/g, fibres 2 kcal/g |
| **Glucides affichés** | Glucides **totaux** = glucides disponibles + fibres. Les deux sont publiés séparément dans `resultats.csv` pour éviter toute confusion |
| **Fibres** | Les tables africaines publient souvent des **fibres brutes** (méthode Weende), qui **sous-estiment** les fibres alimentaires totales. Signalétique obligatoire dans le livre |
| **Sodium** | Sel ajouté × **393 mg de Na par gramme de sel** (masse molaire de NaCl) + sodium propre des aliments. Les **cubes sont exclus des 12 recettes de référence** (décision § 3.1) et proposés en **option chiffrée** : 1 cube de 10 g ≈ 3,9 g de sel ≈ **1 560 mg de Na** (sel moyen 39,00 % au Sud-Bénin, Dossou-Yovo *et al.*, *IJIAS* 2016;17(1):94-99 ; fourchette 17,66–53,66 %) |
| **Équivalent sel** | Sodium (mg) × 2,54 ÷ 1 000 = grammes de sel. Repère OMS : **< 5 g/jour** |
| **Rendement de cuisson** | Hypothèse **explicite par fiche** (`hypothese_rendement`) : poids total servi, déduction faite de l'évaporation, de l'absorption et de l'égouttage |
| **Arrondis** | Énergie : 5 kcal ; macronutriments : 0,5 g ; sodium : 10 mg. Toute valeur publiée porte la mention **« estimation »** |

### 3.1 Conversion des cubes en sodium — point de vigilance
La teneur en sel des cubes vendus en Afrique de l'Ouest varie fortement :
- Sud-Bénin : sel moyen **39,00 %** (17,66–53,66 %) — *IJIAS* 2016 ;
- Nord-Togo : poids moyen **9,4 g**, sel moyen **64 %** (40–76 %), 100 % des cubes contiennent du
  glutamate — *Open Journal of Nutrition and Food Science* 2020;2(1):1012 ;
- Nigeria : sodium sur étiquette **20,6–24,3 g/100 g** (moyenne 22,84) contre un repère OMS de
  15 g/100 g — *Nutrition & Food Science International Journal* 2024;13(3).

L'hypothèse retenue (10 g de cube = 3,9 g de sel = 1 560 mg de Na) est la **plus prudente des
valeurs béninoises** : elle **sous-estime** le sodium d'un cube togolais ou nigérian (jusqu'à
≈ 2 400 mg). Le sodium affiché pour les fiches utilisant un cube doit donc être lu comme un
**minimum**. Les fiches concernées le disent.

### 3.2 Fiche 27 (fruits) : mode « alternatives »
La fiche 27 n'est pas une recette mais un **tableau de portions** : chaque ligne est un fruit au
choix, calculé indépendamment (`mode = "alternatives"` dans `resultats.json`). Les lignes ne
s'additionnent pas.

---

## 4. Contrôles de cohérence exécutés

| Contrôle | Méthode | Résultat |
|---|---|---|
| Intégrité des CSV | Nombre de champs par ligne vs en-tête | **4 lignes réparées** dans `composition_sources_complementaires.csv` (T6, T7, T8, T11 : virgules non protégées dans le nom de l'aliment → colonnes décalées) et **1** dans `composition_fao2010.csv` (04_022, feuilles de Vernonia : virgule finale en trop). Après réparation : 90 + 11 lignes, **0 anomalie** |
| Cohérence énergétique des 90 entrées FAO | Écart entre énergie publiée et énergie recalculée par Atwater | **90/90 lignes avec un écart < 18 %** ; 2 lignes (01_039 sorgho, 09_006 perche) ont une somme des constituants à 105–107 % de la matière (arrondis de la table source), sans décalage de colonnes |
| Références des ingrédients | Chaque `ref` doit exister dans les tables | **51 références utilisées, 0 manquante** |
| Atwater vs énergie par portion | Écart > 10 % signalé | **0 alerte** sur les 30 fiches |
| Bornes physiologiques | Énergie par portion selon la nature de la fiche (repas 120–950 kcal ; sauces 60–600 ; collations/desserts/boissons 10–500) | **0 alerte** |
| Répartition lipidique | > 45 % de l'énergie (70 % pour sauces, collations, desserts) | **0 alerte** ; **3 notes attendues** et justifiées dans les fiches (sauce arachide, wagashi, arachides grillées) |
| Sodium | > 1 200 mg par portion | **0 alerte** (maximum : 200 mg, fiche 22) |
| Rendements déclarés | Poids servi ÷ (somme des ingrédients − eau égouttée) attendu entre 0,60 et 1,15 | **0 alerte** sur 29 fiches (fiche 27 en mode alternatives) |
| Portion repère vs portion calculée | Écart > 5 % signalé | **0 alerte** |
| Ingrédients non chiffrables | Liste `non_calcule` par fiche | **0 ingrédient non chiffré** sur les 30 fiches |

Reproduire ces contrôles : `python3 05_calculs/run_calculs.py`

---

## 5. Incertitude globale et façon de lire les chiffres

Les valeurs affichées sont des **estimations**, pas des analyses de laboratoire. Trois sources
d'incertitude se cumulent :

1. **Variabilité de l'aliment** — variété, saison, zone, maturité. Exemple documenté : le wagashi
   analysé au sud-Bénin contient 21,0 ± 2,3 % de lipides (*Dairy* 2024), tandis que d'autres études
   béninoises rapportent 6,3 à 6,9 % (*Tougan et al.* 2021) : un facteur 3 sur le même nom d'aliment.
   L'attiéké publié varie de 156 à 215 kcal/100 g.
2. **Variabilité de la préparation** — quantité d'huile réellement versée, densité de la pâte, temps
   de réduction, part de sauce effectivement servie. Un bol de sauce de gargote peut contenir deux à
   trois fois l'huile de la recette domestique.
3. **Approximation des mesures ménagères** — le « bol » de 250 ml, la « louche » et la « poignée » ne
   sont pas des instruments de mesure.

**Ordre de grandeur raisonnable : ± 20 % sur l'énergie et les macronutriments, ± 30 % sur le sodium.**
C'est pourquoi le livre :
- arrondit systématiquement et écrit « environ » ;
- raisonne en **repères** (1 bol, 1 louche, la paume) plutôt qu'en grammes au dixième ;
- ne publie **aucun index glycémique de plat béninois** (aucune mesure publiée accessible — voir § 6) ;
- présente les plats riches avec leurs **fourchettes** quand la variabilité est connue.

---

## 6. Ce qui n'a PAS été chiffré (et pourquoi)

| Élément | Statut | Traitement dans le livre |
|---|---|---|
| **Index glycémique des plats béninois** | Aucune mesure publiée accessible sur un plat béninois complet. Les seules données africaines disponibles portent sur des aliments isolés ou d'autres pays (attiéké ≈ 63, placali ≈ 106, tô de maïs élevé — *Nutrients* 2015;7:1267) | Le livre raisonne en **« profil glycémique attendu »** (structure du repas, fibres, lipides, protéines) et **ne publie aucun chiffre d'IG béninois** |
| **Concentré de tomate industriel** | Aucune valeur ouest-africaine fiable accessible ; les produits sont très variables en sel et en sucres | Signalé comme limite quand il est utilisé ; les recettes de référence utilisent la tomate fraîche |
| **Crevettes et petits poissons séchés** | Absents des tables consultées | Non utilisés dans les 30 fiches calculées ; mentionnés en variantes non chiffrées |
| **Sodium des plats de gargote** | Impossible à connaître sans analyse | Fourchettes indiquées, et le sodium calculé des fiches avec cube est présenté comme un **minimum** |
| **Calyces de bissap** | Aucune table ne donne la composition de l'infusion ; la FAO 2010 ne contient que les feuilles de roselle (04_016) | Contribution comptée comme nulle (hypothèse déclarée) ; l'énergie de la fiche 30 provient uniquement du sucre ajouté |
| **Aromates en quantité < 10 g** (piment, gingembre, laurier, menthe, vanille, cannelle) | Contribution très faible, valeurs non disponibles de façon fiable | Comptés comme négligeables (hypothèse déclarée dans `TECH`) |
| **Vitamines par recette** | Voir § 1.2 | Non publiées au niveau de la recette |

---

## 7. Journal des corrections apportées aux données

1. **CSV complémentaires** — les lignes T7 (farine de maïs), T8 (pâte de maïs cuite) et T11 (base
   tomate) contenaient une virgule non protégée dans le nom de l'aliment : toutes les colonnes
   suivantes étaient décalées d'un rang, et l'énergie apparaissait dans la colonne « protéines ».
   Correction par mise entre guillemets. La ligne T6 (cube) avait deux champs manquants : complétée
   avec les 7 champs vides attendus.
2. **CSV FAO** — la ligne 04_022 (feuilles de Vernonia) comportait une virgule finale en trop
   (19 champs pour 18 colonnes). Correction par suppression de la virgule excédentaire. La queue
   minérale de cette ligne reste incomplète (Mg, K, Na, Zn non renseignés) : aliment **non utilisé**
   dans les 30 fiches, sans effet sur les résultats.
3. **Poids « tel qu'acheté » → « partie comestible »** — 12 ingrédients corrigés (poissons entiers
   des fiches 3, 12, 19, 21, 25 ; poulets des fiches 14 et 22 ; ignames des fiches 9 et 10 ; patate
   douce de la fiche 11 ; plantain de la fiche 12 ; carottes des fiches 6, 20, 22, 24). Avant
   correction, les protéines de ces fiches étaient surestimées de **30 à 55 %**.
4. **Fiche 2 (bouillie de soja)** — le volume d'eau (2,5 L) et le nombre de portions (4) donnaient
   une portion irréaliste de 600 g. Réécriture : 1,5 L d'eau, bouillie épaisse, **6 portions de
   250 g** (1 bol), alignées sur le repère officiel du guide béninois, et `frac_consomme = 0,75`
   pour l'okara filtré.
5. **Fiche 12 (plantain + poisson)** — le poids total servi déclaré (1 900 g) ne correspondait pas à
   la somme des aliments cuits (1 550 g), l'eau de cuisson étant égouttée. Corrigé, avec portion
   repère réalignée (388 g).
6. **Fiche 9 (igname bouillie)** — poids total servi ramené de 1 950 g à 1 750 g (la mention
   « arrondi à 1 950 g avec l'eau résiduelle » était contradictoire avec l'égouttage). Portion repère
   réalignée (438 g).
7. **Fiche 25 (attiéké)** — la portion de sauce déclarée (190 g) était supérieure à ce que donnent
   500 g de légumes crus réduits (≈ 450 g pour 4 = 112 g). Poids total ramené à 1 390 g, portion
   repère à 348 g.
8. **Fiches 11 et 12** — passage aux formes **bouillies** de la table FAO (02_014, 02_008), plus
   fidèles que les formes crues pour un aliment égoutté.
9. **Fiche 30 (bissap)** — le rendement déclaré (2 050 g) ne correspondait pas à 8 verres du repère
   béninois de 215 ml. Corrigé à 1 720 g, ce qui donne exactement **5 g de sucre ajouté par verre**.
10. **Unités du dictionnaire `TECH` (correction majeure)** — le moteur `calc.py` multiplie chaque
    valeur par `g/100` : toutes les entrées de composition, y compris les entrées « techniques »
    (`TECH`), doivent donc être exprimées **par 100 g**. La première saisie de SEL, CUBE et BICARB
    était **par gramme**, ce qui divisait le sodium par 100 (un plat salé affichait < 100 mg de Na
    par portion). Détection par contrôle croisé : « plat avec sel ajouté et < 100 mg de Na par
    portion = signal d'alerte ». Corrigé : SEL = 39 300 mg de Na/100 g, CUBE = 15 600 mg de
    Na/100 g, bicarbonate à l'échelle. Les colonnes des deux CSV portent depuis l'unité explicite
    (par 100 g de partie comestible).
11. **Cube d'assaisonnement : sorti des 12 recettes de référence** — sel + cube cumulaient
    1,5 à 2,2 g de sel par portion, soit **30 à 44 % du repère OMS de 5 g/jour** sur un seul repas.
    Décision éditoriale : la recette de référence est cuisinée **sans cube** (goût assuré par
    l'afitin — 36,8 g de protéines/100 g sans sodium —, ail, oignon, gingembre, piment, citron) et
    le cube devient une **option chiffrée +390 mg de Na par portion**. Dans les données : les
    12 cubes passent à `g = 0` avec la mention « facultatif » (exclus du calcul, mesure ménagère
    conservée à la lecture). Contexte : le cube fournit 39 % du sel consommé au sud-Bénin
    (Dossou-Yovo 2016) et 64 % au nord-Togo (Adjangba 2020).
12. **Sodium non chiffré = minimum affiché** — le sodium de l'afitin, du poisson fumé, des feuilles
    vertes, du gari, du wagashi et de l'attiéké n'est pas déterminé dans les tables consultées :
    17 fiches portent la note `sodium_non_chiffre`, leur valeur affichée est un **minimum**, et le
    livre le dit (zone C + page de méthode). En cohérence, **24 phrases « Sel : » chiffrées**
    ouvrent désormais les précautions des fiches avec sel ajouté (12 injectées lors de la
    correction du sodium, 12 ajoutées à l'ÉTAPE 7 sur le critère : sel ajouté **et** sodium non
    entièrement chiffré **ou** équivalent sel ≥ 0,5 g/portion). Vérifié par
    `07_qc/qc_18_points.py`.
13. **Compression éditoriale des précautions (ÉTAPE 6)** — les 30 listes `precautions` ont été
    réécrites en style télégraphique (maximum **434 caractères** par fiche, contre 689 avant) pour
    tenir dans la double page sans troncature : information intégralement conservée (chiffres,
    populations concernées, gestes), formulations raccourcies. Le contrôle des 18 points
    (point 18) et le journal de mise en page (« aucune troncature ») valident la réécriture.
