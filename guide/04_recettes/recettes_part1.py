# -*- coding: utf-8 -*-
"""
Recettes 1 à 10 — MON ASSIETTE, MON DIABÈTE
Contenu éditorial validé (ÉTAPE 4) : ingrédients, mesures ménagères, étapes,
techniques, adaptations, assiette, associations, précautions, variantes.
Les valeurs nutritionnelles sont CALCULÉES par calc.py (ÉTAPE 5) à partir de
sources vérifiées ; rien n'est saisi à la main ici.
"""

RECETTES_1 = [

# ---------------------------------------------------------------- 1
dict(
    id="koko_peu_sucre", num=1, categorie="petits_dejeuners", cat_label="Petits-déjeuners",
    nom="Koko — bouillie de maïs fermenté, peu sucrée",
    nom_local="Koko (fon) · Aklui (bouillie épaisse) · Ogi (yoruba)",
    zone="Tout le Bénin",
    origine="Préparation pan-béninoise et ouest-africaine à base de maïs fermenté, consommée au petit-déjeuner "
            "et souvent vendue au bord de la route le matin. La fermentation (12 à 48 h) donne le goût légèrement "
            "acide caractéristique. Les variantes sont nombreuses : bouillie claire (koko) ou épaisse (aklui), "
            "avec ou sans lait, avec ou sans sucre.",
    presentation="Le koko est le petit-déjeuner le plus répandu au Bénin : un bol de bouillie tiède, parfois "
                 "accompagné de beignets, de pain ou de restes de sauce. Son point faible n'est pas le maïs : "
                 "c'est ce qu'on y ajoute. Un bol de koko peut contenir trois à quatre cuillères à café de "
                 "sucre, soit 15 à 20 g de sucres libres : le tiers du maximum quotidien recommandé par l'OMS "
                 "(50 g), avant même le lait sucré, le beignet et le reste de la journée. Cette version garde le goût "
                 "acide et parfumé de la fermentation, mais remet le sucre à sa juste place.",
    phrase="Le koko n'est pas le problème. Ce qu'on met dedans l'est souvent.",
    portions=4, temps_prep=15, temps_cuisson=15, cout=1, difficulte=1, sans_frigo=True,
    ingredients=[
        dict(nom="Farine de maïs fermenté (mawè) ou maïs moulu fermenté", g=200,
             mesure="1 bol et 1/4 (≈ 325 ml) de farine", etat="cru, sec", ref="T7"),
        dict(nom="Eau", g=2000, mesure="8 bols (2 L)", etat="—", ref="EAU"),
        dict(nom="Sucre", g=20, mesure="4 cuillères à café rases (pour 4 bols, soit 1 c. à c. par bol)",
             etat="—", ref="13_002"),
        dict(nom="Lait de vache entier (facultatif)", g=200, mesure="1 verre « bamboo » (215 ml) pour 4 bols",
             etat="liquide", ref="10_001"),
        dict(nom="Arôme : zeste de citron ou vanille locale ou gingembre", g=5,
             mesure="1 cuillère à café", etat="frais", ref="GINGEMBRE"),
    ],
    poids_total_cuit_g=2150,
    hypothese_rendement="Perte par évaporation d'environ 5 % (2 200 ml d'eau + 200 g de farine = 2 400 g ; "
                        "poids retenu après cuisson 2 150 g, soit une bouillie de densité moyenne). "
                        "Une bouillie plus épaisse (aklui) contient 1,5 à 2 fois plus de farine pour le même volume.",
    etapes=[
        "Délayer la farine de maïs fermenté dans 500 ml d'eau froide (2 bols) en remuant pour éviter les grumeaux.",
        "Porter à ébullition le reste de l'eau (1,5 L) dans une marmite propre.",
        "Verser le mélange froid dans l'eau bouillante en remuant sans arrêt avec la spatule en bois.",
        "Laisser cuire 10 à 15 minutes à feu moyen en remuant régulièrement : la bouillie épaissit et perd son goût de cru.",
        "Retirer du feu. Ajouter l'arôme choisi.",
        "Sucrer bol par bol, à table : 1 cuillère à café rase (5 g) par bol, jamais dans la marmite entière.",
        "Servir tiède. Accompagner d'un aliment protéiné (voir « Mon assiette »).",
    ],
    technique_cuisson="Cuisson à l'eau en dispersion (bouillie), feu moyen, agitation continue pour éviter "
                      "l'attachement au fond et obtenir une texture lisse.",
    conseils=[
        "Si la bouillie attache, baisser le feu et ajouter 100 ml d'eau chaude en remuant.",
        "Sucrer au bol plutôt qu'à la marmite : on divise par trois la quantité de sucre totale sans que personne "
        "ne sente la différence, car le sucre reste en surface et touche la langue en premier.",
        "La veille : mettre le mawè à fermenter dans un récipient couvert, à l'abri des mouches, sans réfrigérateur.",
        "Pour un koko plus nourrissant, remplacer une partie de l'eau par du lait de soja maison non sucré.",
    ],
    adaptations=[
        "Sucre : passer de 3 à 4 cuillères à soupe dans la marmite (36 à 48 g) à 4 cuillères à café (20 g) "
        "pour 4 bols — soit une division par deux à 2,5 des sucres libres.",
        "Ajouter 1 cuillère à soupe de farine de soja ou de poudre d'arachide par bol : les protéines et les "
        "lipides ralentissent la montée de la glycémie sans changer le goût du koko.",
        "Prévoir systématiquement un accompagnement protéiné (œuf, niébé, wagashi, lait) : un bol de koko seul "
        "est un repas presque uniquement glucidique.",
        "Version sans lactose : remplacer le lait par du lait de soja non sucré ou supprimer le lait.",
    ],
    portion_repere=dict(g=540, mesure="1 grand bol (2 bols de 250 ml) ou 2 bols moyens",
        texte="Repère à individualiser. Le Guide alimentaire du Bénin (Levesque et al. 2014) retient 450 g "
              "(2 bols) comme portion de bouillie de céréales non sucrée pour un adulte. Cette portion apporte "
              "environ 50 à 60 g de glucides, soit l'équivalent d'« une portion de céréales » au sens du guide."),
    assiette=dict(
        intro="Un bol de koko seul ne suffit pas : il manque de protéines, de fibres et de micronutriments.",
        feculent="Le koko est lui-même le féculent du repas : ne pas ajouter de pain, de beignet ou de gari. "
                 "540 g de bouillie ≈ 55 g de glucides.",
        legumes="Ajouter 1 fruit ou 1 légume cru (1 tomate, 1/2 concombre) : + 2 g de fibres et de la vitamine C.",
        proteine="Indispensable : 1 œuf bouilli (50 g) OU 100 g de niébé cuit (1/2 bol) OU 50 g de wagashi "
                 "OU 1 verre de lait non sucré (200 ml) OU 100 g de poisson fumé émietté.",
        mg="Le lait entier suffit comme apport en matière grasse ; ne pas ajouter de beurre ni d'huile.",
        precautions="Le matin est le moment le plus à risque d'hyperglycémie après un repas purement glucidique. "
                    "Si vous prenez de l'insuline ou un sulfamide, ne sautez pas l'accompagnement protéiné et "
                    "ne retardez pas le repas.",
        options=["Option très économique : koko + 1/2 bol de niébé cuit de la veille + 1 banane.",
                 "Option pressée : koko + 1 œuf bouilli préparé la veille + 1 orange.",
                 "Option sans frigo : koko + arachides grillées (50 g) + 1 fruit de saison."]),
    associations=["Œuf bouilli", "Niébé cuit", "Wagashi", "Lait ou lait de soja non sucré",
                  "Arachides grillées", "Fruit de saison"],
    precautions=[
        "Insuline ou sulfamides : bol très sucré pris seul, la glycémie peut monter après le repas ; "
        "vérifier pendant la phase d'adaptation.",
        "Koko très liquide rassasie peu : attention au second bol de la matinée.",
        "Bouillie tiède jamais laissée plusieurs heures à l'air libre : fermentation, contamination.",
    ],
    variantes="Bouillie claire (koko) ou épaisse (aklui) ; au maïs blanc ou jaune ; avec lait concentré sucré "
              "(à éviter : double apport de sucre) ; au mil (abokounkoko, non sucrée) ; au riz ou au soja. "
              "La version calculée ici est le koko de maïs fermenté, densité moyenne, 1 cuillère à café de sucre "
              "par bol.",
    image="koko.jpg",
),

# ---------------------------------------------------------------- 2
dict(
    id="bouillie_soja", num=2, categorie="petits_dejeuners", cat_label="Petits-déjeuners",
    nom="Bouillie de soja non sucrée (soja koko)",
    nom_local="Koko soja (fon) · Lait de soja (français local)",
    zone="Sud et centre, surtout urbain ; production artisanale répandue",
    origine="Le soja est cultivé et transformé au Bénin (notamment dans le centre et le nord) ; la bouillie de "
            "soja et le lait de soja sont vendus par des productrices artisanales. Le Guide alimentaire du Bénin "
            "retient une portion de 100 g de bouillie de soja non sucrée (1/2 bol) parmi les aliments protéiques "
            "végétaux.",
    presentation="Épaisse, légèrement beany, très bon marché, la bouillie de soja est l'un des rares petits-déjeuners "
                 "béninois naturellement riches en protéines. Non sucrée, elle tient au corps jusqu'à midi. C'est "
                 "aussi la meilleure réponse au koko sucré : même geste, même bol, même prix, mais une composition "
                 "qui ralentit la glycémie.",
    phrase="250 g de soja sec donnent 6 bols : 62 g de protéines au total, 0 g de sucre ajouté.",
    portions=6, temps_prep=20, temps_cuisson=25, cout=1, difficulte=2, sans_frigo=True,
    ingredients=[
        dict(nom="Graines de soja sèches", g=250, mesure="1 bol et 1/4 (≈ 310 ml)", etat="cru, sec", ref="03_008",
             frac_consomme=0.75,
             frac_note="Le soja est mixé puis filtré : environ 25 % des protéines et des solides restent dans "
                       "l'okara (résidu) qui n'est pas consommé dans cette version. Hypothèse déclarée, non "
                       "mesurée dans cette session ; elle minore d'autant les valeurs affichées."),
        dict(nom="Eau", g=1500, mesure="6 bols (1,5 L)", etat="—", ref="EAU"),
        dict(nom="Sucre (facultatif — la recette de référence n'en met pas)", g=0,
             mesure="0 à 2 cuillères à café par bol selon le goût", etat="—", ref="13_002"),
        dict(nom="Sel", g=1, mesure="1 pincée", etat="—", ref="SEL"),
        dict(nom="Vanille locale ou gingembre frais", g=5, mesure="1 cuillère à café", etat="frais", ref="GINGEMBRE"),
    ],
    poids_total_cuit_g=1500,
    hypothese_rendement="250 g de soja sec + 1,5 L d'eau = 1 750 g avant cuisson ; l'okara retient environ "
                        "150 g d'eau et de solides à la filtration, et 15 minutes de frémissement évaporent "
                        "environ 100 g : 1 500 g de bouillie épaisse consommée, soit 6 bols de 250 ml. "
                        "Les nutriments du soja sont comptés à 75 % (voir la note sur l'ingrédient).",
    etapes=[
        "Trier et laver le soja. Le faire tremper 6 à 8 heures (ou la nuit) dans 3 fois son volume d'eau.",
        "Rincer, retirer les peaux qui flottent (elles donnent de l'amertume).",
        "Mixer le soja avec 1 L d'eau jusqu'à obtenir une purée fine (à défaut : piler au mortier puis délayer).",
        "Filtrer à travers un pagne propre ou une étamine fine. Presser fortement pour extraire le lait.",
        "Verser le lait dans une marmite, ajouter 500 ml d'eau, la pincée de sel et l'arôme.",
        "Chauffer à feu moyen en remuant : le lait de soja monte et déborde facilement. Ne jamais le quitter des yeux.",
        "Cuire 15 à 20 minutes à frémissement pour détruire les facteurs antinutritionnels du soja (trypsine). "
        "Une cuisson insuffisante donne un goût de cru et une mauvaise digestibilité.",
        "Servir chaud, nature. Sucrer au bol uniquement si nécessaire, 1 cuillère à café maximum.",
    ],
    technique_cuisson="Extraction à froid (mixage-filtration) puis cuisson prolongée à frémissement. La cuisson "
                      "complète est ici une exigence sanitaire et nutritionnelle, pas une option.",
    conseils=[
        "L'okara ne se jette pas : il peut entrer dans une sauce, une pâte à beignet ou être séché puis ajouté "
        "au koko de maïs pour l'enrichir en protéines et en fibres.",
        "Sans mixeur : tremper 12 h, piler au mortier, délayer, filtrer deux fois.",
        "Sans réfrigérateur, préparer la quantité du jour uniquement ; la bouillie de soja tourne vite.",
        "Un goût trop « beany » vient d'un trempage trop court ou d'une cuisson insuffisante.",
    ],
    adaptations=[
        "Version enrichie en calcium : ajouter 1 cuillère à café de poudre de coquilles d'œufs lavées et "
        "séchées (pratique décrite en nutrition communautaire) ou servir avec du petit poisson séché à part.",
        "Version enfant/personne dénutrie : ajouter 1 cuillère à café d'huile par bol.",
        "Ne pas sucrer la marmite : c'est l'adaptation principale, elle divise par 10 les sucres libres du "
        "petit-déjeuner.",
    ],
    portion_repere=dict(g=250, mesure="1 bol (250 ml) de bouillie, ou 2 demi-portions dans la journée",
        texte="Le Guide alimentaire du Bénin retient 100 g de bouillie de soja non sucrée comme « 1/2 bol » "
              "dans le groupe des protéines végétales. Pour un petit-déjeuner d'adulte, 250 g (1 bol) est un "
              "repère raisonnable, à ajuster selon le reste du repas."),
    assiette=dict(
        intro="Cette bouillie est déjà un aliment mixte : glucides lents + protéines. Il manque surtout des fibres "
              "et de la vitamine C.",
        feculent="Pas besoin d'ajouter un autre féculent si vous prenez 1 bol entier (≈ 14 g de glucides, "
                 "dont 7 g de fibres). "
                 "Pour un travailleur de force, ajouter 1/2 bol de koko ou 60 g de gari.",
        legumes="1 fruit frais (orange, papaye, mangue) ou 1 tomate crue : la vitamine C améliore l'absorption "
                "du fer non héminique du soja.",
        proteine="La bouillie apporte déjà des protéines végétales. Pour atteindre 15 g de protéines au "
                 "petit-déjeuner, compléter avec 1 œuf ou 30 g de poisson fumé.",
        mg="Ajouter 1 cuillère à café d'huile d'arachide ou 50 g d'avocat si le travail de la journée est physique.",
        precautions="Le soja ne remplace pas un traitement. En cas d'allergie au soja ou de traitement "
                    "thyroïdien, demander l'avis du soignant (les isoflavones du soja peuvent interférer avec "
                    "la lévothyroxine : consommer à distance de la prise).",
        options=["Option travailleur : 1 bol de bouillie de soja + 1/2 bol de koko + 1 œuf + 1 banane.",
                 "Option légère : 1 bol de bouillie de soja + 150 g de papaye.",
                 "Option sans frigo : soja sec trempé la veille, cuisson le matin, consommation immédiate."]),
    associations=["Œuf", "Poisson fumé", "Fruit riche en vitamine C (orange, papaye, goyave)",
                  "Avocat", "Koko de maïs (petite quantité)"],
    precautions=[
        "Cuisson complète obligatoire (15 à 20 min) : le soja insuffisamment cuit est indigeste.",
        "Traitement thyroïdien : espacer le soja de la prise du médicament.",
        "Allergie au soja : contre-indiqué.",
    ],
    variantes="Bouillie épaisse (façon aklui) ou lait de soja liquide ; soja seul ou mélangé au maïs ; "
              "avec ou sans okara. La version calculée est la bouillie épaisse filtrée, non sucrée, 250 g de "
              "soja sec pour 6 bols de 250 ml.",
    image="bouillie_soja.jpg",
),

# ---------------------------------------------------------------- 3
dict(
    id="pate_mais_gombo", num=3, categorie="cereales", cat_label="Plats à base de céréales",
    nom="Pâte de maïs blanche et sauce gombo frais",
    nom_local="Wɔ̀ vɔ́vlɛ́ (pâte blanche, fon) · Févi (gombo, fon)",
    zone="Tout le Bénin — plat quotidien de référence",
    origine="La pâte de maïs non fermentée est le féculent le plus consommé au Sud-Bénin : dans l'enquête "
            "alimentaire ayant servi à construire le Guide alimentaire du Bénin, 486 adultes sur 541 en "
            "consommaient, avec une portion moyenne de 587 g (Levesque et al. 2014). La sauce gombo frais "
            "(févi) l'accompagne plusieurs fois par semaine.",
    presentation="C'est le plat du quotidien : une pâte ferme et lisse, une sauce gluante et parfumée qui "
                 "s'accroche à la boule. Le gombo apporte une viscosité qui ralentit la prise alimentaire et "
                 "améliore la satiété. Le vrai levier n'est pas la recette — elle est déjà simple et peu grasse — "
                 "mais la taille de la boule de pâte dans l'assiette.",
    phrase="Même sauce, moitié de boule : c'est là que tout se joue.",
    portions=4, temps_prep=25, temps_cuisson=40, cout=1, difficulte=2, sans_frigo=False,
    ingredients=[
        dict(nom="Farine de maïs complète (blanche)", g=300, mesure="2 bols (500 ml) ≈ 300 g", etat="cru, sec", ref="T7"),
        dict(nom="Eau pour la pâte", g=800, mesure="3 bols et 1/5 (800 ml)", etat="—", ref="EAU"),
        dict(nom="Gombo frais", g=500, mesure="20 à 25 petits gombos (≈ 2 grandes poignées)", etat="cru, lavé", ref="04_017"),
        dict(nom="Tomates fraîches", g=300, mesure="6 tomates moyennes", etat="crues", ref="04_021"),
        dict(nom="Oignon", g=120, mesure="1 gros oignon ou 2 moyens", etat="cru", ref="04_018"),
        dict(nom="Piment frais", g=8, mesure="1 petit piment", etat="cru", ref="PIMENT"),
        dict(nom="Huile de palme rouge (ou huile d'arachide)", g=20, mesure="1 cuillère à soupe et 1 cuillère à café",
             etat="—", ref="11_004"),
        dict(nom="Poisson frais (maquereau/chinchard) ou poisson fumé", g=170,
             mesure="1 maquereau frais de 250 g (chair ≈ 170 g) ou 40 g de poisson fumé",
             etat="cru, partie comestible", ref="09_003"),
        dict(nom="Afitin (graines de néré fermentées)", g=10, mesure="1 cuillère à soupe rase", etat="sec", ref="06_014"),
        dict(nom="Cube d'assaisonnement (facultatif — la version de référence n'en met pas)", g=0,
             mesure="0 ; un cube de 10 g ajouterait 1 560 mg de sodium à la marmite", etat="—", ref="CUBE"),
        dict(nom="Sel", g=2, mesure="1/2 cuillère à café rase", etat="—", ref="SEL"),
        dict(nom="Eau pour la sauce", g=600, mesure="2 bols et 1/2", etat="—", ref="EAU"),
    ],
    poids_total_cuit_g=1900,
    hypothese_rendement="Pâte : 300 g de farine + 800 ml d'eau donnent environ 1 050 g de pâte (facteur 3,5, "
                        "pâte moyennement ferme). Sauce : 1 180 g d'ingrédients + 600 ml d'eau, réduits à "
                        "environ 850 g. Total servi ≈ 1 900 g, soit 475 g par personne (263 g de pâte + 212 g "
                        "de sauce).",
    etapes=[
        "PRÉPARER LA SAUCE D'ABORD. Laver les tomates, l'oignon et les gombos à l'eau courante.",
        "Couper les gombos en rondelles fines (ou les fendre en deux s'ils sont gros). NE PAS les faire bouillir "
        "à part : le gombo perd son mucilage et une partie de sa vitamine C dans l'eau de cuisson jetée.",
        "Écraser grossièrement les tomates, l'oignon et le piment (mortier ou mixeur).",
        "Faire chauffer l'huile dans la marmite, ajouter la purée tomate-oignon et cuire 8 à 10 minutes à feu "
        "moyen en remuant, jusqu'à ce que l'huile remonte légèrement en surface.",
        "Ajouter le poisson, l'afitin et 600 ml d'eau. Couvrir et cuire 15 minutes.",
        "Ajouter les gombos en rondelles, mélanger, et cuire 8 à 10 minutes seulement, à découvert : la sauce "
        "doit devenir filante. Une cuisson trop longue casse le mucilage.",
        "Goûter et rectifier le sel. La sauce est prête.",
        "PRÉPARER LA PÂTE. Porter 800 ml d'eau à ébullition dans une marmite à fond épais.",
        "Verser la farine en pluie tout en remuant énergiquement avec la spatule en bois, ou délayer la farine "
        "dans un peu d'eau froide puis verser dans l'eau bouillante (méthode sans grumeaux).",
        "Cuire 10 à 12 minutes à feu moyen en remuant et en écrasant la pâte contre les parois : elle doit se "
        "décoller de la marmite et devenir lisse et brillante.",
        "Mouiller la spatule, former les boules et servir aussitôt avec la sauce.",
    ],
    technique_cuisson="Sauce : cuisson en deux temps (réduction de la base tomate, puis ajout tardif du gombo). "
                      "Pâte : empesage à l'eau bouillante puis cuisson par agitation — la gélatinisation complète "
                      "de l'amidon est ce qui donne la texture ferme.",
    conseils=[
        "Le gombo frais se conserve 2 à 3 jours dans un endroit frais et aéré, jamais dans un sac plastique fermé.",
        "Choisir des gombos jeunes et tendres : ils se cassent net quand on les plie.",
        "Pour une sauce plus filante, ajouter 1 cuillère à café de poudre de gombo séché en fin de cuisson.",
        "La pâte se réchauffe mal : préparer la quantité du repas.",
        "L'afitin remplace avantageusement le cube : il apporte du goût, des protéines (36,8 g/100 g) "
        "et pas de sel ajouté.",
    ],
    adaptations=[
        "Portion de pâte : passer de la boule « familiale » (souvent 500 à 600 g) à 250–300 g, en augmentant la "
        "part de sauce et de légumes dans l'assiette. C'est l'adaptation la plus efficace du plat.",
        "Huile : 20 g pour 4 personnes (5 g chacun, 1 cuillère à café) au lieu des 3 à 4 cuillères "
        "à soupe par personne parfois utilisées. Huile de palme rouge conservée : provitamine A "
        "(31 500 µg de bêta-carotène/100 g, FAO 2010) — c'est la quantité qui compte.",
        "Sel : 1/2 cuillère à café rase pour toute la marmite et pas de cube. L'afitin apporte le goût umami "
        "que l'on cherche dans le cube, sans sodium ajouté.",
        "Protéine : le poisson entier donne 15 à 20 g de protéines par personne ; à défaut, 100 g de niébé cuit.",
    ],
    portion_repere=dict(g=475, mesure="1 assiette : 1 boule de pâte moyenne (263 g ≈ 1 bol) + 212 g de sauce (≈ 1 bol de sauce)",
        texte="Repère à individualiser. Le guide béninois retient 185 g de pâte (1 bol) comme « une portion de "
              "céréales » ; les portions réellement consommées au Sud-Bénin atteignent en moyenne 587 g. La "
              "valeur calculée ici (263 g) est un compromis réaliste : elle reste au-dessus du repère officiel "
              "et bien en dessous de la moyenne observée. À ajuster avec votre soignant selon votre traitement, "
              "votre activité et votre poids."),
    assiette=dict(
        intro="Ce plat est déjà un repas complet : féculent + légumes + protéine. L'enjeu est la proportion.",
        feculent="263 g de pâte ≈ 1 bol. Si vous devez réduire les glucides : 185 g (3/4 de bol) et ajouter "
                 "100 g de sauce gombo supplémentaire.",
        legumes="212 g de sauce, dont environ 125 g de gombo et 75 g de tomate-oignon par personne. Viser au "
                "moins 150 g de légumes par repas principal (repère : 400 g de fruits et légumes par jour, OMS).",
        proteine="Environ 40 à 60 g de poisson par personne, soit 15 g de protéines : c'est la portion "
                 "officielle d'une « portion de protéine » au Bénin.",
        mg="1 cuillère à café d'huile par personne. Ne pas rajouter d'huile crue sur la pâte.",
        precautions="Si vous êtes sous insuline : ce plat est riche en amidon gélatinisé, la glycémie peut monter "
                    "vite. Manger la sauce et le poisson AVANT ou AVEC la pâte, jamais la pâte seule. "
                    "En cas de complication rénale, la portion de poisson doit être définie avec votre soignant.",
        options=["Option réduite en glucides : 185 g de pâte + 250 g de sauce gombo + salade de tomates.",
                 "Option végétarienne : remplacer le poisson par 140 g de niébé cuit (1/2 bol) + afitin.",
                 "Option sans frigo : sauce préparée le matin, réchauffée à ébullition le soir ; pâte cuite au "
                 "moment du repas."]),
    associations=["Salade de tomates-oignons", "Avocat", "Eau ou infusion non sucrée",
                  "Fruit en fin de repas (à distance de 2 h si la glycémie est fragile)"],
    precautions=[
        "Sel : ≈ 270 mg de sodium par portion (0,68 g de sel, 14 % du repère OMS de 5 g par jour), "
        "minimum ; 1 cube (10 g) ajouté = +390 mg.",
        "Diabète de type 1, insuline ou sulfamides : amidon rapidement gélatinisé — glycémie 2 h après "
        "le repas pendant l'adaptation des portions.",
        "Néphropathie diabétique : portion de poisson et sel fixés par l'équipe soignante.",
        "Hypertension : supprimer le cube d'assaisonnement.",
    ],
    variantes="Pâte blanche (maïs non fermenté) ou rouge (amiwo, voir fiche 4) ; pâte de mil dans le nord ; "
              "sauce gombo au poisson frais, au poisson fumé, à la viande ou au crabe ; gombo frais ou poudre de "
              "gombo séché. Version calculée : pâte de maïs blanche non fermentée, sauce au poisson frais, "
              "gombo frais non précuit.",
    image="pate_gombo.jpg",
),

# ---------------------------------------------------------------- 4
dict(
    id="amiwo", num=4, categorie="cereales", cat_label="Plats à base de céréales",
    nom="Amiwo — pâte rouge de maïs à l'huile de palme, version allégée",
    nom_local="Amiwɔ̀ (fon) · « pâte rouge »",
    zone="Sud-Bénin (littoral, Ouémé, Plateau) ; plat de cérémonie et de repas de fête",
    origine="L'amiwo est une pâte de maïs cuite dans une base de tomate et d'huile de palme rouge, ce qui lui "
            "donne sa couleur et son goût caractéristiques. Il est traditionnellement servi lors de cérémonies, "
            "de funérailles ou pour honorer un invité, accompagné d'une sauce claire ou de poisson frit. "
            "Il existe une version « amiwo noir » plus riche en huile, et une version de tous les jours plus "
            "légère.",
    presentation="L'amiwo est délicieux et il a sa place dans une alimentation adaptée — à condition de regarder "
                 "où va l'huile. Dans la version traditionnelle, la pâte absorbe une grande quantité d'huile de "
                 "palme : le féculent devient alors très dense en énergie, alors qu'il reste visuellement « une "
                 "boule de pâte ». Cette version conserve la couleur, le parfum et la texture, avec trois fois "
                 "moins de matière grasse et une vraie sauce de légumes à côté.",
    phrase="L'amiwo cache son huile dans la pâte. L'assiette, elle, ne cache rien.",
    portions=4, temps_prep=25, temps_cuisson=35, cout=2, difficulte=2, sans_frigo=False,
    ingredients=[
        dict(nom="Farine de maïs complète", g=300, mesure="2 bols (500 ml) ≈ 300 g", etat="cru, sec", ref="T7"),
        dict(nom="Eau", g=700, mesure="2 bols et 4/5", etat="—", ref="EAU"),
        dict(nom="Huile de palme rouge", g=40, mesure="2 cuillères à soupe et 2 cuillères à café", etat="—", ref="11_004"),
        dict(nom="Tomates fraîches", g=400, mesure="8 tomates moyennes", etat="crues", ref="04_021"),
        dict(nom="Oignon", g=120, mesure="1 gros oignon", etat="cru", ref="04_018"),
        dict(nom="Piment frais", g=6, mesure="1 petit piment", etat="cru", ref="PIMENT"),
        dict(nom="Poisson fumé (ou crevettes séchées)", g=40, mesure="1 petite poignée émiettée", etat="fumé, sec", ref="T4"),
        dict(nom="Cube d'assaisonnement (facultatif — la version de référence n'en met pas)", g=0,
             mesure="0 ; un cube de 10 g ajouterait 1 560 mg de sodium à la marmite", etat="—", ref="CUBE"),
        dict(nom="Sel", g=2, mesure="1/2 cuillère à café rase", etat="—", ref="SEL"),
        dict(nom="Afitin", g=8, mesure="1 cuillère à soupe rase", etat="sec", ref="06_014"),
    ],
    poids_total_cuit_g=1450,
    hypothese_rendement="300 g de farine + 700 ml d'eau + 40 g d'huile + base tomate réduite (≈ 350 g après "
                        "perte d'eau) : environ 1 450 g de pâte rouge, soit 360 g par personne. La base tomate "
                        "est ici intégrée à la pâte (pratique traditionnelle), ce qui diminue l'eau de cuisson.",
    etapes=[
        "Écraser les tomates, l'oignon et le piment. Réduire cette purée à feu moyen 10 minutes, sans huile, "
        "jusqu'à ce qu'elle épaississe.",
        "Ajouter l'huile de palme rouge et cuire encore 5 minutes : l'huile doit colorer la base sans fumer.",
        "Ajouter 700 ml d'eau, l'afitin, le poisson fumé émietté et le sel. Porter à ébullition.",
        "Verser la farine de maïs en pluie en remuant vivement avec la spatule en bois.",
        "Cuire 12 à 15 minutes en remuant et en écrasant contre les parois, jusqu'à ce que la pâte se détache "
        "de la marmite et prenne une couleur rouge orangé homogène.",
        "Couvrir et laisser reposer 5 minutes hors du feu.",
        "Former des boules à la spatule mouillée. Servir avec une sauce claire aux légumes ou du poisson braisé.",
    ],
    technique_cuisson="Empesage dans une base tomate-huile bouillante. L'huile est incorporée au féculent, ce qui "
                      "est la spécificité du plat — et son principal enjeu nutritionnel.",
    conseils=[
        "Ne jamais faire fumer l'huile de palme : au-delà de son point de fumée, elle se dégrade et donne un "
        "goût âcre.",
        "La couleur rouge vient des caroténoïdes de l'huile de palme : une petite quantité suffit à colorer.",
        "Si la pâte est trop ferme, ajouter 50 ml d'eau chaude en remuant.",
        "Préparer l'amiwo en quantité exacte : réchauffé, il durcit.",
    ],
    adaptations=[
        "Huile : 40 g pour 4 personnes (10 g chacun, soit 2 cuillères à café) au lieu de 100 à 150 g dans la "
        "version festive. On conserve le goût et la couleur.",
        "Ne pas faire de l'amiwo le seul élément du repas : il est accompagné ici d'une sauce claire et de "
        "légumes, ce qui augmente le volume de l'assiette sans augmenter les glucides.",
        "Sel : le poisson fumé et le cube apportent déjà du sodium. Si du poisson fumé est utilisé, ne pas "
        "ajouter de sel supplémentaire.",
        "Pour une version plus riche en fibres, remplacer 50 g de farine de maïs par 50 g de farine de soja "
        "ou de poudre d'arachide dégraissée.",
    ],
    portion_repere=dict(g=360, mesure="1 boule moyenne (≈ 1 bol et 1/2) + sauce et légumes à côté",
        texte="Repère à individualiser. L'amiwo étant plus dense en énergie que la pâte blanche à poids égal "
              "(l'huile est dans la pâte), la portion utile est plus petite que celle d'une pâte blanche : "
              "360 g d'amiwo ≈ 1 bol et 1/2. À comparer, à quantité égale, avec 185 g de pâte blanche = "
              "« 1 portion » du guide béninois."),
    assiette=dict(
        intro="L'amiwo contient déjà du féculent ET de la matière grasse. L'assiette doit donc apporter des "
              "légumes et une protéine, mais pas d'huile supplémentaire.",
        feculent="360 g d'amiwo = le féculent du repas. Ne pas ajouter de gari, de pain ou d'igname.",
        legumes="Ajouter au moins 200 g de légumes : sauce claire au poisson, salade tomate-oignon, ou légumes "
                "vapeur. C'est ce qui fait passer l'assiette de « dense » à « équilibrée ».",
        proteine="100 à 150 g de poisson braisé, ou 1 œuf, ou 100 g de niébé cuit : viser 15 à 20 g de protéines.",
        mg="Rien à ajouter : l'huile est déjà dans la pâte. Ne pas servir avec du poisson frit le même jour.",
        precautions="Repas de fête : l'amiwo est souvent servi en grande quantité et accompagné de boissons "
                    "sucrées. Prévoir l'eau ou le bissap peu sucré dès le départ.",
        options=["Option équilibrée : 300 g d'amiwo + 200 g de sauce gombo + 100 g de poisson braisé.",
                 "Option cérémonie : 360 g d'amiwo + sauce claire + salade + 1 fruit, sans boisson sucrée.",
                 "Option économique : 300 g d'amiwo + 140 g de niébé cuit en sauce tomate."]),
    associations=["Sauce claire au poisson", "Poisson braisé", "Salade tomate-oignon-piment",
                  "Légumes vapeur", "Bissap peu sucré", "Eau"],
    precautions=[
        "Sel : ≈ 240 mg de sodium par portion (0,61 g de sel, 12 % du repère OMS de 5 g par jour), "
        "minimum ; 1 cube (10 g) ajouté = +390 mg.",
        "Densité énergétique élevée : risque de surconsommation sans sensation de trop-plein.",
        "Poisson fumé + cube = sodium : prudence en cas d'hypertension ou de néphropathie.",
        "Repas de cérémonie : équilibrer le reste de la journée.",
    ],
    variantes="Amiwo rouge (tomate + huile de palme), amiwo « noir » plus huileux, amiwo au poisson frais, amiwo "
              "de fête servi avec poulet frit. Version calculée : amiwo rouge de tous les jours, 40 g d'huile "
              "pour 4 personnes, poisson fumé.",
    image="amiwo.jpg",
),

# ---------------------------------------------------------------- 5
dict(
    id="akassa_crincrin", num=5, categorie="cereales", cat_label="Plats à base de céréales",
    nom="Akassa et sauce crincrin à l'afitin",
    nom_local="Akasa (fon) · Crincrin / lalo (feuilles de Corchorus olitorius) · Afitin (néré fermenté)",
    zone="Sud et centre du Bénin ; sauce crincrin également très répandue dans le Nord",
    origine="L'akassa est une pâte de maïs fermenté, cuite à la vapeur puis emballée en feuilles ou en sachet ; "
            "elle se conserve plusieurs jours sans réfrigérateur, ce qui en fait un aliment de base pratique. "
            "Dans l'enquête du Guide alimentaire du Bénin, 326 adultes sur 541 en consommaient, avec une "
            "portion moyenne de 345 g. La sauce crincrin (feuilles de Corchorus olitorius) est l'une des sauces "
            "vertes les plus consommées en Afrique de l'Ouest.",
    presentation="L'akassa a un goût acide doux et une texture plus souple que la pâte de maïs. La sauce "
                 "crincrin, elle, est mucilagineuse, très riche en calcium (292 mg/100 g de feuilles crues, "
                 "FAO 2010) et en bêta-carotène. Ensemble, ils forment un repas bon marché, conservable sans "
                 "frigo, et nutritionnellement intéressant à condition de maîtriser l'huile et le cube.",
    phrase="Le crincrin n'a pas besoin de bouillir à part : il a besoin de peu d'eau et de peu de temps.",
    portions=4, temps_prep=30, temps_cuisson=45, cout=1, difficulte=3, sans_frigo=True,
    ingredients=[
        dict(nom="Farine de maïs fermentée (pour akassa) ou akassa prête", g=350,
             mesure="2 bols et 1/3 de farine, ou 1 kg d'akassa prête", etat="cru, sec", ref="T9"),
        dict(nom="Eau pour l'akassa", g=650, mesure="2 bols et 3/5", etat="—", ref="EAU"),
        dict(nom="Feuilles de crincrin fraîches (Corchorus olitorius)", g=400,
             mesure="13 à 14 bols de feuilles lavées et effeuillées (60 g ≈ 2 bols)", etat="crues, lavées", ref="04_004"),
        dict(nom="Tomates fraîches", g=250, mesure="5 tomates moyennes", etat="crues", ref="04_021"),
        dict(nom="Oignon", g=100, mesure="1 oignon moyen", etat="cru", ref="04_018"),
        dict(nom="Huile de palme rouge", g=24, mesure="1 cuillère à soupe et 2 cuillères à café", etat="—", ref="11_004"),
        dict(nom="Afitin (néré fermenté)", g=15, mesure="1 cuillère à soupe et 1/2", etat="sec", ref="06_014"),
        dict(nom="Poisson fumé", g=60, mesure="1 poignée moyenne émiettée", etat="fumé", ref="T4"),
        dict(nom="Cube d'assaisonnement (facultatif — la version de référence n'en met pas)", g=0,
             mesure="0 ; un cube de 10 g ajouterait 1 560 mg de sodium à la marmite", etat="—", ref="CUBE"),
        dict(nom="Sel", g=2, mesure="1/2 cuillère à café rase", etat="—", ref="SEL"),
        dict(nom="Piment", g=6, mesure="1 petit piment", etat="cru", ref="PIMENT"),
        dict(nom="Eau pour la sauce", g=300, mesure="1 bol et 1/5", etat="—", ref="EAU"),
        dict(nom="Potasse (kanwa) — facultatif, 1 pincée", g=1, mesure="1 pincée", etat="—", ref="BICARB"),
    ],
    poids_total_cuit_g=1850,
    hypothese_rendement="Akassa : 350 g de farine fermentée + 650 ml d'eau → ≈ 1 000 g d'akassa cuite vapeur. "
                        "Sauce : ≈ 850 g après réduction. Total 1 850 g, soit 460 g par personne "
                        "(250 g d'akassa + 210 g de sauce).",
    etapes=[
        "AKASSA : délayer la farine de maïs fermentée dans l'eau froide, laisser reposer 10 minutes.",
        "Cuire en remuant comme une pâte épaisse, puis verser dans des feuilles de bananier ramollies ou des "
        "moules, et cuire à la vapeur 25 à 30 minutes. Laisser refroidir : l'akassa raffermit en refroidissant.",
        "CRINCRIN — PRÉPARATION DES FEUILLES : laver les feuilles à grande eau (trois eaux), les effeuiller "
        "(retirer les tiges dures), puis les ciseler finement OU les piler au mortier avec 1 cuillère à soupe "
        "d'eau jusqu'à obtenir une pâte verte. Le pilage libère le mucilage et donne une sauce plus filante.",
        "Ne pas faire bouillir les feuilles à part dans une grande quantité d'eau : la vitamine C (80 mg/100 g "
        "de feuilles crues) et le potassium partiraient dans l'eau jetée.",
        "SAUCE : faire chauffer l'huile, ajouter l'oignon émincé et cuire 3 minutes.",
        "Ajouter les tomates écrasées et le piment, cuire 8 minutes.",
        "Ajouter le poisson fumé, l'afitin et 300 ml d'eau. Couvrir, cuire 10 minutes.",
        "Ajouter le crincrin pilé ou ciselé, bien mélanger. Cuire 8 à 10 minutes à découvert, en remuant : la "
        "sauce devient filante et foncée.",
        "Ajouter la pincée de potasse en fin de cuisson si vous l'utilisez (elle attendrit les feuilles et "
        "augmente la viscosité). Rectifier le sel. Servir avec l'akassa.",
    ],
    technique_cuisson="Akassa : cuisson vapeur après empesage. Crincrin : incorporation directe des feuilles "
                      "crues ciselées ou pilées dans la sauce en fin de cuisson, avec peu d'eau et un temps court "
                      "(8 à 10 minutes). C'est la technique qui préserve le mieux les micronutriments de cette "
                      "feuille, contrairement au blanchiment à grande eau.",
    conseils=[
        "Feuilles trop vieilles ou trop fibreuses : les piler plutôt que les ciseler.",
        "La potasse (kanwa) est riche en sodium et en potassium : l'utiliser avec parcimonie, et jamais en cas "
        "de problème rénal ou d'hypertension.",
        "L'akassa se conserve 3 à 5 jours emballée, à l'abri de la chaleur et des insectes ; la sauce se "
        "conserve 24 h et doit être portée à ébullition avant d'être resservie.",
        "Sans crincrin frais : utiliser de la poudre de crincrin séché (2 cuillères à soupe), délayée dans un "
        "peu d'eau froide avant d'être versée dans la sauce.",
    ],
    adaptations=[
        "Huile : 6 g par personne (24 g pour 4) au lieu de 15 à 20 g souvent observés.",
        "Afitin en quantité généreuse (15 g) pour se passer de cube : c'est l'astuce la plus efficace pour "
        "faire baisser le sodium sans perdre le goût.",
        "Ajouter 100 g de gombo frais à la sauce : plus de volume, plus de fibres, même goût vert.",
        "Portion d'akassa : 250 g par personne plutôt que les 345 g consommés en moyenne.",
    ],
    portion_repere=dict(g=460, mesure="250 g d'akassa (1 bol) + 210 g de sauce (1 bol de sauce)",
        texte="Repère à individualiser. La portion moyenne d'akassa consommée au Sud-Bénin est de 345 g ; le "
              "repère officiel du guide béninois est de 185 g (1 bol). La valeur retenue ici (250 g) se situe "
              "entre les deux, et la sauce fournit le volume et les micronutriments."),
    assiette=dict(
        intro="L'akassa est le féculent ; la sauce crincrin apporte légumes, protéine et matière grasse.",
        feculent="250 g d'akassa ≈ 1 bol. Réduire à 185 g si la glycémie post-prandiale est élevée.",
        legumes="210 g de sauce, dont environ 100 g de crincrin et 60 g de tomate-oignon : excellent apport de "
                "calcium et de provitamine A.",
        proteine="15 g de poisson fumé + 4 g d'afitin par personne ≈ 12 à 15 g de protéines. Compléter avec "
                 "1 œuf ou 70 g de niébé si le repas doit tenir longtemps.",
        mg="1 cuillère et 1/2 à 2 cuillères à café d'huile par personne : ne rien ajouter.",
        precautions="Le poisson fumé est salé : ne pas resaler à table. En cas d'hypertension, rincer le poisson "
                    "fumé à l'eau chaude avant usage.",
        options=["Option sans poisson : crincrin + 140 g de niébé cuit + afitin.",
                 "Option nord-Bénin : akassa de mil + sauce crincrin au lait caillé (wagashi émietté).",
                 "Option emportée : akassa emballée + sauce en bidon fermé, consomée dans les 6 h."]),
    associations=["Œuf bouilli", "Niébé cuit", "Wagashi émietté", "Gombo frais", "Salade de concombre",
                  "Eau ou infusion de gingembre non sucrée"],
    precautions=[
        "Sel : ≈ 290 mg de sodium par portion (0,73 g de sel, 15 % du repère OMS de 5 g par jour), "
        "minimum ; 1 cube (10 g) ajouté = +390 mg.",
        "Pas de potasse en cas d'hypertension, de maladie rénale ou de régime pauvre en potassium.",
        "Poisson fumé : sodium élevé — condiment, pas source principale de protéines.",
        "Akassa fermenté : vérifier l'absence de moisissure avant consommation.",
    ],
    variantes="Akassa de maïs blanc ou rouge, akassa de mil dans le nord ; sauce crincrin au poisson frais, à la "
              "viande, à l'arachide ou au lait caillé ; feuilles pilées ou ciselées ; avec ou sans potasse. "
              "Version calculée : akassa de maïs fermenté, sauce crincrin pilée au poisson fumé et afitin, "
              "24 g d'huile pour 4 personnes.",
    image="akassa_crincrin.jpg",
),

# ---------------------------------------------------------------- 6
dict(
    id="riz_gras_legumes", num=6, categorie="cereales", cat_label="Plats à base de céréales",
    nom="Riz au gras béninois enrichi en légumes",
    nom_local="Riz gras · Riz sauce · « riz au gras de fête »",
    zone="Tout le Bénin, surtout urbain ; plat de rue et de fête",
    origine="Le riz au gras est un plat unique où le riz cuit dans un bouillon tomaté et huilé, avec viande ou "
            "poisson. Dans l'enquête alimentaire du Sud-Bénin, le riz blanc cuit était consommé par 367 adultes "
            "sur 541, avec une portion moyenne de 259 g. Le « riz au gras » vendu dans les gargotes en est la "
            "version la plus riche en huile.",
    presentation="Un plat unique, rapide, apprécié de toute la famille : c'est sa force et son piège. Sa force, "
                 "parce qu'il contient déjà féculent, protéine et sauce. Son piège, parce que l'huile est "
                 "absorbée par le riz et devient invisible, et parce que les légumes y sont souvent symboliques. "
                 "Cette version triple la quantité de légumes et divise l'huile par deux, sans changer le goût.",
    phrase="Le riz boit l'huile. Comptez-la avant, pas après.",
    portions=4, temps_prep=25, temps_cuisson=35, cout=2, difficulte=2, sans_frigo=False,
    ingredients=[
        dict(nom="Riz blanc (étuvé de préférence)", g=400, mesure="2 bols (500 ml) ≈ 400 g", etat="cru", ref="01_037"),
        dict(nom="Eau", g=900, mesure="3 bols et 3/5 (900 ml)", etat="—", ref="EAU"),
        dict(nom="Huile d'arachide ou de palme", g=32, mesure="2 cuillères à soupe et 1 cuillère à café", etat="—", ref="11_003"),
        dict(nom="Poulet (chair sans os) ou bœuf maigre", g=400,
             mesure="4 morceaux de poulet désossés sans peau, ou 4 tranches de bœuf maigre",
             etat="cru, partie comestible", ref="07_003"),
        dict(nom="Tomates fraîches", g=400, mesure="8 tomates moyennes", etat="crues", ref="04_021"),
        dict(nom="Oignon", g=150, mesure="1 gros oignon et 1/2", etat="cru", ref="04_018"),
        dict(nom="Carottes", g=180, mesure="3 carottes moyennes de 200 g (≈ 180 g épluchées)", etat="crues, épluchées",
             ref="04_006"),
        dict(nom="Chou", g=200, mesure="1/4 de petit chou émincé", etat="cru", ref="04_005"),
        dict(nom="Haricots verts ou gombo (selon saison)", g=150, mesure="1 grande poignée", etat="cru", ref="04_017"),
        dict(nom="Poivron/piment doux", g=60, mesure="1 petit", etat="cru", ref="PIMENT"),
        dict(nom="Cube d'assaisonnement (facultatif — la version de référence n'en met pas)", g=0,
             mesure="0 ; un cube de 10 g ajouterait 1 560 mg de sodium à la marmite", etat="—", ref="CUBE"),
        dict(nom="Sel", g=3, mesure="3/4 de cuillère à café rase", etat="—", ref="SEL"),
        dict(nom="Ail", g=10, mesure="2 gousses", etat="cru", ref="AIL"),
    ],
    poids_total_cuit_g=2100,
    hypothese_rendement="400 g de riz cru absorbent environ 2,2 fois leur poids d'eau → ≈ 880 g de riz cuit ; "
                        "légumes et viande perdent de l'eau mais restent dans le plat. Poids total servi estimé "
                        "à 2 100 g, soit 525 g par personne (≈ 2 bols).",
    etapes=[
        "Laver le riz deux ou trois fois à l'eau claire, égoutter.",
        "Écraser les tomates, l'oignon, le poivron et l'ail.",
        "Chauffer l'huile dans la marmite, faire dorer les morceaux de viande 5 minutes.",
        "Ajouter la purée de tomates et cuire 10 minutes à feu moyen jusqu'à réduction.",
        "Ajouter le sel et 900 ml d'eau. Porter à ébullition, couvrir et cuire la viande 15 minutes.",
        "Ajouter les carottes en rondelles et le chou émincé, cuire 5 minutes.",
        "Ajouter le riz et les haricots verts ou le gombo, mélanger pour que le riz soit bien enrobé.",
        "Couvrir hermétiquement et cuire à feu très doux 20 à 25 minutes, sans remuer, jusqu'à absorption "
        "complète de l'eau.",
        "Laisser reposer 5 minutes hors du feu, puis mélanger à la fourchette et servir.",
    ],
    technique_cuisson="Cuisson par absorption en marmite couverte, feu très doux : le riz cuit dans le bouillon "
                      "tomaté, ce qui l'aromatise et absorbe la matière grasse. Les légumes sont ajoutés en "
                      "cours de cuisson, en deux temps, pour rester fermes.",
    conseils=[
        "Le riz étuvé (parboiled) tient mieux la cuisson et a un index glycémique légèrement plus bas que le riz "
        "blanc poli. C'est le meilleur choix disponible au marché béninois.",
        "Ne pas remuer pendant la cuisson : remuer libère l'amidon et colle le riz.",
        "Si le riz est encore dur, ajouter 50 ml d'eau chaude et prolonger 5 minutes à couvert.",
        "Prévoir une grande marmite : les légumes doublent le volume avant cuisson.",
    ],
    adaptations=[
        "Légumes : 610 g de légumes pour 400 g de riz, soit un ratio proche de 1,5/1. Dans la version de "
        "gargote, ce ratio est souvent inférieur à 0,3. C'est l'adaptation la plus importante du plat.",
        "Huile : 8 g par personne (32 g pour 4) au lieu des 20 à 30 g fréquents dans les versions de rue.",
        "Protéine : 100 g de viande par personne, soit environ 20 g de protéines. Retirer la peau du poulet "
        "avant de servir réduit encore les lipides.",
        "Sel : pas de cube dans la version de référence — ail, oignon, tomate et 3/4 de cuillère à café de sel "
        "pour 4 personnes suffisent. C'est la modification la plus efficace pour la tension artérielle.",
    ],
    portion_repere=dict(g=525, mesure="2 bols (500 ml) : 1 bol de riz et 1 bol de légumes-viande mélangés",
        texte="Repère à individualiser. La portion moyenne de riz cuit consommée au Sud-Bénin est de 259 g ; ici, "
              "525 g de plat complet dont environ 220 g de riz cuit, le reste étant constitué de légumes et de "
              "viande. Le volume est supérieur, la charge en glucides comparable à une portion classique de riz."),
    assiette=dict(
        intro="Ce plat est complet : il n'a besoin que d'un complément de fibres fraîches.",
        feculent="Environ 220 g de riz cuit par personne ≈ 1 bol ≈ 60 g de glucides.",
        legumes="Environ 150 g de légumes cuits par personne. Ajouter une crudité (tomate, concombre, carotte "
                "râpée) pour la vitamine C et les fibres non dégradées par la cuisson.",
        proteine="100 g de poulet ou de bœuf ≈ 20 g de protéines : portion suffisante, ne pas ajouter de "
                 "poisson frit.",
        mg="2 cuillères à café d'huile par personne, déjà dans le riz. Aucune huile supplémentaire.",
        precautions="En cas de diabète de type 1 ou d'insuline : le riz est un amidon à digestion rapide ; "
                    "manger les légumes et la viande en premier dans l'assiette améliore la réponse glycémique.",
        options=["Option végétarienne : remplacer la viande par 200 g de niébé cuit et ajouter de l'afitin.",
                 "Option budget serré : 300 g de riz + 800 g de légumes + 2 œufs durs par personne.",
                 "Option emportée : se conserve 6 h dans une boîte fermée, à réchauffer à cœur."]),
    associations=["Salade de tomates-oignons", "Carotte râpée au citron", "Avocat", "Bissap peu sucré", "Eau"],
    precautions=[
        "Sel : ≈ 410 mg de sodium par portion (1,03 g de sel, 21 % du repère OMS de 5 g par jour) ; 1 "
        "cube (10 g) ajouté = +390 mg.",
        "Gargote : demander « moins d'huile, plus de légumes », refuser la seconde portion de riz.",
        "Riz réchauffé conservé à température ambiante : risque microbiologique (Bacillus cereus) — "
        "réfrigérer ou consommer dans les 2 heures.",
    ],
    variantes="Riz au gras au poulet, au bœuf, au poisson ou aux abats ; riz blanc simple accompagné de sauce "
              "à part ; riz jollof de fête ; version de rue très huilée. Version calculée : riz au gras au "
              "poulet, 610 g de légumes pour 400 g de riz, 32 g d'huile.",
    image="riz_gras.jpg",
),

# ---------------------------------------------------------------- 7
dict(
    id="gari_soaki", num=7, categorie="cereales", cat_label="Plats à base de céréales",
    nom="Gari soaki amélioré — gari mouillé au poisson et aux légumes",
    nom_local="Gari soaki · Gari photo · « gari mouillé »",
    zone="Tout le Bénin ; collation et repas rapide très répandu",
    origine="Le gari est une semoule de manioc fermentée, pressée et grillée, qui se conserve longtemps sans "
            "réfrigérateur. Le « gari soaki » (gari mouillé) est préparé en versant de l'eau froide ou tiède sur "
            "le gari, avec du sucre, du lait, de l'arachide ou du poisson. Dans l'enquête du Guide alimentaire "
            "du Bénin, 286 adultes sur 541 en consommaient, avec une portion moyenne de 104 g de gari sec "
            "(soit environ 1/4 de bol).",
    presentation="Le gari soaki est le repas des jours pressés et des petits budgets : aucune cuisson, aucune "
                 "conservation requise. Mais dans sa version sucrée, un bol peut apporter autant de sucres "
                 "libres que deux canettes de soda. Ici, le sucre disparaît et le bol devient un vrai repas : "
                 "poisson, tomate, oignon, citron, un peu d'huile.",
    phrase="Un quart de bol de gari sec pèse 60 g et contient déjà 50 g de glucides.",
    portions=4, temps_prep=15, temps_cuisson=0, cout=1, difficulte=1, sans_frigo=True,
    ingredients=[
        dict(nom="Gari (semoule de manioc fermentée grillée)", g=240, mesure="4 fois 1/4 de bol (60 g chacun)",
             etat="sec", ref="T1"),
        dict(nom="Eau froide ou tiède", g=600, mesure="150 ml par bol", etat="—", ref="EAU"),
        dict(nom="Poisson fumé émietté ou thon au naturel", g=120, mesure="30 g par bol (1 petite poignée)",
             etat="fumé", ref="T4"),
        dict(nom="Tomates fraîches", g=200, mesure="1 tomate moyenne par bol, en dés", etat="crues", ref="04_021"),
        dict(nom="Oignon", g=80, mesure="1/2 oignon par bol, émincé fin", etat="cru", ref="04_018"),
        dict(nom="Huile de palme rouge ou d'arachide", g=20, mesure="1 cuillère à café et 1/2 par bol", etat="—", ref="11_004"),
        dict(nom="Jus de citron", g=40, mesure="1 cuillère à soupe par bol", etat="frais", ref="05_014"),
        dict(nom="Piment frais (facultatif)", g=8, mesure="1 pincée par bol", etat="cru", ref="PIMENT"),
        dict(nom="Sel", g=1, mesure="1 pincée pour l'ensemble", etat="—", ref="SEL"),
    ],
    poids_total_cuit_g=1200,
    hypothese_rendement="Aucune cuisson : le gari absorbe l'eau et gonfle (environ 2 fois son volume). Poids "
                        "total = somme des ingrédients = 1 200 g, soit 300 g par bol.",
    etapes=[
        "Émincer finement l'oignon, couper la tomate en petits dés, émietter le poisson fumé.",
        "Verser 60 g de gari (1/4 de bol) dans chaque bol.",
        "Ajouter 150 ml d'eau froide ou tiède par bol, mélanger et laisser gonfler 3 à 5 minutes.",
        "Garnir avec la tomate, l'oignon, le poisson, le jus de citron, l'huile et le piment.",
        "Mélanger et consommer immédiatement : le gari continue d'absorber l'eau et durcit.",
    ],
    technique_cuisson="Aucune cuisson : réhydratation à froid. C'est ce qui rend le plat possible sans feu, "
                      "sans réfrigérateur et en moins de 15 minutes.",
    conseils=[
        "Choisir un gari fin, bien grillé, sans odeur de moisi ni grumeaux humides.",
        "Rincer le poisson fumé à l'eau chaude avant de l'émietter pour retirer une partie du sel.",
        "Préparer les garnitures à l'avance et assembler au moment de manger.",
        "Le gari se conserve plusieurs mois dans un récipient fermé, à l'abri de l'humidité.",
    ],
    adaptations=[
        "Suppression du sucre : c'est l'adaptation centrale. La version sucrée classique (60 g de gari + 20 g de "
        "sucre + lait sucré) apporte environ 40 g de sucres libres ; cette version en apporte moins de 3 g.",
        "Ajout de légumes crus (tomate, oignon) : + 3 g de fibres et de la vitamine C par bol.",
        "Ajout d'une protéine (poisson) : le bol passe de « collation glucidique » à « repas ».",
        "Huile mesurée à la cuillère à café : 5 g par bol, soit 45 kcal, au lieu d'un filet versé à la bouteille.",
    ],
    portion_repere=dict(g=300, mesure="1 bol (250 ml) garni, dont 60 g de gari sec (1/4 de bol)",
        texte="Repère à individualiser. 60 g de gari sec correspond exactement à la portion de référence du "
              "Guide alimentaire du Bénin (1/4 de bol) et à la portion moyenne réellement consommée (104 g en "
              "moyenne dans l'enquête, tous usages confondus). Ne pas dépasser 2 bols par repas."),
    assiette=dict(
        intro="Ce bol est déjà un repas complet, mais il est dense : le volume est faible pour beaucoup de glucides.",
        feculent="60 g de gari sec ≈ 50 g de glucides : c'est déjà une portion pleine de féculent. Ne pas "
                 "ajouter de pain ni de pâte.",
        legumes="100 g de tomate et oignon crus. Ajouter 1/2 avocat ou une poignée de feuilles de salade si "
                "possible.",
        proteine="30 g de poisson fumé ≈ 12 g de protéines. Compléter avec 1 œuf dur si le repas doit tenir.",
        mg="1 cuillère à café et 1/2 d'huile par bol.",
        precautions="Le gari est très dense : la sensation de satiété arrive tard. Attendre 15 minutes avant "
                    "de décider de reprendre un bol. En cas d'hypoglycémie nocturne sous insuline, ce bol peut "
                    "servir de collation du soir à condition d'être accompagné d'une protéine.",
        options=["Option végétarienne : gari + 100 g de niébé cuit + tomate-oignon + citron.",
                 "Option enfant : gari + lait non sucré + 1/2 banane écrasée.",
                 "Option voyage : gari sec en sachet + tomate + poisson fumé, assemblage sur place."]),
    associations=["Œuf dur", "Niébé cuit", "Avocat", "Lait non sucré", "Fruit de saison", "Eau"],
    precautions=[
        "Sel : ≈ 100 mg de sodium par portion (0,26 g de sel, 5 % du repère OMS), minimum ; 1 cube (10 "
        "g) = +390 mg.",
        "Gari mal conservé : moisissures, aflatoxines — petite quantité, lieu propre, sentir avant "
        "usage.",
        "Poisson fumé : sodium élevé, à rincer.",
        "Version sucrée au lait concentré = dessert occasionnel, pas un repas.",
    ],
    variantes="Gari soaki sucré au lait, gari photo (avec arachides et poisson), gari au soja, gari sec « à la "
              "poignée » en collation. Version calculée : gari mouillé salé, garni poisson-tomate-oignon-citron, "
              "sans sucre.",
    image="gari_soaki.jpg",
),

# ---------------------------------------------------------------- 8
dict(
    id="ablo", num=8, categorie="cereales", cat_label="Plats à base de céréales",
    nom="Ablo — gâteau vapeur de riz et de maïs, peu sucré",
    nom_local="Ablo (fon, sud-Bénin) · « gâteau de riz-maïs »",
    zone="Sud-Bénin (Ouidah, Grand-Popo, Abomey-Calavi, Cotonou)",
    origine="L'ablo est un gâteau vapeur à base de riz et de maïs fermentés, légèrement sucré, vendu le matin "
            "et l'après-midi, souvent emballé dans des feuilles ou des sachets. Il se mange nature, avec du "
            "poisson frit, du piment ou une sauce. Il fait partie des préparations fermentées du sud-Bénin "
            "décrites dans la littérature (riz et maïs trempés, fermentés, sucrés puis cuits à la vapeur).",
    presentation="Moelleux, parfumé, légèrement acide, l'ablo est un aliment de rue apprécié et bon marché. "
                 "Son profil est proche de celui du pain sucré : beaucoup d'amidon, un peu de sucre, très peu "
                 "de protéines et de fibres. La bonne nouvelle : il se mange en portions comptables, il cuit à "
                 "la vapeur et sa recette peut être corrigée sans changer son identité.",
    phrase="Un ablo se compte, une boule de pâte se pèse : avantage à l'ablo.",
    portions=8, temps_prep=30, temps_cuisson=40, cout=1, difficulte=3, sans_frigo=True,
    ingredients=[
        dict(nom="Riz blanc", g=250, mesure="1 bol et 1/4 (≈ 310 ml)", etat="cru", ref="01_037"),
        dict(nom="Farine de maïs complète", g=150, mesure="1 bol (250 ml) ≈ 150 g", etat="cru, sec", ref="T7"),
        dict(nom="Sucre", g=40, mesure="3 cuillères à soupe et 1/3 rases", etat="—", ref="13_002"),
        dict(nom="Levure de boulanger ou reste de pâte fermentée", g=8, mesure="1 cuillère à soupe", etat="—", ref="BICARB"),
        dict(nom="Eau", g=900, mesure="3 bols et 3/5", etat="—", ref="EAU"),
        dict(nom="Sel", g=2, mesure="1/2 cuillère à café rase", etat="—", ref="SEL"),
    ],
    poids_total_cuit_g=1250,
    hypothese_rendement="400 g de céréales sèches + 900 ml d'eau + 40 g de sucre, cuits à la vapeur avec perte "
                        "d'eau partielle : environ 1 250 g d'ablo, soit 8 portions de 155 g. La cuisson vapeur "
                        "préserve l'humidité, contrairement à la friture.",
    etapes=[
        "Laver le riz, le faire tremper 4 à 6 heures (ou la nuit), égoutter.",
        "Mixer ou piler le riz trempé avec 300 ml d'eau jusqu'à obtenir une pâte fine.",
        "Mélanger cette pâte avec la farine de maïs, le reste d'eau et le sucre. Bien homogénéiser.",
        "Couvrir et laisser fermenter 6 à 12 heures à température ambiante (le mélange doit buller légèrement "
        "et sentir l'acide).",
        "Ajouter le sel, remuer.",
        "Verser dans des moules huilés très légèrement, des ramequins ou des feuilles de bananier, aux 2/3 de "
        "la hauteur.",
        "Cuire à la vapeur 30 à 40 minutes : l'ablo est cuit quand une lame ressort propre.",
        "Laisser tiédir avant de démouler. Conserver emballé, à consommer dans les 24 heures.",
    ],
    technique_cuisson="Fermentation lactique et alcoolique naturelle, puis cuisson à la vapeur douce. La vapeur "
                      "évite tout ajout de matière grasse et préserve l'humidité du gâteau.",
    conseils=[
        "La fermentation est la clé du goût : ne pas la raccourcir sous 6 heures.",
        "Sans mixeur : utiliser de la farine de riz du commerce, ou piler longuement le riz trempé.",
        "Pour des portions régulières, utiliser des moules identiques : compter les ablos devient alors facile.",
        "L'ablo se réchauffe 5 minutes à la vapeur, jamais à la poêle.",
    ],
    adaptations=[
        "Sucre : 40 g pour 8 ablos, soit 5 g (1 cuillère à café) par ablo, contre 15 à 25 g par ablo dans "
        "certaines versions de rue. Le goût sucré est maintenu par la fermentation.",
        "Enrichissement : remplacer 50 g de farine de maïs par 50 g de farine de soja pour doubler presque les "
        "protéines sans changer la texture.",
        "Accompagnement obligatoire : l'ablo seul est un aliment presque exclusivement glucidique ; le servir "
        "avec du poisson ou une sauce.",
    ],
    portion_repere=dict(g=155, mesure="1 ablo moyen (moule de 8 cm de diamètre)",
        texte="Repère à individualiser : 1 à 2 ablos selon le reste du repas. Un ablo de 155 g apporte environ "
              "50 g de glucides, soit l'équivalent d'« une portion de céréales » au sens du Guide alimentaire "
              "du Bénin."),
    assiette=dict(
        intro="L'ablo est un féculent presque pur : l'assiette doit apporter protéine, légumes et un peu de gras.",
        feculent="1 à 2 ablos (155 à 310 g). Ne pas ajouter de pain, de gari ou de pâte.",
        legumes="Au moins 150 g de légumes : sauce gombo, sauce crincrin, salade tomate-oignon ou légumes vapeur.",
        proteine="100 à 150 g de poisson braisé ou frit (égoutté), ou 2 œufs, ou 140 g de niébé cuit.",
        mg="1 cuillère à café d'huile dans la sauce ; ne pas frire l'ablo lui-même.",
        precautions="Aliment de rue : choisir un vendeur propre, un ablo cuit du jour, et éviter les ablos "
                    "restés exposés à la chaleur. Pour les personnes sous insuline, l'ablo consommé seul en "
                    "collation peut provoquer une montée glycémique rapide : l'associer à une protéine.",
        options=["Option repas complet : 1 ablo + 150 g de sauce gombo + 100 g de poisson braisé.",
                 "Option petit-déjeuner : 1 ablo + 1 œuf bouilli + 1 orange.",
                 "Option collation : 1/2 ablo + 20 g d'arachides grillées."]),
    associations=["Poisson braisé", "Sauce gombo", "Sauce tomate-piment", "Œuf", "Salade", "Bissap peu sucré"],
    precautions=[
        "Sel : ≈ 380 mg de sodium par portion (0,97 g de sel, 19 % du repère OMS) ; 1 cube (10 g) = "
        "+390 mg.",
        "Fermentation à température ambiante : récipients propres, durée respectée ; jeter toute "
        "préparation à odeur ou couleur anormale.",
        "Diabète gestationnel : limiter l'ablo sucré ; préférer la version au soja + protéine.",
    ],
    variantes="Ablo sucré de rue, ablo salé servi avec sauce, ablo au riz seul, ablo au maïs seul, ablo frit. "
              "Version calculée : ablo vapeur riz-maïs, 5 g de sucre par portion.",
    image="ablo.jpg",
),

# ---------------------------------------------------------------- 9
dict(
    id="igname_bouillie_sauce_oeuf", num=9, categorie="tubercules", cat_label="Plats à base de tubercules",
    nom="Igname bouillie et sauce tomate à l'œuf",
    nom_local="Djoungbé / igname bouillie (fon) · « igname à la sauce »",
    zone="Tout le Bénin ; plat quotidien et petit-déjeuner du dimanche",
    origine="L'igname est le tubercule de référence du Bénin et un marqueur culturel fort (fêtes de l'igname "
            "nouvelle dans le centre et le nord). Bouillie, elle accompagne une sauce tomate, une sauce aux "
            "feuilles ou du poisson. Le Guide alimentaire du Bénin retient 185 à 200 g d'igname cuite comme "
            "une portion (1 bol).",
    presentation="Le même tubercule peut devenir un aliment à densité énergétique modérée (bouilli) ou très "
                 "élevée (frit en djoungbé à l'huile). Cette fiche montre la différence : igname bouillie, "
                 "sauce tomate peu huilée, œuf pour la protéine. Un repas complet pour moins de 500 F CFA.",
    phrase="Bouillie, l'igname pèse 101 kcal pour 100 g. Frite, elle double facilement.",
    portions=4, temps_prep=20, temps_cuisson=35, cout=1, difficulte=1, sans_frigo=False,
    ingredients=[
        dict(nom="Igname (tubercule)", g=810, mesure="1 grosse tranche d'igname (1 kg brut, ≈ 810 g épluchée)",
             etat="crue, épluchée", ref="02_019"),
        dict(nom="Eau de cuisson", g=1500, mesure="6 bols", etat="—", ref="EAU"),
        dict(nom="Tomates fraîches", g=400, mesure="8 tomates moyennes", etat="crues", ref="04_021"),
        dict(nom="Oignon", g=120, mesure="1 gros oignon", etat="cru", ref="04_018"),
        dict(nom="Œufs", g=200, mesure="4 œufs moyens (50 g chacun)", etat="crus", ref="08_001"),
        dict(nom="Huile de palme rouge ou d'arachide", g=20, mesure="1 cuillère à soupe et 1 cuillère à café",
             etat="—", ref="11_004"),
        dict(nom="Piment frais", g=6, mesure="1 petit piment", etat="cru", ref="PIMENT"),
        dict(nom="Cube d'assaisonnement (facultatif — la version de référence n'en met pas)", g=0,
             mesure="0 ; un cube de 10 g ajouterait 1 560 mg de sodium à la marmite", etat="—", ref="CUBE"),
        dict(nom="Sel", g=2, mesure="1/2 cuillère à café rase", etat="—", ref="SEL"),
    ],
    poids_total_cuit_g=1750,
    eau_egouttee_g=1500,
    hypothese_rendement="810 g d'igname épluchée bouillie → environ 850 g cuite (légère absorption d'eau) ; les "
                        "1 500 g d'eau de cuisson sont égouttés et ne font pas partie du poids servi. Sauce "
                        "tomate réduite à ≈ 700 g ; œufs pochés 200 g. Total servi ≈ 1 750 g, soit 438 g par "
                        "personne. Aucune entrée « igname bouillie » n'existe dans la table FAO/INFOODS 2010 : "
                        "la composition de l'igname crue est appliquée, ce qui surestime légèrement l'énergie et "
                        "les minéraux passés dans l'eau de cuisson (biais déclaré, non chiffré).",
    etapes=[
        "Éplucher l'igname, la laver, la couper en tranches épaisses (2 à 3 cm).",
        "Cuire à l'eau bouillante salée 20 à 25 minutes : l'igname est cuite quand la pointe du couteau entre "
        "sans résistance. Égoutter.",
        "Pendant ce temps, écraser les tomates, l'oignon et le piment.",
        "Chauffer l'huile, verser la purée, ajouter le sel, cuire 12 à 15 minutes à feu moyen en "
        "remuant jusqu'à épaississement.",
        "Casser les œufs directement dans la sauce bouillante, un par un, en les espaçant. Couvrir et cuire "
        "6 à 8 minutes selon la cuisson du jaune désirée. Ne pas remuer.",
        "Servir l'igname bouillie nappée de sauce et d'un œuf.",
    ],
    technique_cuisson="Igname : cuisson à l'eau bouillante (aucune matière grasse absorbée). Sauce : réduction "
                      "de la base tomate puis pochage des œufs dans la sauce — technique qui évite l'omelette frite.",
    conseils=[
        "Choisir une igname ferme, sans taches noires ni odeur de fermentation.",
        "Ne pas trop cuire l'igname : elle se délite et devient difficile à portionner.",
        "L'eau de cuisson de l'igname peut servir de base à une soupe de légumes (elle contient une partie des "
        "minéraux passés dans l'eau).",
        "Pour un plat plus complet, ajouter des feuilles (gboma ou crincrin) dans la sauce 5 minutes avant la fin.",
    ],
    adaptations=[
        "Cuisson à l'eau plutôt qu'à l'huile : c'est l'adaptation principale, elle économise 10 à 15 g d'huile "
        "par personne, soit 90 à 135 kcal.",
        "Œuf poché dans la sauce plutôt qu'en omelette frite : la protéine est identique, la matière grasse "
        "est celle de la sauce.",
        "Huile de palme rouge conservée en petite quantité pour l'apport en provitamine A.",
        "Ajouter des légumes-feuilles à la sauce pour augmenter le volume et les fibres sans augmenter les "
        "glucides.",
    ],
    portion_repere=dict(g=438, mesure="1 assiette : 212 g d'igname cuite (1 bol) + 175 g de sauce + 1 œuf",
        texte="Repère à individualiser : 185 à 200 g d'igname cuite correspondent à la portion officielle du "
              "Guide alimentaire du Bénin (1 bol). La valeur de 210 g retenue ici est légèrement supérieure, "
              "compensée par l'absence de matière grasse de cuisson."),
    assiette=dict(
        intro="Féculent, légume et protéine sont déjà réunis dans l'assiette : c'est un plat unique équilibré.",
        feculent="210 g d'igname bouillie ≈ 1 bol ≈ 55 g de glucides.",
        legumes="Environ 175 g de sauce tomate-oignon. Ajouter une crudité ou 100 g de feuilles pour atteindre "
                "200 g de légumes.",
        proteine="1 œuf (6 g de protéines) + la sauce : compléter avec 50 g de poisson fumé ou 70 g de niébé "
                 "si l'activité de la journée est importante.",
        mg="1 cuillère et 1/2 à 2 cuillères à café d'huile par personne.",
        precautions="L'igname bouillie refroidie contient de l'amidon rétrogradé, légèrement moins hyperglycémiant "
                    "que l'igname très chaude : un plat tiède est un bon compromis. En cas de traitement par "
                    "insuline, compter l'igname comme féculent principal et ne pas cumuler avec du pain.",
        options=["Option végétale : sauce tomate aux feuilles + 140 g de niébé à la place de l'œuf.",
                 "Option festive : igname bouillie + sauce claire au poisson frais.",
                 "Option budget minimal : igname + sauce tomate-oignon-piment + afitin."]),
    associations=["Sauce aux feuilles (gboma, crincrin)", "Poisson fumé", "Avocat", "Salade", "Fruit de saison"],
    precautions=[
        "Sel : ≈ 290 mg de sodium par portion (0,74 g de sel, 15 % du repère OMS de 5 g par jour) ; 1 "
        "cube (10 g) ajouté = +390 mg.",
        "Ne pas cumuler igname et autre féculent dans le même repas.",
        "Igname frite : près du double d'énergie à même poids — occasionnelle.",
        "« L'œuf donne le diabète » : idée reçue sans fondement scientifique.",
    ],
    variantes="Igname bouillie, igname frite, igname pilée (voir fiche 10), igname à la sauce aux feuilles, "
              "igname au poisson. Version calculée : igname bouillie à l'eau, sauce tomate à l'œuf poché, "
              "20 g d'huile pour 4 personnes.",
    image="igname_sauce_oeuf.jpg",
),

# ---------------------------------------------------------------- 10
dict(
    id="foufou_igname_sauce_graine", num=10, categorie="tubercules", cat_label="Plats à base de tubercules",
    nom="Foufou d'igname (télibo) et sauce graine légère",
    nom_local="Télibo / foufou d'igname (fon) · Sauce graine (noix de palme)",
    zone="Centre et nord du Bénin ; plat de fête et du dimanche",
    origine="L'igname pilée est un plat de célébration : elle demande du travail au mortier et marque les "
            "grandes occasions. Dans l'enquête du Guide alimentaire du Bénin, la pâte d'igname (télibo) était "
            "consommée avec une portion moyenne de 365 g. La sauce graine, obtenue à partir d'amandes de palme "
            "bouillies puis pilées et tamisées, est l'une des sauces les plus riches de la cuisine ouest-africaine.",
    presentation="Ce plat est emblématique : il est riche, il est festif, il est attendu. L'objectif n'est pas "
                 "de le supprimer, mais de le rendre possible plus souvent. Deux leviers : la taille de la boule "
                 "d'igname et la concentration de la sauce graine, en augmentant la part de légumes et de "
                 "protéine maigre dans la sauce.",
    phrase="La sauce graine se goûte, elle ne se boit pas : deux louches suffisent.",
    portions=4, temps_prep=40, temps_cuisson=60, cout=2, difficulte=3, sans_frigo=False,
    ingredients=[
        dict(nom="Igname (tubercule)", g=970, mesure="1,2 kg brut (≈ 970 g épluchée)", etat="crue, épluchée", ref="02_019"),
        dict(nom="Amandes de palme (noix de palme) ou crème de noix de palme", g=250,
             mesure="1 bol d'amandes (≈ 250 g) ou 400 ml de crème prête", etat="crues", ref="06_017"),
        dict(nom="Poisson frais ou viande maigre", g=400, mesure="4 morceaux", etat="cru", ref="09_006"),
        dict(nom="Tomates fraîches", g=300, mesure="6 tomates moyennes", etat="crues", ref="04_021"),
        dict(nom="Oignon", g=120, mesure="1 gros oignon", etat="cru", ref="04_018"),
        dict(nom="Gombo (pour lier sans épaissir par la graisse)", g=150, mesure="8 petits gombos", etat="cru", ref="04_017"),
        dict(nom="Feuilles vertes (gboma ou crincrin)", g=150, mesure="5 bols de feuilles (≈ 150 g)", etat="crues", ref="T5"),
        dict(nom="Piment", g=8, mesure="1 petit piment", etat="cru", ref="PIMENT"),
        dict(nom="Cube d'assaisonnement (facultatif — la version de référence n'en met pas)", g=0,
             mesure="0 ; un cube de 10 g ajouterait 1 560 mg de sodium à la marmite", etat="—", ref="CUBE"),
        dict(nom="Sel", g=2, mesure="1/2 cuillère à café rase", etat="—", ref="SEL"),
        dict(nom="Eau", g=1200, mesure="5 bols", etat="—", ref="EAU"),
    ],
    poids_total_cuit_g=2350,
    eau_egouttee_g=800,
    hypothese_rendement="Igname pilée : 970 g épluchée bouillie puis pilée → ≈ 1 050 g de foufou (263 g par "
                        "personne). Sauce graine : amandes de palme bouillies, pilées, tamisées → ≈ 600 g de "
                        "crème ; avec poisson, légumes et eau, ≈ 1 300 g de sauce (325 g par personne).",
    etapes=[
        "Éplucher et couper l'igname, la cuire à l'eau bouillante 25 à 30 minutes jusqu'à tendreté complète.",
        "Égoutter, piler au mortier chaud en ajoutant de temps en temps un peu d'eau de cuisson jusqu'à obtenir "
        "une pâte lisse et élastique. Former des boules de 250 à 270 g (utiliser une balance la première fois, "
        "puis un bol de 250 ml comme repère).",
        "SAUCE GRAINE : laver les amandes de palme, les cuire à l'eau 30 à 40 minutes jusqu'à ce qu'elles "
        "s'écrasent entre les doigts.",
        "Les piler au mortier (ou les mixer), puis tamiser avec un peu d'eau de cuisson pour extraire la crème "
        "rouge épaisse. Répéter le tamisage une fois.",
        "Dans une marmite, cuire le poisson avec les tomates et l'oignon écrasés, 500 ml d'eau et le sel "
        "pendant 15 minutes.",
        "Verser la crème de palme, mélanger, cuire 20 à 25 minutes à feu moyen sans couvrir complètement, en "
        "remuant de temps en temps pour éviter que la sauce attache.",
        "Ajouter le gombo coupé et les feuilles vertes, cuire 8 minutes de plus.",
        "Servir la boule de foufou avec deux louches de sauce (≈ 325 g), en veillant à ce que chaque assiette "
        "reçoive du poisson et des légumes.",
    ],
    technique_cuisson="Igname : cuisson à l'eau puis pilage à chaud (la chaleur et le travail mécanique donnent "
                      "la texture élastique). Sauce : extraction aqueuse de la matière grasse des amandes de "
                      "palme par cuisson-pilage-tamisage, puis émulsion chaude prolongée.",
    conseils=[
        "Le pilage de l'igname est plus facile quand l'igname est très chaude : travailler vite, par petites "
        "quantités.",
        "Sans mortier : utiliser un mixeur robuste ou un moulin, puis travailler la pâte à la main mouillée.",
        "La sauce graine attache facilement au fond : remuer avec une spatule en bois toutes les 3 à 4 minutes.",
        "Prévoir la sauce en avance : elle est meilleure réchauffée le lendemain (à faire bouillir complètement).",
    ],
    adaptations=[
        "Concentration de la sauce : 250 g d'amandes de palme pour 4 personnes, soit environ 60 g d'amandes par "
        "personne. La sauce reste goûteuse mais moins épaisse ; le gombo et les feuilles apportent du corps sans "
        "gras.",
        "Boule d'igname : 263 g au lieu des 365 g consommés en moyenne.",
        "Augmenter les légumes dans la sauce (300 g de gombo + feuilles) : le volume de sauce reste généreux "
        "dans l'assiette.",
        "Protéine maigre : poisson frais à chair blanche plutôt que viande grasse.",
    ],
    portion_repere=dict(g=590, mesure="1 boule de foufou de 263 g (≈ 1 bol) + 325 g de sauce (2 louches)",
        texte="Repère à individualiser, à réserver aux jours d'activité ou aux occasions. Le guide béninois "
              "retient 175 g de pâte d'igname (1 bol) comme portion ; les portions réellement consommées "
              "atteignent 365 g. La valeur calculée ici est un compromis ; en cas de diabète déséquilibré, "
              "descendre à 175–200 g de foufou et doubler la part de légumes dans la sauce."),
    assiette=dict(
        intro="C'est un repas complet et dense. L'équilibre se joue dans le ratio boule/sauce.",
        feculent="263 g de foufou ≈ 1 bol. Ne pas cumuler avec un autre féculent dans la journée.",
        legumes="Environ 100 g de légumes dans la sauce (gombo + feuilles) + tomate-oignon. Ajouter une salade "
                "ou un légume vapeur à côté pour atteindre 200 g.",
        proteine="100 g de poisson par personne ≈ 19 g de protéines.",
        mg="La sauce graine apporte déjà beaucoup de lipides (amandes de palme ≈ 47 % de lipides) : ne rien "
           "ajouter, et éviter un second plat gras dans la même journée.",
        precautions="Repas très riche en lipides et en énergie : à placer de préférence au déjeuner d'un jour "
                    "d'activité, et à compenser par un dîner léger (soupe de légumes + protéine). Les personnes "
                    "sous insuline doivent anticiper la montée glycémique tardive liée au gras.",
        options=["Option allégée : 175 g de foufou + 350 g de sauce graine riche en légumes + poisson.",
                 "Option fête : version calculée ici, avec salade d'accompagnement et eau.",
                 "Option lendemain : reste de sauce graine + 150 g de riz complet ou d'igname bouillie."]),
    associations=["Salade tomate-oignon", "Légumes vapeur", "Avocat (en petite quantité, le repas est déjà gras)",
                  "Eau", "Infusion de gingembre non sucrée"],
    precautions=[
        "Sel : ≈ 280 mg de sodium par portion (0,71 g de sel, 14 % du repère OMS de 5 g par jour), "
        "minimum ; 1 cube (10 g) ajouté = +390 mg.",
        "Amandes de palme riches en acides gras saturés : plat non quotidien.",
        "Hyperlipidémie, maladie cardiovasculaire : moins de crème de palme, plus de légumes.",
        "Néphropathie : portion de poisson et sel avec le soignant.",
    ],
    variantes="Foufou d'igname, d'igname et de manioc, de plantain ; sauce graine au poisson, à la viande, au "
              "crabe ; sauce plus ou moins épaisse selon la quantité d'amandes. Version calculée : foufou "
              "d'igname pure, sauce graine au poisson frais avec gombo et feuilles, 250 g d'amandes pour 4.",
    image="foufou_sauce_graine.jpg",
),
]
