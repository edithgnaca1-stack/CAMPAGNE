# -*- coding: utf-8 -*-
"""Recettes 21 à 30 — MON ASSIETTE, MON DIABÈTE (contenu validé, ÉTAPE 4).
Les fiches 27 à 30 sont des « petites fiches » (collations, dessert, boisson) :
mêmes 18 champs obligatoires, format plus court."""

RECETTES_3 = [

# ---------------------------------------------------------------- 21
dict(
    id="sauce_claire_poisson", num=21, categorie="poissons", cat_label="Plats à base de poisson",
    nom="Sauce claire au poisson frais",
    nom_local="Sauce claire · « sauce à l'eau » · Azi tɔ́ (fon)",
    zone="Sud-Bénin, littoral et zones de pêche ; répandue dans tout le pays",
    origine="La sauce claire est une sauce tomate-oignon non épaissie, sans oléagineux ni feuilles, dans "
            "laquelle cuit du poisson frais. C'est la sauce « légère » de référence de la cuisine béninoise, "
            "servie avec la pâte, l'akassa, le riz ou l'igname. La table FAO/INFOODS 2010 donne pour la perche "
            "blanche crue : 87 kcal et 19,4 g de protéines pour 100 g ; pour le barracuda : 81 kcal et 18,3 g "
            "de protéines.",
    presentation="C'est la sauce à connaître par cœur : elle se fait en 25 minutes, avec ce qu'il y a au "
                 "marché, pour presque rien, et elle est naturellement adaptée au diabète — peu de lipides, "
                 "peu de glucides, beaucoup de goût. Elle sert aussi de solution de repli les jours où un autre "
                 "plat du repas était trop riche.",
    phrase="La sauce claire est le plat de secours intelligent : toujours possible, jamais lourd.",
    portions=4, temps_prep=20, temps_cuisson=30, cout=2, difficulte=1, sans_frigo=False,
    ingredients=[
        dict(nom="Poisson frais à chair ferme (perche, capitaine, barracuda, tilapia)", g=390,
             mesure="2 poissons de 600 g (chair ≈ 390 g)", etat="cru, partie comestible", ref="09_006"),
        dict(nom="Tomates fraîches", g=400, mesure="8 tomates moyennes", etat="crues", ref="04_021"),
        dict(nom="Oignon", g=150, mesure="1 gros oignon et 1/2", etat="cru", ref="04_018"),
        dict(nom="Piment frais", g=10, mesure="1 piment", etat="cru", ref="PIMENT"),
        dict(nom="Ail", g=10, mesure="2 gousses", etat="cru", ref="AIL"),
        dict(nom="Huile de palme rouge ou d'arachide", g=16, mesure="1 cuillère à soupe rase", etat="—", ref="11_004"),
        dict(nom="Afitin", g=10, mesure="1 cuillère à soupe rase", etat="sec", ref="06_014"),
        dict(nom="Jus de citron", g=20, mesure="1 cuillère à soupe et 1/2", etat="frais", ref="05_014"),
        dict(nom="Sel", g=3, mesure="3/4 de cuillère à café rase", etat="—", ref="SEL"),
        dict(nom="Eau", g=700, mesure="2 bols et 4/5", etat="—", ref="EAU"),
    ],
    poids_total_cuit_g=1400,
    hypothese_rendement="Sauce non épaissie : 700 ml d'eau + ≈ 1 180 g d'ingrédients, réduits d'environ 25 % → "
                        "≈ 1 400 g, soit 350 g par personne (dont ≈ 100 g de chair de poisson).",
    etapes=[
        "Écailler, vider, laver et couper le poisson en tronçons. Le frotter avec le jus de citron et une pincée "
        "de sel, laisser reposer 10 minutes.",
        "Écraser les tomates, l'oignon, l'ail et le piment.",
        "Chauffer l'huile à feu moyen, verser la purée, cuire 10 à 12 minutes en remuant jusqu'à réduction.",
        "Ajouter l'afitin, le sel et 700 ml d'eau. Porter à ébullition.",
        "Plonger les morceaux de poisson, couvrir partiellement et cuire 15 à 18 minutes à frémissement "
        "(une ébullition forte casse le poisson).",
        "Ne pas remuer : soulever la marmite pour mélanger, ou retourner délicatement les morceaux une fois.",
        "Goûter, rectifier le sel et le piment, servir avec le féculent choisi.",
    ],
    technique_cuisson="Sauce aqueuse non liée, cuisson par pochage du poisson dans un bouillon tomaté réduit. "
                      "Feu doux et agitation minimale pour préserver la chair.",
    conseils=[
        "Choisir un poisson à chair ferme : il tient mieux la cuisson.",
        "La sauce claire se bonifie en reposant 15 minutes hors du feu.",
        "Sans poisson frais, utiliser du poisson surgelé décongelé au réfrigérateur, jamais à température ambiante.",
        "Ajouter 2 gombos entiers en fin de cuisson donne un léger liant sans changer le caractère « clair ».",
    ],
    adaptations=[
        "Huile : 4 g par personne (16 g pour 4), contre 10 à 20 g dans de nombreuses versions.",
        "Aucun cube : afitin + ail + oignon + citron apportent le goût ; le sodium de la portion reste à "
        "environ 360 mg (0,9 g de sel, 18 % du repère quotidien de l'OMS).",
        "Le poisson est la seule protéine : ne pas ajouter de viande ni de poisson fumé le même jour.",
        "Pour augmenter le volume sans énergie : ajouter 200 g de légumes (gombo, carotte, chou) à la sauce.",
    ],
    portion_repere=dict(g=350, mesure="1 bol et 2/5 de sauce (350 g) avec un morceau de poisson (≈ 100 g de chair)",
        texte="Repère à individualiser : 100 à 150 g de chair de poisson = une portion de protéine (critère "
              "officiel béninois : 15 g de protéines)."),
    assiette=dict(
        intro="Sauce maigre et peu glucidique : le féculent d'accompagnement peut être normal, les légumes "
              "peuvent être augmentés.",
        feculent="185 à 250 g de pâte de maïs, d'akassa ou d'igname bouillie (1 bol), ou 150 g de riz cuit, "
                 "ou 60 g de gari sec.",
        legumes="100 g de tomate-oignon dans la sauce. Ajouter 150 g de légumes (gombo, carotte, chou, feuilles) "
                "ou une crudité pour atteindre 250 g.",
        proteine="100 g de chair de poisson ≈ 19 g de protéines : suffisant.",
        mg="4 g d'huile par personne. Aucune autre matière grasse nécessaire.",
        precautions="Plat idéal pour les dîners légers et pour les jours suivant un repas riche. En cas de "
                    "traitement par insuline, compter le féculent d'accompagnement comme principal apport "
                    "glucidique du repas.",
        options=["Option équilibrée : 350 g de sauce claire + 185 g de pâte + salade de tomates.",
                 "Option légumes : sauce claire enrichie de 200 g de gombo + 150 g de riz.",
                 "Option budget : sauce claire au petit poisson + 140 g de niébé cuit."]),
    associations=["Pâte de maïs", "Akassa", "Igname bouillie", "Riz", "Gari", "Attiéké", "Salade",
                  "Gombo vapeur", "Avocat"],
    precautions=[
        "Sel : ≈ 360 mg de sodium par portion (0,91 g de sel, 18 % du repère OMS), minimum ; 1 cube (10 "
        "g) = +390 mg.",
        "Fraîcheur impérative (œil brillant, branchies rouges, odeur marine) : intoxication "
        "histaminique si poisson mal conservé.",
        "Arêtes : attention aux enfants et aux personnes âgées.",
        "Néphropathie : portion de protéines à fixer avec le soignant.",
    ],
    variantes="Sauce claire au poisson frais, au poisson fumé, à la viande, au poulet, aux crevettes ; avec ou "
              "sans gombo ; plus ou moins pimentée ; version « sauce à l'eau » très liquide du littoral. "
              "Version calculée : sauce claire au poisson frais, 16 g d'huile pour 4, sans cube.",
    image="sauce_claire.jpg",
),

# ---------------------------------------------------------------- 22
dict(
    id="poulet_sauce_tomate", num=22, categorie="viandes", cat_label="Plats à base de viande et volaille",
    nom="Poulet en sauce tomate (version allégée du « poulet DG »)",
    nom_local="Poulet sauce · Poulet DG (appellation urbaine ouest-africaine)",
    zone="Tout le Bénin, urbain et festif",
    origine="Le poulet en sauce tomate est un plat de réception et de restaurant dans toute l'Afrique de "
            "l'Ouest. La version dite « DG » associe poulet frit, plantain frit et légumes, ce qui en fait l'un "
            "des plats les plus denses en énergie de la cuisine de rue. La table FAO/INFOODS 2010 donne pour la "
            "chair de poulet crue : 136 kcal, 20,6 g de protéines et 6 g de lipides pour 100 g.",
    presentation="Le poulet reste un excellent aliment ; c'est la façon de le préparer qui change tout. Frit "
                 "puis noyé dans l'huile, il double son apport en lipides. Ici, il est doré avec très peu "
                 "d'huile puis mijoté dans une sauce tomate riche en légumes : même goût de fête, moitié moins "
                 "de matière grasse, et une assiette qui contient déjà des légumes.",
    phrase="Dorer n'est pas frire : une cuillère d'huile suffit à faire une croûte.",
    portions=4, temps_prep=30, temps_cuisson=45, cout=2, difficulte=2, sans_frigo=False,
    ingredients=[
        dict(nom="Poulet (chair sans peau)", g=650,
             mesure="1 poulet de 1 kg découpé en 8, peau retirée (chair ≈ 650 g)",
             etat="cru, partie comestible", ref="07_003"),
        dict(nom="Tomates fraîches", g=500, mesure="10 tomates moyennes", etat="crues", ref="04_021"),
        dict(nom="Oignon", g=200, mesure="2 gros oignons", etat="cru", ref="04_018"),
        dict(nom="Poivron ou piment doux", g=100, mesure="1 poivron", etat="cru", ref="PIMENT"),
        dict(nom="Carottes", g=180, mesure="3 carottes moyennes de 200 g (≈ 180 g épluchées)", etat="crues, épluchées",
             ref="04_006"),
        dict(nom="Chou ou haricots verts", g=200, mesure="1/4 de chou émincé", etat="cru", ref="04_005"),
        dict(nom="Huile d'arachide", g=24, mesure="1 cuillère à soupe et 2 cuillères à café", etat="—", ref="11_003"),
        dict(nom="Ail", g=12, mesure="3 gousses", etat="cru", ref="AIL"),
        dict(nom="Gingembre frais", g=8, mesure="1 cuillère à café râpée", etat="frais", ref="GINGEMBRE"),
        dict(nom="Cube d'assaisonnement (facultatif — la version de référence n'en met pas)", g=0,
             mesure="0 ; un cube de 10 g ajouterait 1 560 mg de sodium à la marmite", etat="—", ref="CUBE"),
        dict(nom="Sel", g=3, mesure="3/4 de cuillère à café rase", etat="—", ref="SEL"),
        dict(nom="Eau", g=600, mesure="2 bols et 2/5", etat="—", ref="EAU"),
    ],
    poids_total_cuit_g=2200,
    hypothese_rendement="650 g de chair de poulet cuite → ≈ 520 g (perte d'eau de 20 %) ; légumes et sauce "
                        "réduits à ≈ 1 650 g. Total ≈ 2 200 g, soit 550 g par personne (130 g de poulet + "
                        "420 g de sauce et légumes).",
    etapes=[
        "Découper le poulet, retirer la peau, laver et égoutter. Frotter avec l'ail, le gingembre, le jus d'un "
        "demi-citron (facultatif) et la moitié du sel. Laisser mariner 20 minutes.",
        "Écraser les tomates, l'oignon, le poivron et le reste d'ail.",
        "Chauffer l'huile dans une marmite à fond épais et faire dorer les morceaux 8 à 10 minutes à feu vif, "
        "en les retournant. Cette étape remplace la friture : elle colore sans immerger.",
        "Retirer les morceaux, verser la purée de tomates dans la marmite et cuire 12 à 15 minutes à feu moyen.",
        "Ajouter le sel restant, 600 ml d'eau et les carottes en rondelles. Cuire 10 minutes.",
        "Remettre le poulet, couvrir et mijoter 20 minutes à feu doux.",
        "Ajouter le chou ou les haricots verts, cuire 8 minutes de plus.",
        "La sauce doit être liée sans être huileuse. Servir avec un féculent en portion mesurée.",
    ],
    technique_cuisson="Coloration à sec avec très peu d'huile (revenue) puis mijotage couvert en sauce. Les "
                      "légumes sont ajoutés en deux temps pour rester fermes et limiter les pertes en vitamine C.",
    conseils=[
        "Retirer la peau du poulet avant cuisson divise par deux environ l'apport en lipides de la viande.",
        "Utiliser une marmite à fond épais et bien chaude : le poulet dore sans absorber d'huile.",
        "Ne jamais frire le poulet puis le remettre dans une sauce huileuse : c'est le cumul qui pose problème.",
        "Les restes se conservent 24 h au frais et se réchauffent à ébullition complète.",
    ],
    adaptations=[
        "Peau retirée : environ 5 à 8 g de lipides en moins par portion.",
        "Coloration au lieu de la friture : économie de 20 à 40 g d'huile par portion par rapport à un « poulet DG ».",
        "Légumes dans la sauce (500 g pour 4) : le plat devient un plat complet en légumes, ce qui n'est pas le "
        "cas de la version traditionnelle.",
        "Plantain : servir bouilli plutôt qu'en alloco (voir fiche 12).",
        "Sel : 3/4 de cuillère à café pour 4 personnes et pas de cube. L'ail, le gingembre et l'oignon font le "
        "goût ; ne pas resaler à table.",
    ],
    portion_repere=dict(g=550, mesure="1 assiette : 130 g de poulet (2 morceaux) + 420 g de sauce et légumes",
        texte="Repère à individualiser : 100 à 150 g de viande ou de volaille correspondent à une portion de "
              "protéine du guide béninois (15 g de protéines). Ne pas doubler la portion de viande et ajouter "
              "un féculent important dans le même repas."),
    assiette=dict(
        intro="Le plat apporte protéine et légumes : il manque le féculent, qui doit rester mesuré.",
        feculent="130 à 185 g de riz cuit (3/4 de bol) ou 185 g de pâte de maïs (1 bol) ou 150 g de plantain "
                 "bouilli. Éviter d'ajouter du plantain frit ET du riz.",
        legumes="420 g de sauce et légumes par personne : l'apport est déjà excellent. Ajouter une crudité "
                "si possible.",
        proteine="130 g de poulet sans peau ≈ 25 g de protéines : suffisant.",
        mg="6 g d'huile par personne. Pas de mayonnaise, pas d'alloco le même jour.",
        precautions="Repas de fête : prévoir l'eau ou le bissap peu sucré plutôt qu'une boisson sucrée, et "
                    "répartir la journée (déjeuner léger si ce plat est servi le soir).",
        options=["Option repas complet : 130 g de poulet + 420 g de sauce légumes + 150 g de riz.",
                 "Option fête maîtrisée : 130 g de poulet + sauce + 150 g de plantain bouilli + salade + eau.",
                 "Option sans poulet : même sauce avec 150 g de poisson frais ou 200 g de niébé cuit."]),
    associations=["Riz", "Pâte de maïs", "Plantain bouilli", "Igname bouillie", "Salade", "Avocat",
                  "Bissap peu sucré", "Eau"],
    precautions=[
        "Sel : ≈ 450 mg de sodium par portion (1,15 g de sel, 23 % du repère OMS de 5 g par jour) ; 1 "
        "cube (10 g) ajouté = +390 mg.",
        "Poulet cuit à cœur (chair blanche, jus clair) : salmonellose si cuisson insuffisante.",
        "Peau + fritures = plat très dense : occasions, portion mesurée.",
        "Hyperuricémie : abats et peau riches en purines.",
    ],
    variantes="Poulet DG (poulet frit + alloco + légumes), poulet sauce tomate simple, poulet braisé, poulet "
              "yassa (oignon-citron), poulet à la sauce arachide. Version calculée : poulet sans peau doré à "
              "l'huile puis mijoté en sauce tomate-carotte-chou, 24 g d'huile pour 4.",
    image="poulet_sauce.jpg",
),

# ---------------------------------------------------------------- 23
dict(
    id="wagashi_legumes", num=23,
    note_lipides="le wagashi est un fromage frais à 21 % de lipides (Dairy 2024) ; la fiche le signale et le fait griller à sec, sans huile absorbée.", categorie="viandes", cat_label="Plats à base de viande et volaille",
    nom="Wagashi grillé aux légumes (fromage peulh)",
    nom_local="Wagashi / wagasi / wagara (fromage peulh du Nord-Bénin)",
    zone="Nord-Bénin (Borgou, Alibori, Atacora, Donga) ; diffusé dans tout le pays via les marchés urbains",
    origine="Le wagashi est un fromage frais obtenu par coagulation à chaud (65-70 °C) du lait de vache entier "
            "avec un extrait de Calotropis procera. Il est produit principalement par les éleveurs peulhs du "
            "nord du Bénin. Une analyse de 15 échantillons vendus dans les marchés du sud-Bénin (Abomey-Calavi) "
            "a mesuré : humidité 59,1 ± 2,9 %, protéines 13,5 ± 1,2 %, lipides 21,0 ± 2,3 % (Dairy 2024;5:22). "
            "D'autres études béninoises rapportent des teneurs nettement plus faibles en lipides (6 à 7 g/100 g) "
            "et en protéines (8 à 9 g/100 g) : la variabilité est grande selon le lait et le procédé.",
    presentation="Le wagashi est la protéine laitière locale du Bénin : pas besoin de lait importé ni de "
                 "réfrigérateur pour le trouver sur les marchés. Grillé ou poêlé, il devient croustillant à "
                 "l'extérieur et fondant à l'intérieur, et remplace avantageusement la viande dans un repas. "
                 "Son point de vigilance : sa teneur en lipides, très variable selon les producteurs.",
    phrase="50 g de wagashi = une portion de protéine laitière locale, à compter comme telle.",
    portions=4, temps_prep=20, temps_cuisson=20, cout=2, difficulte=1, sans_frigo=False,
    ingredients=[
        dict(nom="Wagashi frais", g=300, mesure="6 tranches épaisses de 50 g (repère : longueur de 2 pouces)",
             etat="frais", ref="T3"),
        dict(nom="Tomates fraîches", g=300, mesure="6 tomates moyennes", etat="crues", ref="04_021"),
        dict(nom="Oignon", g=150, mesure="1 gros oignon et 1/2", etat="cru", ref="04_018"),
        dict(nom="Poivron/piment doux", g=80, mesure="1 petit poivron", etat="cru", ref="PIMENT"),
        dict(nom="Chou émincé", g=150, mesure="1/5 de petit chou", etat="cru", ref="04_005"),
        dict(nom="Carotte", g=120, mesure="2 carottes moyennes", etat="crues", ref="04_006"),
        dict(nom="Huile d'arachide ou de palme", g=12, mesure="2 cuillères à café et 1/2", etat="—", ref="11_003"),
        dict(nom="Jus de citron", g=20, mesure="1 cuillère à soupe et 1/2", etat="frais", ref="05_014"),
        dict(nom="Piment", g=6, mesure="1 petit piment", etat="cru", ref="PIMENT"),
        dict(nom="Sel", g=2, mesure="1/2 cuillère à café rase", etat="—", ref="SEL"),
        dict(nom="Eau", g=200, mesure="4/5 de bol", etat="—", ref="EAU"),
    ],
    poids_total_cuit_g=1200,
    hypothese_rendement="Wagashi grillé : 300 g → ≈ 270 g (perte d'eau et de matière grasse de 10 %). Légumes "
                        "en sauce réduite : ≈ 900 g. Total ≈ 1 200 g, soit 300 g par personne (68 g de wagashi "
                        "+ 230 g de légumes).",
    etapes=[
        "Couper le wagashi en tranches de 1 cm d'épaisseur (environ 50 g par tranche, soit la longueur de deux "
        "pouces, repère retenu par le guide béninois pour le fromage local).",
        "Écraser les tomates, l'oignon et le piment ; émincer le chou et couper la carotte en fines rondelles.",
        "Faire chauffer une poêle antiadhésive (ou un gril) SANS huile et y déposer les tranches de wagashi.",
        "Griller 3 à 4 minutes par face jusqu'à coloration dorée. Le wagashi rend un peu de liquide et de gras : "
        "l'égoutter sur du papier absorbant.",
        "Dans une marmite, chauffer l'huile, verser la purée de tomates et cuire 8 minutes.",
        "Ajouter le chou, la carotte, le sel et 200 ml d'eau, cuire 8 à 10 minutes à couvert : les légumes "
        "doivent rester légèrement croquants.",
        "Servir les tranches de wagashi grillé sur les légumes, arroser de jus de citron.",
    ],
    technique_cuisson="Grillage à sec (poêle ou gril, sans matière grasse ajoutée) puis légumes étuvés à couvert "
                      "avec peu d'eau. Le wagashi ne fond pas comme un fromage occidental : il grille et "
                      "devient croustillant.",
    conseils=[
        "Choisir un wagashi frais, blanc ou rouge (la couleur rouge vient d'une teinture végétale de feuilles de "
        "sorgho, sans intérêt nutritionnel), à l'odeur lactique propre.",
        "Le wagashi frais se conserve peu de temps sans froid : l'acheter le jour même, ou choisir une version "
        "séchée/fumée qui se garde plusieurs jours.",
        "Vérifier la provenance et l'hygiène du point de vente : produit laitier cru, sensible à la "
        "contamination.",
        "Une tranche de 50 g suffit : le wagashi est nourrissant et rassasiant.",
    ],
    adaptations=[
        "Grillage à sec : aucune huile absorbée par le fromage (contrairement à la version frite).",
        "Légumes en grande quantité (230 g par personne) : ils remplacent une partie du féculent et augmentent "
        "les fibres.",
        "Huile mesurée : 3 g par personne dans les légumes.",
        "Citron et piment pour le goût, à la place du sel et du cube.",
    ],
    portion_repere=dict(g=300, mesure="1 assiette : 2 tranches de wagashi (68 g) + 230 g de légumes + féculent à part",
        texte="Repère à individualiser : le Guide alimentaire du Bénin retient 50 g de fromage local (longueur "
              "de deux pouces) comme portion de référence du groupe laitier/protéiné. 50 à 70 g par repas est "
              "un repère cohérent."),
    assiette=dict(
        intro="Protéine + légumes sont réunis ; il reste à choisir le féculent et à ne pas ajouter de gras.",
        feculent="130 à 185 g de pâte de maïs, d'akassa ou de riz cuit (3/4 à 1 bol), ou 150 g d'attiéké, ou "
                 "40 g de gari sec.",
        legumes="230 g de légumes cuits + tomate crue possible en salade : l'apport est couvert.",
        proteine="68 g de wagashi ≈ 9 à 15 g de protéines selon la teneur réelle du produit (13,5 % dans "
                 "l'étude de marché du sud-Bénin, 8 à 9 % dans d'autres études). Compléter avec 1 œuf ou "
                 "70 g de niébé si besoin.",
        mg="Le wagashi apporte déjà 14 g de lipides par portion : ne rien ajouter, et éviter tout autre plat "
           "gras le même jour.",
        precautions="Produit laitier cru : femmes enceintes, jeunes enfants et personnes immunodéprimées "
                    "doivent le consommer bien cuit et provenant d'une source fiable. Variabilité importante "
                    "de la composition : les valeurs affichées sont indicatives.",
        options=["Option nord-Bénin : wagashi grillé + boule de pâte de mil + sauce tomate-oignon.",
                 "Option légère : wagashi grillé + 300 g de légumes + pas de féculent (à valider avec le "
                 "soignant si insuline).",
                 "Option emportée : wagashi séché + gari + tomate crue."]),
    associations=["Pâte de mil ou de maïs", "Attiéké", "Riz", "Gari", "Salade tomate-oignon", "Citron", "Piment"],
    precautions=[
        "Sel : ≈ 220 mg de sodium par portion (0,56 g de sel, 11 % du repère OMS), minimum ; 1 cube (10 "
        "g) = +390 mg.",
        "Lait cru : risque microbiologique — femmes enceintes, immunodéprimés : avis professionnel.",
        "Lipides 6 à 21 g/100 g selon les études : valeurs indicatives (marchés du sud-Bénin).",
        "Sodium non mesuré : ne pas resaler.",
        "Intolérance au lactose ou allergie au lait : contre-indiqué.",
    ],
    variantes="Wagashi blanc ou rouge, frais, séché ou fumé ; grillé, frit, en sauce tomate, émietté dans une "
              "sauce de feuilles ou dans une bouillie. Version calculée : wagashi frais grillé à sec, légumes "
              "étuvés, composition de référence issue de l'analyse de marché du sud-Bénin (Dairy 2024).",
    image="wagashi.jpg",
),

# ---------------------------------------------------------------- 24
dict(
    id="legumes_vapeur_afitin", num=24, categorie="legumes", cat_label="Plats à base de légumes",
    nom="Assiette de légumes locaux vapeur à l'afitin et à l'huile rouge",
    nom_local="« Légumes vapeur » · Assiette de marché",
    zone="Tout le Bénin",
    origine="Les légumes sont disponibles toute l'année sur les marchés béninois, avec des pics saisonniers : "
            "gombo en saison des pluies, chou et carotte en saison sèche, feuilles vertes toute l'année. "
            "La cuisson vapeur ou à très peu d'eau est recommandée par les guides de nutrition pour limiter les "
            "pertes en vitamine C et en minéraux hydrosolubles.",
    presentation="Cette fiche est l'outil « légumes » du livre : elle montre comment cuire chaque légume à sa "
                 "façon, dans un même plat, en préservant couleur, croquant et nutriments. Elle sert "
                 "d'accompagnement à n'importe quelle sauce ou protéine, et constitue la base d'un repas "
                 "léger du soir.",
    phrase="Chaque légume a son temps de cuisson : le respecter, c'est garder les vitamines et le goût.",
    portions=4, temps_prep=25, temps_cuisson=20, cout=1, difficulte=1, sans_frigo=False,
    ingredients=[
        dict(nom="Gombo frais", g=200, mesure="10 petits gombos (≈ 200 g)", etat="cru", ref="04_017"),
        dict(nom="Carottes", g=216, mesure="4 carottes moyennes de 240 g (≈ 216 g épluchées)", etat="crues, épluchées",
             ref="04_006"),
        dict(nom="Chou", g=250, mesure="1/3 de petit chou", etat="cru", ref="04_005"),
        dict(nom="Aubergines locales", g=200, mesure="2 petites aubergines", etat="crues", ref="04_012"),
        dict(nom="Feuilles vertes (gboma ou crincrin)", g=200,
             mesure="7 bols de feuilles (60 g ≈ 2 bols)", etat="crues", ref="T5"),
        dict(nom="Afitin", g=16, mesure="1 cuillère à soupe et 2/3", etat="sec", ref="06_014"),
        dict(nom="Huile de palme rouge", g=20, mesure="1 cuillère à soupe et 1 cuillère à café", etat="—", ref="11_004"),
        dict(nom="Tomate fraîche (crue, en dés)", g=150, mesure="3 tomates moyennes", etat="crue", ref="04_021"),
        dict(nom="Oignon", g=80, mesure="1 oignon moyen", etat="cru", ref="04_018"),
        dict(nom="Jus de citron", g=20, mesure="1 cuillère à soupe et 1/2", etat="frais", ref="05_014"),
        dict(nom="Piment", g=6, mesure="1 petit piment", etat="cru", ref="PIMENT"),
        dict(nom="Sel", g=2, mesure="1/2 cuillère à café rase", etat="—", ref="SEL"),
        dict(nom="Eau (vapeur)", g=500, mesure="2 bols", etat="—", ref="EAU"),
    ],
    poids_total_cuit_g=1250,
    hypothese_rendement="Cuisson vapeur : perte d'eau limitée (≈ 15 %). 1 240 g de légumes crus → ≈ 1 050 g "
                        "cuits, + 200 g de garniture crue (tomate, oignon, huile, afitin, citron). Total "
                        "≈ 1 250 g, soit 310 g par personne.",
    etapes=[
        "Laver tous les légumes à l'eau courante. Éplucher les carottes et les aubergines.",
        "Couper selon le temps de cuisson : carottes en rondelles fines (0,5 cm), aubergines en quartiers, chou "
        "en lanières, gombo entier ou en deux, feuilles ciselées.",
        "Porter l'eau à ébullition dans le bas du couscoussier ou de la marmite à vapeur.",
        "ÉTAPE 1 (8 minutes) : disposer les carottes et les aubergines dans le panier vapeur.",
        "ÉTAPE 2 (+5 minutes) : ajouter le chou et le gombo par-dessus.",
        "ÉTAPE 3 (+3 minutes) : ajouter les feuilles vertes ciselées. Couvrir.",
        "ÉTAPE 4 (+2 minutes) : retirer du feu. Les feuilles doivent être tombées mais encore vertes, les "
        "carottes tendres mais fermes sous la dent.",
        "Pendant la cuisson, préparer la garniture : tomate et oignon en dés, afitin émietté, piment, citron, "
        "sel et huile rouge.",
        "Verser les légumes chauds dans un saladier, ajouter la garniture, mélanger délicatement et servir.",
    ],
    technique_cuisson="Cuisson vapeur étagée : les légumes sont ajoutés du plus ferme au plus tendre, ce qui "
                      "permet une cuisson juste pour chacun. Aucun légume n'est bouilli dans une grande quantité "
                      "d'eau, et rien n'est jeté : les nutriments hydrosolubles restent dans l'aliment.",
    conseils=[
        "Sans panier vapeur : cuire les légumes dans une marmite avec 3 cuillères à soupe d'eau, à couvert, en "
        "remuant une fois. C'est la technique « étuvée », presque aussi efficace.",
        "Ordre et durées à retenir : racines (carotte, aubergine) 8 à 12 min ; chou et gombo 5 à 7 min ; "
        "feuilles vertes 2 à 4 min.",
        "Le gombo vapeur reste croquant : ne pas le percer avant cuisson pour éviter qu'il ne rende son "
        "mucilage dans l'eau.",
        "Les feuilles vertes ajoutées en dernier gardent leur vitamine C : une cuisson de 3 minutes suffit.",
        "Refroidir rapidement les légumes si vous ne les servez pas tout de suite (ils continuent de cuire).",
    ],
    adaptations=[
        "Cuisson vapeur ou étuvée plutôt qu'à grande eau : c'est la technique qui préserve le mieux vitamine C "
        "et potassium.",
        "Assaisonnement à l'afitin plutôt qu'au cube : goût intense, pas de sel ajouté.",
        "Huile rouge mesurée à la cuillère (5 g par personne) et ajoutée hors du feu, pour préserver ses "
        "caroténoïdes.",
        "Garniture crue (tomate, oignon, citron) : apporte de la vitamine C non dégradée par la chaleur.",
    ],
    portion_repere=dict(g=310, mesure="1 grande assiette de légumes (310 g), soit environ 3 bols de légumes cuits",
        texte="Repère : l'OMS recommande au moins 400 g de fruits et légumes par jour. Cette assiette en "
              "apporte 310 g à elle seule ; avec un fruit en collation, le repère est atteint."),
    assiette=dict(
        intro="C'est l'accompagnement universel : il transforme n'importe quel plat en repas équilibré.",
        feculent="Ajouter 130 à 185 g de pâte de maïs, d'akassa ou de riz cuit (3/4 à 1 bol), ou 60 g de gari "
                 "sec, ou 150 g d'igname bouillie.",
        legumes="310 g de légumes : le besoin du repas est couvert. Ajouter un fruit dans la journée.",
        proteine="Le plat n'en contient pas (afitin : 6 g de protéines au total). Ajouter 100 à 150 g de "
                 "poisson, 2 œufs, 140 g de niébé ou 50 g de wagashi.",
        mg="5 g d'huile rouge par personne : suffisant.",
        precautions="Repas du soir idéal : léger, rassasiant, peu glucidique. Les personnes sous insuline "
                    "doivent compter le féculent ajouté et prévoir une collation si le repas est tardif.",
        options=["Option dîner léger : 310 g de légumes + 100 g de poisson braisé + 130 g de riz.",
                 "Option végétale : légumes vapeur + 140 g de niébé + 60 g de gari.",
                 "Option sans feu le lendemain : légumes cuits la veille + œuf dur + tomate crue."]),
    associations=["Poisson braisé", "Sauce claire", "Sauce arachide", "Niébé", "Œuf", "Wagashi",
                  "Pâte de maïs", "Riz", "Attiéké", "Citron", "Piment"],
    precautions=[
        "Sel : ≈ 230 mg de sodium par portion (0,59 g de sel, 12 % du repère OMS), minimum ; 1 cube (10 "
        "g) = +390 mg.",
        "Laver soigneusement les légumes crus ou peu cuits (tomate, oignon, chou) : risque "
        "microbiologique, résidus de traitement.",
        "Richesse en potassium : prudence en cas d'insuffisance rénale.",
        "Légumes vapeur ne remplacent pas le féculent : repas sans féculent + insuline = risque "
        "d'hypoglycémie.",
    ],
    variantes="Panier de légumes selon la saison (gombo, carotte, chou, aubergine, haricot vert, feuilles) ; "
              "assaisonnement à l'afitin, au soumbala, à la poudre de crevette, au citron-piment ; cuisson "
              "vapeur ou étuvée à la marmite. Version calculée : panier gombo-carotte-chou-aubergine-feuilles, "
              "cuisson vapeur étagée, afitin et huile rouge.",
    image="legumes_vapeur.jpg",
),

# ---------------------------------------------------------------- 25
dict(
    id="attieke_poisson", num=25, categorie="diners", cat_label="Dîners légers",
    nom="Attiéké, poisson braisé et sauce oignon-tomate",
    nom_local="Attiéké (semoule de manioc fermentée) · Garba (version de rue au thon frit)",
    zone="Tout le Bénin urbain ; origine ivoirienne, largement adopté en Afrique de l'Ouest",
    origine="L'attiéké est une semoule de manioc fermentée puis cuite à la vapeur, originaire de Côte d'Ivoire "
            "et très consommée au Bénin, notamment sous la forme du « garba » (attiéké + thon frit + oignon). "
            "Des mesures d'index glycémique publiées en Afrique de l'Ouest rapportent un IG d'environ 63 pour "
            "l'attiéké, soit un index modéré, inférieur à celui du placali ou du foutou d'igname (Nutrients "
            "2015;7:1267).",
    presentation="Un dîner complet, rapide, sans cuisson longue si le poisson est acheté braisé. L'attiéké est "
                 "un féculent à index glycémique modéré, plus intéressant que le riz blanc poli ; encore "
                 "faut-il compter la portion, car il est servi en grande quantité dans la rue. Cette fiche "
                 "propose 150 g d'attiéké, du poisson braisé non frit et une sauce oignon-tomate généreuse.",
    phrase="Le garba n'est pas l'ennemi : le thon frit et le double d'attiéké le sont.",
    portions=4, temps_prep=20, temps_cuisson=25, cout=2, difficulte=1, sans_frigo=False,
    ingredients=[
        dict(nom="Attiéké frais", g=600, mesure="4 fois 150 g (≈ 3/4 de bol par personne)", etat="cuit, frais", ref="T2"),
        dict(nom="Poisson frais (maquereau ou tilapia)", g=455,
             mesure="2 poissons de 700 g (chair ≈ 455 g)", etat="cru, partie comestible", ref="09_003"),
        dict(nom="Tomates fraîches", g=300, mesure="6 tomates moyennes", etat="crues", ref="04_021"),
        dict(nom="Oignon", g=200, mesure="2 gros oignons émincés", etat="cru", ref="04_018"),
        dict(nom="Huile d'arachide", g=16, mesure="1 cuillère à soupe rase", etat="—", ref="11_003"),
        dict(nom="Jus de citron", g=30, mesure="2 cuillères à soupe", etat="frais", ref="05_014"),
        dict(nom="Ail", g=10, mesure="2 gousses", etat="cru", ref="AIL"),
        dict(nom="Piment", g=10, mesure="1 piment", etat="cru", ref="PIMENT"),
        dict(nom="Sel", g=3, mesure="3/4 de cuillère à café rase", etat="—", ref="SEL"),
        dict(nom="Cube d'assaisonnement (facultatif)", g=0, mesure="0 ou 1/2 cube", etat="—", ref="CUBE"),
    ],
    poids_total_cuit_g=1390,
    hypothese_rendement="Attiéké vendu prêt à consommer : 600 g (aucune transformation). Poisson braisé : "
                        "455 g de chair crue → ≈ 340 g cuits (perte d'eau de 25 %). Sauce oignon-tomate "
                        "réduite : 500 g de légumes crus → ≈ 450 g de sauce. Total servi ≈ 1 390 g, soit "
                        "348 g par personne (150 g d'attiéké + 85 g de poisson + 112 g de sauce).",
    etapes=[
        "Mariner le poisson 15 minutes avec l'ail écrasé, le jus de citron, le piment et la moitié du sel.",
        "Braiser le poisson 10 à 12 minutes par face sur braises, au gril ou à la poêle antiadhésive très "
        "chaude, sans huile ajoutée.",
        "Émincer finement les oignons ; couper les tomates en dés.",
        "Chauffer l'huile, faire fondre les oignons 5 minutes à feu moyen sans les colorer.",
        "Ajouter les tomates, le reste de sel et 100 ml d'eau, cuire 8 à 10 minutes jusqu'à obtention d'une "
        "sauce épaisse mais pas sèche.",
        "Émietter grossièrement le poisson braisé (ou le servir entier) et le mêler à la sauce, ou servir la "
        "sauce à part.",
        "Dresser : 150 g d'attiéké, la sauce oignon-tomate, le poisson, un filet de citron et du piment.",
    ],
    technique_cuisson="Braisage à sec du poisson + réduction rapide d'une sauce oignon-tomate. L'attiéké n'est "
                      "pas recuit : il est servi tiède ou à température, ce qui préserve sa texture granuleuse.",
    conseils=[
        "Choisir un attiéké frais, granuleux, à l'odeur légèrement acide, sans amas humides ni moisissure.",
        "L'attiéké se conserve 24 h à température ambiante dans un récipient fermé, 2 à 3 jours au frais.",
        "Le « garba » traditionnel utilise du thon frit : demander du poisson braisé ou réduire la portion de "
        "poisson frit et l'égoutter soigneusement.",
        "La sauce oignon-tomate peut être préparée à l'avance et réchauffée.",
    ],
    adaptations=[
        "Portion d'attiéké : 150 g au lieu des 300 à 400 g servis en portion de rue.",
        "Poisson braisé plutôt que frit : économie de 10 à 15 g d'huile par portion.",
        "Sauce généreuse en oignon et tomate (125 g par personne) : elle augmente le volume et les fibres sans "
        "augmenter les glucides.",
        "Pas de cube : ail, citron, piment et oignon suffisent.",
    ],
    portion_repere=dict(g=348, mesure="1 assiette : 150 g d'attiéké (3/4 de bol) + 85 g de poisson + 112 g de sauce oignon-tomate",
        texte="Repère à individualiser. Un plat d'attiéké de rue dépasse souvent 300 g de semoule pour une "
              "personne ; 150 g constituent une portion de dîner raisonnable, à augmenter à 200-250 g pour une "
              "personne très active ou un déjeuner."),
    assiette=dict(
        intro="Féculent, protéine et légumes : ce dîner est complet.",
        feculent="150 g d'attiéké ≈ 60 g de glucides. Ne pas ajouter de pain, de gari ou de plantain.",
        legumes="112 g de sauce oignon-tomate. Ajouter une crudité (concombre, tomate, carotte râpée, 150 g) "
                "pour atteindre 250 g de légumes.",
        proteine="85 g de chair de poisson ≈ 18 g de protéines : suffisant.",
        mg="4 g d'huile par personne. Aucune matière grasse de friture.",
        precautions="Dîner : si vous êtes sous insuline, ne supprimez pas l'attiéké pour « compenser » un repas "
                    "précédent — le risque est l'hypoglycémie nocturne. Ajustez plutôt la portion avec votre "
                    "soignant.",
        options=["Option dîner léger : 120 g d'attiéké + poisson braisé + 200 g de légumes.",
                 "Option déjeuner : 200 g d'attiéké + poisson + sauce + crudité.",
                 "Option économique : attiéké + œuf dur + sauce oignon-tomate + piment."]),
    associations=["Poisson braisé", "Œuf dur", "Sauce piment crue", "Concombre", "Tomate crue", "Avocat",
                  "Citron", "Eau"],
    precautions=[
        "Sel : ≈ 370 mg de sodium par portion (0,94 g de sel, 19 % du repère OMS), minimum ; 1 cube (10 "
        "g) = +390 mg.",
        "Attiéké mal conservé (moisi, odeur anormale) : ne pas consommer.",
        "Version « garba » au thon frit : huile de friture souvent réutilisée — à limiter.",
        "Manioc fermenté : transformateur fiable (fermentation, cyanure résiduel).",
    ],
    variantes="Garba (attiéké + thon frit + oignon + piment), attiéké au poisson braisé, attiéké au poulet, "
              "attiéké sec « à emporter », attiéké au gombo. Version calculée : attiéké frais 150 g/personne, "
              "poisson braisé, sauce oignon-tomate à 16 g d'huile pour 4.",
    image="attieke_poisson.jpg",
),

# ---------------------------------------------------------------- 26
dict(
    id="omelette_legumes", num=26, categorie="diners", cat_label="Dîners légers",
    nom="Omelette aux légumes et petite portion de pâte",
    nom_local="Omelette · « omelette aux légumes » · œuf à la béninoise",
    zone="Tout le Bénin",
    origine="L'œuf de poule est la protéine animale la moins chère et la plus disponible au Bénin. La table "
            "FAO/INFOODS 2010 donne pour l'œuf cru : 139 kcal, 12,1 g de protéines, 10,1 g de lipides et "
            "141 mg de sodium pour 100 g. L'omelette aux légumes est un dîner courant, rapide, adapté aux "
            "personnes seules et aux soirs sans temps.",
    presentation="Un dîner prêt en 15 minutes, pour une ou deux personnes, avec ce qu'il reste au panier : deux "
                 "œufs, une tomate, un oignon, quelques feuilles. L'idée reçue selon laquelle « l'œuf donne le "
                 "diabète » ou « l'œuf est mauvais pour le sang » n'a aucun fondement scientifique : l'œuf est "
                 "une excellente protéine, à condition de ne pas le noyer d'huile.",
    phrase="Deux œufs, une tomate, un oignon, une cuillère à café d'huile : c'est un dîner.",
    portions=2, temps_prep=10, temps_cuisson=10, cout=1, difficulte=1, sans_frigo=False,
    ingredients=[
        dict(nom="Œufs", g=200, mesure="4 œufs moyens (50 g chacun)", etat="crus", ref="08_001"),
        dict(nom="Tomate fraîche", g=100, mesure="2 tomates moyennes", etat="crue", ref="04_021"),
        dict(nom="Oignon", g=60, mesure="1 oignon moyen", etat="cru", ref="04_018"),
        dict(nom="Feuilles vertes (gboma) ou chou émincé", g=60, mesure="2 bols de feuilles (≈ 60 g)", etat="crues",
             ref="T5"),
        dict(nom="Huile d'arachide ou de palme", g=8, mesure="1 cuillère à café et 2/3", etat="—", ref="11_003"),
        dict(nom="Piment", g=4, mesure="1/2 piment", etat="cru", ref="PIMENT"),
        dict(nom="Sel", g=1, mesure="1/4 de cuillère à café", etat="—", ref="SEL"),
        dict(nom="Pâte de maïs cuite (reste) ou pain", g=260, mesure="130 g par personne (3/4 de bol de pâte)",
             etat="cuite", ref="T8"),
        dict(nom="Eau", g=30, mesure="2 cuillères à soupe", etat="—", ref="EAU"),
    ],
    poids_total_cuit_g=700,
    hypothese_rendement="Œufs + légumes cuits ≈ 420 g ; pâte de maïs cuite 260 g (poids déjà cuit, aucune "
                        "transformation). Total ≈ 680 g, arrondi à 700 g, soit 350 g par personne.",
    etapes=[
        "Émincer l'oignon, couper la tomate en dés, ciseler les feuilles.",
        "Battre les œufs avec le sel et 2 cuillères à soupe d'eau (l'eau rend l'omelette plus moelleuse avec "
        "moins de matière grasse).",
        "Chauffer l'huile dans une poêle, faire fondre l'oignon 2 minutes.",
        "Ajouter la tomate et les feuilles, cuire 3 minutes à feu moyen.",
        "Verser les œufs battus, répartir les légumes, cuire 3 à 4 minutes à feu doux.",
        "Retourner (ou plier en deux) et cuire 2 minutes de plus. Le centre doit être pris.",
        "Servir avec 130 g de pâte de maïs réchauffée à la vapeur, ou avec une salade.",
    ],
    technique_cuisson="Cuisson à la poêle avec très peu d'huile, feu doux, légumes précuits dans la poêle avant "
                      "l'ajout des œufs : les légumes rendent leur eau, ce qui évite une omelette détrempée et "
                      "permet de limiter la matière grasse.",
    conseils=[
        "Deux cuillères à soupe d'eau dans les œufs battus donnent du volume sans huile supplémentaire.",
        "Une poêle antiadhésive en bon état permet de descendre à 1 cuillère à café d'huile par personne.",
        "Œufs conservés sans réfrigérateur : les acheter frais, les consommer dans les 3 à 5 jours, les cuire "
        "complètement (jaune pris).",
        "Pour une personne seule : diviser la recette par deux, cuire dans une petite poêle.",
    ],
    adaptations=[
        "Huile : 4 g par personne au lieu de 10 à 15 g pour une omelette classique.",
        "Légumes dans l'omelette : + 2 g de fibres et du volume, sans glucides supplémentaires.",
        "Féculent réduit : 130 g de pâte par personne (3/4 de bol) pour un dîner.",
        "Pas de cube : sel mesuré et piment.",
    ],
    portion_repere=dict(g=350, mesure="1 assiette : 1/2 omelette aux légumes (2 œufs, 210 g) + 130 g de pâte",
        texte="Repère à individualiser : 2 œufs par repas constituent une portion de protéine complète "
              "(≈ 12 g de protéines) ; le féculent de 130 g correspond à environ 3/4 de bol."),
    assiette=dict(
        intro="Dîner complet et rapide : protéine, légumes et féculent en petite quantité.",
        feculent="130 g de pâte de maïs (3/4 de bol). Remplaçable par 100 g de riz cuit ou 40 g de gari sec.",
        legumes="110 g de légumes dans l'omelette + tomate crue possible en salade : viser 150 g.",
        proteine="2 œufs ≈ 12 g de protéines de haute qualité.",
        mg="4 g d'huile par personne, plus les lipides de l'œuf (5 g) : total raisonnable pour un dîner.",
        precautions="Dîner léger adapté aux personnes sous insuline à condition de ne pas supprimer le féculent "
                    "(risque d'hypoglycémie nocturne). En cas de cholestérol élevé, la consommation d'œufs "
                    "reste possible mais doit être discutée avec le soignant selon le contexte global.",
        options=["Option très légère : omelette + 250 g de légumes vapeur, sans féculent (à valider avec le "
                 "soignant).",
                 "Option famille : omelette aux légumes + 140 g de niébé + pâte pour chacun.",
                 "Option sans feu : œuf dur préparé le matin + salade tomate-oignon + reste de pâte."]),
    associations=["Pâte de maïs", "Riz", "Gari", "Salade", "Avocat", "Légumes vapeur", "Fruit de saison"],
    precautions=[
        "Sel : ≈ 360 mg de sodium par portion (0,93 g de sel, 19 % du repère OMS), minimum ; 1 cube (10 "
        "g) = +390 mg.",
        "Œufs cuits à cœur (salmonellose) : femmes enceintes, enfants, personnes âgées.",
        "L'œuf ne donne pas le diabète : ce qui compte, c'est l'huile et le féculent associés.",
        "Hypercholestérolémie : fréquence à discuter avec le soignant, ne pas éliminer l'œuf "
        "soi-même.",
    ],
    variantes="Omelette nature, aux légumes, à l'oignon, à la tomate, au poisson émietté, aux restes de sauce ; "
              "œuf bouilli, œuf poché dans une sauce, œuf frit. Version calculée : omelette de 4 œufs aux "
              "légumes (tomate, oignon, gboma) cuite avec 8 g d'huile, servie avec 260 g de pâte pour 2.",
    image="omelette_legumes.jpg",
),

# ---------------------------------------------------------------- 27
dict(
    id="fruits_portions", num=27, categorie="collations", cat_label="Collations",
    nom="Fruits de saison en portions repères",
    nom_local="Fruits du marché · Collation de fruits",
    zone="Tout le Bénin",
    origine="Les fruits sont disponibles toute l'année avec des saisons marquées : mangue (mars-juin), ananas "
            "(toute l'année, pic en saison sèche), papaye et banane (toute l'année), orange (novembre-février), "
            "goyave, pastèque. Le Guide alimentaire du Bénin recommande 2 à 3 portions de fruits par jour pour "
            "un adulte, et retient 15 g de glucides comme critère d'une portion de fruit.",
    presentation="Le fruit n'est pas interdit aux personnes diabétiques : c'est l'un des messages les plus "
                 "importants à faire passer. Ce qui compte, c'est la quantité, le moment et la forme — un fruit "
                 "entier, pas un jus. Cette fiche donne les portions concrètes, fruit par fruit, pour manger "
                 "sans compter en grammes.",
    phrase="Un fruit entier se mange. Un jus de fruit se boit trop vite.",
    portions=4, temps_prep=5, temps_cuisson=0, cout=1, difficulte=1, sans_frigo=True,
    alternatives=True,
    ingredients=[
        dict(nom="Mangue mûre (pulpe)", g=100, mesure="1 petite mangue ou 1/2 grosse", etat="crue", ref="05_015"),
        dict(nom="Papaye mûre", g=150, mesure="1 bol de dés (250 ml)", etat="crue", ref="05_017"),
        dict(nom="Ananas", g=150, mesure="1 bol de dés (250 ml)", etat="cru", ref="05_018"),
        dict(nom="Orange", g=100, mesure="1 orange moyenne", etat="crue", ref="05_016"),
        dict(nom="Banane", g=75, mesure="1 banane moyenne", etat="crue", ref="05_003"),
        dict(nom="Goyave", g=100, mesure="1 goyave moyenne", etat="crue", ref="05_010"),
        dict(nom="Pastèque", g=200, mesure="1 grande tranche", etat="crue", ref="05_022"),
    ],
    poids_total_cuit_g=875,
    hypothese_rendement="Aucune cuisson. Cette fiche est un TABLEAU DE PORTIONS ALTERNATIVES : chaque ligne est "
                        "une portion de fruit au choix (et non un cumul). Les valeurs nutritionnelles sont "
                        "calculées ligne par ligne, à partir des teneurs publiées par FAO/INFOODS (2010) pour "
                        "chaque fruit, sur la portion de référence retenue par le Guide alimentaire du Bénin "
                        "(critère : 15 g de glucides par portion de fruit).",
    etapes=[
        "Choisir un fruit de saison, mûr mais ferme, sans meurtrissure.",
        "Le laver à l'eau propre avant de le couper (la lame transporte les salissures de la peau vers la pulpe).",
        "Le consommer entier, en morceaux, de préférence à la fin d'un repas ou en collation accompagnée d'une "
        "poignée d'arachides ou d'un œuf.",
        "Éviter les jus de fruits, même frais pressés : ils concentrent les sucres et suppriment les fibres.",
    ],
    technique_cuisson="Aucune cuisson : consommation crue, ce qui préserve intégralement la vitamine C et les "
                      "fibres.",
    conseils=[
        "Portions repères par fruit (critère officiel béninois : 15 g de glucides par portion) : "
        "1 banane moyenne (75 g) · 1 orange (100 g) · 100 g de mangue (1 petite ou 1/2 grosse) · 150 g de "
        "papaye (1 bol) · 150 g d'ananas (1 bol) · 200 g de pastèque (1 grande tranche) · 1 goyave moyenne.",
        "Manger le fruit à la fin du repas plutôt qu'isolément : les fibres, protéines et lipides du repas "
        "ralentissent l'absorption des sucres du fruit.",
        "Ne pas peler trop épais : beaucoup de fibres et de vitamines sont juste sous la peau.",
        "Sans réfrigérateur, acheter les fruits au fur et à mesure ; la papaye et la banane se conservent "
        "quelques jours à l'ombre.",
    ],
    adaptations=[
        "Fruit entier plutôt que jus : c'est la recommandation de l'ADA (remplacer les boissons sucrées et les "
        "jus par de l'eau ou le fruit entier).",
        "Associer le fruit à une source de protéines ou de lipides (arachides, œuf, yaourt non sucré) pour "
        "ralentir la montée glycémique.",
        "Compter les fruits les plus sucrés (mangue très mûre, banane mûre, ananas) comme une portion, et non "
        "comme « zéro sucre ».",
    ],
    portion_repere=dict(g=150, mesure="1 portion : 1 fruit moyen ou 1 bol de dés (150 g) selon le fruit",
        texte="Repère à individualiser : 2 à 3 portions de fruits par jour selon le Guide alimentaire du Bénin. "
              "Une portion apporte environ 15 g de glucides, ce qui correspond au critère officiel."),
    assiette=dict(
        intro="Le fruit est une collation ou une fin de repas, pas un repas complet.",
        feculent="Ne pas cumuler fruit et autre féculent dans la même collation.",
        legumes="Le fruit ne remplace pas les légumes du repas principal.",
        proteine="Associer 20 à 30 g d'arachides grillées, 1 œuf dur ou 125 g de yaourt non sucré pour une "
                 "collation complète.",
        mg="Les arachides apportent la matière grasse de la collation.",
        precautions="En cas de traitement par insuline ou sulfamides, une collation de fruit seule prise loin "
                    "des repas peut provoquer une variation glycémique : la prendre avec une protéine et "
                    "l'intégrer au plan alimentaire défini avec le soignant.",
        options=["Collation matin : 1 banane + 20 g d'arachides grillées.",
                 "Fin de repas : 1 orange ou 150 g de papaye.",
                 "Après-midi : 150 g d'ananas + 1 yaourt non sucré."]),
    associations=["Arachides grillées", "Œuf dur", "Yaourt non sucré", "Lait non sucré", "Eau",
                  "Autres fruits de saison"],
    precautions=[
        "Jus de fruits même « naturels » = sucres libres (OMS) : à limiter, jamais en remplacement de "
        "l'eau.",
        "Fruits séchés ou confits : sucres concentrés, très petite quantité.",
        "Diabète gestationnel : répartir les fruits dans la journée.",
        "Fruits abîmés, moisis ou coupés vendus à l'air libre depuis des heures : ne pas consommer.",
    ],
    variantes="Fruits crus entiers, salade de fruits sans sucre, fruits braisés (banane, ananas), compote maison "
              "sans sucre ajouté. Version calculée : fruit cru entier, une portion au choix par personne.",
    image="fruits_portions.jpg",
),

# ---------------------------------------------------------------- 28
dict(
    id="arachides_grillees", num=28,
    note_lipides="l'arachide est un oléagineux : 70 % de son énergie vient des lipides. C'est pourquoi la portion est fixée à 50 g (repère officiel béninois) et non à volonté.", categorie="collations", cat_label="Collations",
    nom="Arachides grillées (collation protéinée)",
    nom_local="Arachides grillées · « groundnut » · Nkui (selon les zones)",
    zone="Tout le Bénin",
    origine="L'arachide est cultivée dans tout le Bénin et vendue grillée dans la rue, en cornet. Le Guide "
            "alimentaire du Bénin retient 50 g d'arachides grillées (1/3 de bol) comme portion de référence. "
            "La table FAO/INFOODS 2010 donne pour l'arachide séchée crue : 578 kcal, 24,1 g de protéines, "
            "45 g de lipides et 6,2 g de fibres pour 100 g.",
    presentation="Une collation à moins de 100 F CFA, riche en protéines, en fibres et en bons lipides, qui "
                 "rassasie durablement et ne fait pas monter la glycémie rapidement. Son seul défaut : on en "
                 "mange trop facilement, car elle est délicieuse. D'où la portion mesurée au tiers de bol.",
    phrase="50 g d'arachides = 1/3 de bol = 290 kcal. Le cornet entier, c'est trois portions.",
    portions=4, temps_prep=5, temps_cuisson=12, cout=1, difficulte=1, sans_frigo=True,
    ingredients=[
        dict(nom="Arachides décortiquées (avec ou sans peau rouge)", g=200,
             mesure="4 portions de 50 g (1/3 de bol chacune)", etat="crues, sèches", ref="06_010"),
        dict(nom="Sel (facultatif)", g=1, mesure="1/4 de cuillère à café pour l'ensemble", etat="—", ref="SEL"),
        dict(nom="Piment en poudre (facultatif)", g=2, mesure="1/2 cuillère à café", etat="sec", ref="PIMENT"),
    ],
    poids_total_cuit_g=200,
    hypothese_rendement="Grillage à sec : perte de poids négligeable (< 3 %). Total 200 g, soit 50 g par "
                        "personne.",
    etapes=[
        "Trier les arachides : retirer les grains moisis, ratatinés ou décolorés (risque d'aflatoxines).",
        "Chauffer une poêle épaisse à sec, à feu doux, sans huile.",
        "Verser les arachides et remuer continuellement pendant 8 à 12 minutes.",
        "Elles sont prêtes quand la peau se détache facilement et que l'odeur de grillé apparaît. Elles "
        "continuent de cuire hors du feu : les retirer légèrement avant la couleur désirée.",
        "Étaler sur une assiette pour refroidir. Saler et pimenter si désiré.",
        "Conserver dans un bocal ou un sachet fermé, à l'abri de l'humidité, 1 à 2 semaines.",
    ],
    technique_cuisson="Grillage à sec à feu doux sous agitation continue : aucun ajout de matière grasse, "
                      "développement des arômes par réaction de Maillard.",
    conseils=[
        "Feu doux impératif : à feu vif, l'extérieur brûle avant que l'intérieur ne grille.",
        "Mesurer la portion avant de commencer à manger : 50 g dans un bol, et ranger le reste.",
        "Les arachides bouillies (arachides fraîches cuites dans leur coque) sont une alternative encore plus "
        "simple, moins denses en énergie par volume.",
        "Ne jamais consommer d'arachides moisies, amères ou à l'odeur de rance.",
    ],
    adaptations=[
        "Portion mesurée à 50 g (1/3 de bol) : c'est l'adaptation principale — l'arachide n'est pas à éviter, "
        "elle est à compter.",
        "Grillage maison sans sel ni huile : contrairement aux arachides de rue souvent très salées.",
        "Associer à un fruit pour une collation complète (protéines + lipides + fibres + vitamine C).",
    ],
    portion_repere=dict(g=50, mesure="1/3 de bol (250 ml) ou 1 petite poignée bombée",
        texte="Repère à individualiser : 50 g correspondent exactement à la portion de référence du Guide "
              "alimentaire du Bénin pour les arachides grillées."),
    assiette=dict(
        intro="Ce n'est pas un repas : c'est une collation qui complète une journée.",
        feculent="Pas de féculent dans cette collation : elle accompagne un fruit, ou se prend à distance d'un "
                 "repas.",
        legumes="Aucun ; associer un fruit ou un légume cru (tomate, concombre).",
        proteine="50 g d'arachides ≈ 12 g de protéines végétales.",
        mg="50 g d'arachides ≈ 22 g de lipides : c'est déjà l'apport en matière grasse d'un repas. Ne pas "
           "ajouter d'huile dans le repas qui suit immédiatement.",
        precautions="Densité énergétique très élevée : 290 kcal pour 50 g. En cas de surpoids, prendre 25 à "
                    "30 g plutôt que 50 g.",
        options=["Collation complète : 30 g d'arachides + 1 banane.",
                 "Collation salée : 50 g d'arachides + 1 tomate crue + piment.",
                 "Collation sans arachide : 30 g de noix de cajou ou 50 g de voandzou bouilli."]),
    associations=["Fruits de saison", "Bouillie de maïs (koko)", "Attiéké", "Tomate crue", "Eau",
                  "Infusion de gingembre non sucrée"],
    precautions=[
        "Allergie à l'arachide : contre-indication absolue.",
        "Aflatoxines : arachides propres, sèches, non moisies ; trier avant grillage.",
        "Densité énergétique : à compter dans le total quotidien des matières grasses.",
        "Arachides de rue très salées : prudence en cas d'hypertension.",
    ],
    variantes="Arachides grillées salées ou pimentées, arachides bouillies en coque, arachides en pâte (pour "
              "sauces), arachides enrobées de sucre (à éviter), beurre d'arachide maison. Version calculée : "
              "arachides grillées à sec, non salées, 50 g par portion.",
    image="arachides_grillees.jpg",
),

# ---------------------------------------------------------------- 29
dict(
    id="banane_rotie", num=29, categorie="desserts", cat_label="Desserts",
    nom="Banane rôtie à la cannelle (dessert sans sucre ajouté)",
    nom_local="Banane rôtie · « banana » braisée",
    zone="Tout le Bénin",
    origine="La banane est disponible toute l'année sur les marchés béninois. La table FAO/INFOODS 2010 donne "
            "pour la banane fruit crue : 100 kcal, 1,3 g de protéines, 22,2 g de glucides et 1,9 g de fibres "
            "pour 100 g. Rôtie, elle développe ses arômes par caramélisation naturelle de ses propres sucres, "
            "sans aucun ajout.",
    presentation="Un dessert qui ne coûte presque rien, se prépare en 10 minutes, et répond à l'envie de sucré "
                 "sans sucres libres ajoutés. La chaleur concentre le goût : une banane rôtie paraît bien plus "
                 "sucrée qu'une banane crue, alors qu'elle contient exactement les mêmes sucres.",
    phrase="Le sucre ajouté est facultatif. Le goût sucré, non.",
    portions=4, temps_prep=5, temps_cuisson=12, cout=1, difficulte=1, sans_frigo=True,
    ingredients=[
        dict(nom="Bananes mûres mais fermes", g=450, mesure="4 bananes moyennes (≈ 110 g pulpe chacune)", etat="crues",
             ref="05_003"),
        dict(nom="Cannelle en poudre (ou vanille locale, ou muscade)", g=2, mesure="1 cuillère à café", etat="sèche",
             ref="MENTHE"),
        dict(nom="Jus de citron", g=10, mesure="2 cuillères à café", etat="frais", ref="05_014"),
        dict(nom="Sucre (facultatif — la recette de référence n'en met pas)", g=0,
             mesure="0 g ; au maximum 1 cuillère à café par personne si vraiment nécessaire", etat="—", ref="13_002"),
    ],
    poids_total_cuit_g=440,
    hypothese_rendement="Perte d'eau d'environ 5 % à la cuisson. Total ≈ 440 g, soit 110 g par personne "
                        "(1 banane).",
    etapes=[
        "Préchauffer le four à 180 °C, ou préparer une poêle antiadhésive, ou un gril à braises douces.",
        "Peler les bananes, les couper en deux dans la longueur ou en tronçons biseautés.",
        "Les disposer dans un plat, arroser de jus de citron et saupoudrer de cannelle.",
        "Rôtir 10 à 12 minutes au four (ou 3 à 4 minutes par face à la poêle), jusqu'à ce que les bords "
        "caramélisent légèrement.",
        "Servir tiède, nature, ou avec 2 cuillères à soupe de yaourt non sucré.",
    ],
    technique_cuisson="Rôtissage à chaleur sèche : les sucres naturellement présents dans la banane se "
                      "caramélisent en surface, ce qui donne une perception sucrée intense sans aucun ajout.",
    conseils=[
        "Choisir des bananes mûres mais encore fermes : trop mûres, elles s'écrasent à la cuisson.",
        "Le citron empêche le noircissement et apporte une note acidulée qui renforce la perception sucrée.",
        "Version sans four : poêle antiadhésive très chaude, sans matière grasse, ou braises douces avec une "
        "grille.",
        "Servir tiède : la perception du sucré est plus forte à température tiède qu'à froid.",
    ],
    adaptations=[
        "Aucun sucre ajouté : c'est tout l'intérêt du dessert.",
        "Épices (cannelle, vanille, muscade) à la place du sucre : elles entretiennent l'illusion du dessert "
        "sucré.",
        "Portion : 1 banane par personne, à intégrer dans le total de fruits de la journée.",
        "Accompagnement protéiné (yaourt non sucré, arachides) pour ralentir l'absorption des sucres.",
    ],
    portion_repere=dict(g=110, mesure="1 banane rôtie (≈ 110 g de pulpe)",
        texte="Repère à individualiser : 1 banane moyenne (75 g selon le Guide alimentaire du Bénin, 110 g ici "
              "pour une banane de taille moyenne supérieure) compte comme une portion de fruit. À intégrer dans "
              "les 2 à 3 portions de fruits quotidiennes, pas en plus."),
    assiette=dict(
        intro="C'est un dessert, pas un repas : il vient après un plat, ou en collation accompagnée.",
        feculent="La banane apporte ≈ 25 g de glucides : elle compte comme fruit et non comme féculent, mais si "
                 "le repas a déjà été riche en féculents, prendre une demi-banane.",
        legumes="Sans objet ; le repas principal doit avoir apporté ses légumes.",
        proteine="Associer 125 g de yaourt non sucré, ou 20 g d'arachides grillées, ou 1 œuf dur dans la "
                 "journée.",
        mg="Aucune matière grasse ajoutée.",
        precautions="Dessert sucré par nature : à prendre en fin de repas plutôt qu'isolément, et à comptabiliser "
                    "dans les fruits de la journée. En cas d'hyperglycémie marquée, préférer un fruit moins "
                    "dense (papaye, pastèque) et en parler au soignant.",
        options=["Dessert express : banane rôtie nature.",
                 "Dessert complet : banane rôtie + 125 g de yaourt non sucré.",
                 "Dessert de fête : salade de banane-ananas-papaye rôtie à la cannelle, sans sucre."]),
    associations=["Yaourt non sucré", "Lait non sucré", "Arachides grillées", "Ananas", "Cannelle", "Citron",
                  "Infusion non sucrée"],
    precautions=[
        "Compter la banane dans les portions de fruits de la journée, pas en supplément.",
        "Banane très mûre : sucres plus élevés, index glycémique légèrement supérieur.",
        "Ne pas transformer ce dessert en collation répétée dans la journée.",
    ],
    variantes="Banane rôtie, banane braisée en brochette, banane au four avec cannelle, salade de fruits rôtis, "
              "banane flambée (à éviter : alcool et sucre). Version calculée : banane rôtie nature à la "
              "cannelle, sans sucre ajouté.",
    image="banane_rotie.jpg",
),

# ---------------------------------------------------------------- 30
dict(
    id="bissap_peu_sucre", num=30, categorie="boissons", cat_label="Boissons",
    nom="Bissap peu sucré (infusion d'oseille de Guinée)",
    nom_local="Bissap · Tsobo (haoussa) · Jus d'oseille de Guinée (Hibiscus sabdariffa)",
    zone="Tout le Bénin et toute l'Afrique de l'Ouest",
    origine="Le bissap est l'infusion des calyces séchés d'Hibiscus sabdariffa, bue froide ou tiède dans toute "
            "l'Afrique de l'Ouest, souvent vendue en sachet dans la rue. Sa version traditionnelle est très "
            "sucrée : il n'est pas rare qu'un litre de bissap de rue contienne 100 à 150 g de sucre, soit 25 à "
            "37 g par verre de 250 ml — l'équivalent de la moitié à la totalité du repère quotidien de sucres "
            "libres de l'OMS en un seul verre.",
    presentation="Le bissap est une excellente boisson : sans caféine, colorée, acidulée, très bon marché, et "
                 "plus intéressante qu'un soda. Son problème est unique et facile à corriger : le sucre. Cette "
                 "version divise par cinq le sucre habituel sans perdre le goût, grâce à la menthe, au gingembre "
                 "et au citron.",
    phrase="Un verre de bissap de rue peut contenir autant de sucre que deux morceaux... ou que huit.",
    portions=8, temps_prep=10, temps_cuisson=15, cout=1, difficulte=1, sans_frigo=False,
    ingredients=[
        dict(nom="Calyces séchés d'oseille de Guinée (bissap)", g=40,
             mesure="2 grandes poignées (≈ 40 g)", etat="secs", ref="BISSAP"),
        dict(nom="Eau", g=2000, mesure="8 bols (2 L)", etat="—", ref="EAU"),
        dict(nom="Sucre", g=40, mesure="3 cuillères à soupe et 1/3 (5 g par verre)", etat="—", ref="13_002"),
        dict(nom="Menthe fraîche ou séchée", g=5, mesure="1 petite poignée de feuilles", etat="fraîche", ref="MENTHE"),
        dict(nom="Gingembre frais", g=10, mesure="1 cuillère à soupe râpée", etat="frais", ref="GINGEMBRE"),
        dict(nom="Jus de citron (facultatif)", g=20, mesure="1 cuillère à soupe et 1/2", etat="frais", ref="05_014"),
        dict(nom="Vanille locale ou fleur d'oranger (facultatif)", g=2, mesure="1/2 cuillère à café", etat="—",
             ref="MENTHE"),
    ],
    poids_total_cuit_g=1720,
    hypothese_rendement="2 L d'eau infusés avec 40 g de calyces séchés et 40 g de sucre : l'infusion à couvert "
                        "puis le filtrage (les calyces gorgés d'eau ne sont pas consommés) et l'évaporation "
                        "laissent ≈ 1 720 g de boisson, soit 8 verres « bamboo » de 215 ml. Chaque verre "
                        "contient donc exactement 5 g de sucre ajouté.",
    etapes=[
        "Rincer rapidement les calyces de bissap à l'eau froide pour retirer la poussière.",
        "Porter 2 L d'eau à ébullition avec le gingembre râpé.",
        "Couper le feu, ajouter les calyces et la menthe, couvrir et laisser infuser 15 minutes.",
        "Filtrer à travers une passoire fine ou un linge propre.",
        "Ajouter le sucre pendant que la boisson est encore chaude (il se dissout mieux), remuer.",
        "Laisser refroidir, puis réfrigérer ou placer dans une glacière. Ajouter le jus de citron au moment de "
        "servir.",
        "Servir très frais, dans un verre de 215 à 250 ml.",
    ],
    technique_cuisson="Infusion à chaud hors du feu, puis filtration. L'infusion trop longue ou bouillie donne "
                      "de l'amertume : 15 minutes suffisent.",
    conseils=[
        "Goûter avant de sucrer : l'acidité du bissap donne l'impression qu'il manque du sucre, alors que la "
        "menthe et le gingembre équilibrent la boisson.",
        "Réduire progressivement : passer de 10 g à 5 g puis à 2 g de sucre par verre en quelques semaines "
        "réhabitue le goût.",
        "Le bissap se conserve 48 h au frais. Sans réfrigérateur, préparer la quantité du jour et la garder "
        "dans un récipient fermé, à l'ombre, dans l'eau fraîche.",
        "Version non sucrée : elle existe et se vend ; c'est la meilleure option au quotidien.",
    ],
    adaptations=[
        "Sucre : 5 g par verre (40 g pour 2 L) contre 25 à 37 g par verre dans la version de rue. Cela ramène "
        "l'apport en sucres libres à 5 g par verre, soit 10 % du repère quotidien maximal de l'OMS (50 g).",
        "Aromatisation par menthe, gingembre, citron et vanille : le goût reste festif.",
        "Version totalement sans sucre possible : à proposer en priorité aux personnes dont la glycémie est "
        "mal équilibrée.",
        "Ne pas remplacer le sucre par des édulcorants de façon systématique : l'OMS recommande de réduire les "
        "goûts sucrés plutôt que de les entretenir.",
    ],
    portion_repere=dict(g=215, mesure="1 verre « bamboo » (215 ml)",
        texte="Repère à individualiser : 1 à 2 verres par jour maximum pour la version à 5 g de sucre ; "
              "illimité pour la version non sucrée. L'eau reste la boisson de référence."),
    assiette=dict(
        intro="Une boisson ne remplace ni l'eau ni un aliment : elle accompagne un repas.",
        feculent="Sans objet. Attention : un verre de bissap sucré accompagne souvent un plat déjà riche en "
                 "glucides ; le sucre de la boisson s'ajoute à celui du repas.",
        legumes="Sans objet.",
        proteine="Sans objet. Le bissap n'apporte pas de protéines.",
        mg="Aucune.",
        precautions="Le sucre des boissons est absorbé rapidement : chez une personne sous insuline, un verre "
                    "de bissap très sucré pris isolément provoque une élévation glycémique rapide. Préférer la "
                    "version non sucrée ou la prendre pendant le repas.",
        options=["Repas de fête : bissap à 5 g de sucre + plat principal + salade.",
                 "Tous les jours : bissap non sucré à la menthe et au gingembre, ou eau.",
                 "Collation : bissap non sucré + 30 g d'arachides grillées."]),
    associations=["Repas de fête", "Poisson braisé", "Attiéké", "Riz au gras", "Arachides grillées", "Eau"],
    precautions=[
        "Boisson de rue : propreté du contenant, glaçons d'origine incertaine, exposition au soleil.",
        "Le bissap colore les dents, effet légèrement diurétique : boire de l'eau en parallèle.",
        "Hibiscus et certains médicaments (dont antihypertenseurs) : en parler au soignant avant une "
        "consommation quotidienne importante.",
        "Calyces séchés non tabulés : énergie = sucre ajouté seulement (hypothèse déclarée).",
    ],
    variantes="Bissap sucré de rue, bissap non sucré, bissap à la menthe, au gingembre, à la vanille, à la "
              "fleur d'oranger, bissap glacé, bissap fermenté. Version calculée : infusion de 40 g de calyces "
              "dans 2 L d'eau, 40 g de sucre, menthe et gingembre.",
    image="bissap.jpg",
),
]
