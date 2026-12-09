# -*- coding: utf-8 -*-
"""Recettes 11 à 20 — MON ASSIETTE, MON DIABÈTE (contenu validé, ÉTAPE 4)."""

RECETTES_2 = [

# ---------------------------------------------------------------- 11
dict(
    id="patate_douce_feuilles", num=11, categorie="tubercules", cat_label="Plats à base de tubercules",
    nom="Patate douce à chair jaune et sauce aux feuilles vertes",
    nom_local="Patate douce (français local) · Sauce gboma/crincrin",
    zone="Tout le Bénin ; abondante en saison sèche et sur les marchés du sud",
    origine="La patate douce est cultivée dans plusieurs communes du Bénin et se vend à bas prix en saison. "
            "Les variétés à chair jaune ou orange sont particulièrement intéressantes : la table FAO/INFOODS "
            "2010 indique pour la patate douce à chair jaune crue une teneur en provitamine A nettement "
            "supérieure à celle des variétés blanches. Le Guide alimentaire du Bénin retient 185 à 200 g de "
            "patate douce cuite comme une portion (1 bol).",
    presentation="C'est l'un des féculents les moins chers du marché, et l'un des plus intéressants : plus de "
                 "fibres que le riz blanc, une densité énergétique plus faible que le gari ou la farine de maïs, "
                 "et de la provitamine A dans les variétés jaunes. Bouillie ou cuite à la braise avec une sauce "
                 "de feuilles, elle constitue un repas complet pour quelques centaines de francs.",
    phrase="100 g de patate douce bouillie : 106 kcal. 100 g de gari sec : 337 kcal.",
    portions=4, temps_prep=20, temps_cuisson=35, cout=1, difficulte=1, sans_frigo=False,
    ingredients=[
        dict(nom="Patates douces à chair jaune bouillies", g=830,
             mesure="4 patates moyennes (1 kg brut, ≈ 840 g épluchées, ≈ 830 g bouillies)",
             etat="cuites à l'eau, égouttées", ref="02_014"),
        dict(nom="Eau de cuisson", g=1500, mesure="6 bols", etat="—", ref="EAU"),
        dict(nom="Feuilles vertes (gboma/amarante ou crincrin)", g=400,
             mesure="13 bols de feuilles lavées effeuillées (60 g ≈ 2 bols)", etat="crues, lavées", ref="T5"),
        dict(nom="Tomates fraîches", g=250, mesure="5 tomates moyennes", etat="crues", ref="04_021"),
        dict(nom="Oignon", g=100, mesure="1 oignon moyen", etat="cru", ref="04_018"),
        dict(nom="Huile de palme rouge", g=20, mesure="1 cuillère à soupe et 1 cuillère à café", etat="—", ref="11_004"),
        dict(nom="Afitin", g=12, mesure="1 cuillère à soupe et 1/4", etat="sec", ref="06_014"),
        dict(nom="Poisson fumé émietté", g=40, mesure="1 petite poignée", etat="fumé", ref="T4"),
        dict(nom="Piment", g=6, mesure="1 petit piment", etat="cru", ref="PIMENT"),
        dict(nom="Sel", g=2, mesure="1/2 cuillère à café rase", etat="—", ref="SEL"),
    ],
    poids_total_cuit_g=1780,
    eau_egouttee_g=1500,
    hypothese_rendement="840 g de patate douce épluchée bouillie → ≈ 830 g cuite (légère perte d'eau) ; les "
                        "1 500 g d'eau de cuisson sont égouttés. La composition utilisée est celle de la patate "
                        "douce à chair jaune BOUILLIE (FAO/INFOODS 2010, code 02_014), qui intègre déjà les "
                        "pertes hydrosolubles. Sauce de "
                        "feuilles : 400 g de feuilles crues tombent fortement à la cuisson (elles contiennent "
                        "85 % d'eau) ; avec tomate, oignon, poisson et huile, ≈ 950 g de sauce. Total ≈ 1 800 g, "
                        "soit 450 g par personne.",
    etapes=[
        "Laver les patates douces. Les peler ou les cuire avec la peau (la peau se retire facilement après "
        "cuisson et limite les pertes de nutriments).",
        "Couper en gros tronçons et cuire à l'eau bouillante peu salée 15 à 20 minutes : la pointe du couteau "
        "doit entrer facilement sans que la chair se défasse.",
        "Égoutter immédiatement : une patate douce laissée dans l'eau chaude devient pâteuse.",
        "FEUILLES : laver à trois eaux, retirer les tiges dures, ciseler finement.",
        "Chauffer l'huile, faire revenir l'oignon émincé 3 minutes, ajouter la tomate écrasée et le piment, "
        "cuire 8 minutes.",
        "Ajouter l'afitin, le poisson fumé, le sel et 150 ml d'eau. Cuire 5 minutes.",
        "Ajouter les feuilles ciselées, mélanger, couvrir et cuire 6 à 8 minutes seulement : les feuilles doivent "
        "tomber mais rester vertes.",
        "Servir la patate douce nappée de sauce aux feuilles.",
    ],
    technique_cuisson="Patate douce : cuisson à l'eau, départ eau bouillante, temps court. Feuilles : ajout en "
                      "fin de cuisson avec très peu d'eau, à couvert, 6 à 8 minutes. Aucun blanchiment préalable : "
                      "l'amarante et le crincrin sont tendres et cuisent directement dans la sauce.",
    conseils=[
        "Choisir des patates douces fermes, sans meurtrissures ni germination.",
        "Les variétés à chair jaune/orange sont plus riches en provitamine A que les blanches : les privilégier "
        "quand elles sont disponibles.",
        "Conserver les patates douces dans un endroit sec, aéré et sombre, jamais au réfrigérateur (le froid "
        "altère la texture et le goût).",
        "Une cuisson à la braise (patate entière dans la cendre) est également excellente et ne demande aucun "
        "ustensile.",
    ],
    adaptations=[
        "Cuisson à l'eau ou à la braise plutôt qu'en friture : la patate douce frite absorbe 10 à 15 g d'huile "
        "par portion.",
        "Sauce aux feuilles en quantité généreuse (100 g de feuilles par personne) : le volume de l'assiette "
        "augmente sans augmenter les glucides.",
        "Huile mesurée : 5 g par personne.",
        "Le poisson fumé est utilisé comme condiment (10 g par personne) et non comme plat : c'est suffisant "
        "pour le goût et cela limite le sodium.",
    ],
    portion_repere=dict(g=445, mesure="1 assiette : 208 g de patate douce cuite (1 bol) + 238 g de sauce aux feuilles",
        texte="Repère à individualiser : 185 à 200 g de patate douce cuite = 1 portion du Guide alimentaire du "
              "Bénin. La portion calculée (210 g) reste proche du repère officiel et convient à la plupart des "
              "adultes ; à réduire pour une personne sédentaire de petite taille."),
    assiette=dict(
        intro="Féculent, légumes et un peu de protéine : l'assiette est presque complète.",
        feculent="208 g de patate douce cuite ≈ 54 g de glucides (dont 5 g de fibres). Ne pas ajouter de pain, "
                 "de gari ou de pâte.",
        legumes="240 g de sauce, dont environ 100 g de feuilles vertes et 60 g de tomate-oignon : excellent "
                "apport de provitamine A, de calcium et de fer végétal.",
        proteine="10 g de poisson fumé + 4 g de feuilles ≈ 8 à 10 g de protéines. Compléter avec 1 œuf bouilli "
                 "ou 100 g de niébé pour atteindre 15 g.",
        mg="1 cuillère à café et 1/2 à 2 cuillères à café d'huile rouge par personne.",
        precautions="La patate douce a une charge glycémique modérée mais réelle : elle compte comme féculent, "
                    "pas comme légume. Pour la vitamine C des feuilles, la cuisson doit rester courte.",
        options=["Option complète : patate douce + sauce aux feuilles + 1 œuf bouilli.",
                 "Option végétale : patate douce + sauce gboma à l'afitin + 140 g de niébé.",
                 "Option sans feu : patate douce cuite à la braise + salade tomate-oignon + poisson fumé."]),
    associations=["Œuf bouilli", "Niébé cuit", "Avocat", "Salade verte", "Orange ou goyave (vitamine C pour le fer)"],
    precautions=[
        "Sel : ≈ 280 mg de sodium par portion (0,71 g de sel, 14 % du repère OMS), minimum ; 1 cube (10 "
        "g) = +390 mg.",
        "Patates douces à taches noires ou odeur de moisi : ne pas consommer.",
        "Ajouter une source de vitamine C (tomate crue, orange, goyave) pour absorber le fer des "
        "feuilles.",
        "Néphropathie avec restriction potassique : feuilles + patate douce = potassium, voir soignant.",
    ],
    variantes="Patate douce bouillie, à la braise, frite, en purée ; variétés blanches, jaunes, orangées ou "
              "violettes ; sauce aux feuilles de manioc, de gboma, de crincrin ou de haricot. Version calculée : "
              "patate douce à chair jaune bouillie, sauce gboma au poisson fumé et afitin.",
    image="patate_douce_feuilles.jpg",
),

# ---------------------------------------------------------------- 12
dict(
    id="plantain_poisson_braise", num=12, categorie="tubercules", cat_label="Plats à base de tubercules",
    nom="Plantain mûr bouilli et poisson braisé",
    nom_local="Plantain mûr (« makabo » selon les zones) · Poisson braisé · Sauce piment",
    zone="Sud-Bénin (littoral, Ouémé, Plateau, Mono, Couffo)",
    origine="Le plantain mûr est consommé bouilli, frit (alloco/dodo) ou braisé dans tout le sud du Bénin. La "
            "table FAO/INFOODS 2010 distingue le plantain mûr cru (149 kcal/100 g) du plantain mûr bouilli "
            "(156 kcal/100 g). Le poisson braisé — maquereau, carpe, tilapia, capitaine — est la protéine la "
            "plus servie avec ce plat.",
    presentation="Le même aliment, deux destins nutritionnels : bouilli, le plantain mûr reste à environ "
                 "150 kcal pour 100 g ; frit en alloco, il monte souvent au-delà de 250 kcal pour 100 g, "
                 "l'huile de friture étant fréquemment réutilisée. Cette fiche propose la version bouillie, "
                 "avec un poisson braisé sans matière grasse ajoutée et une sauce piment-tomate fraîche.",
    phrase="Le plantain frit n'est pas interdit : il est à compter autrement.",
    portions=4, temps_prep=25, temps_cuisson=35, cout=2, difficulte=2, sans_frigo=False,
    ingredients=[
        dict(nom="Plantains mûrs bouillis (jaune tacheté)", g=790,
             mesure="4 plantains moyens (1,2 kg brut, ≈ 780 g de pulpe, ≈ 790 g bouillie)",
             etat="cuits à l'eau, égouttés", ref="02_008"),
        dict(nom="Eau de cuisson", g=1500, mesure="6 bols", etat="—", ref="EAU"),
        dict(nom="Poisson frais entier (maquereau/chinchard ou carpe)", g=520,
             mesure="2 poissons de 800 g (chair ≈ 520 g)", etat="cru, partie comestible", ref="09_003"),
        dict(nom="Tomates fraîches (sauce piment)", g=250, mesure="5 tomates moyennes", etat="crues", ref="04_021"),
        dict(nom="Oignon", g=100, mesure="1 oignon moyen", etat="cru", ref="04_018"),
        dict(nom="Piment frais", g=15, mesure="2 petits piments", etat="cru", ref="PIMENT"),
        dict(nom="Huile (pour la sauce piment)", g=12, mesure="2 cuillères à café et 1/2", etat="—", ref="11_003"),
        dict(nom="Jus de citron", g=30, mesure="2 cuillères à soupe", etat="frais", ref="05_014"),
        dict(nom="Ail", g=10, mesure="2 gousses", etat="cru", ref="AIL"),
        dict(nom="Sel", g=4, mesure="1 cuillère à café rase", etat="—", ref="SEL"),
        dict(nom="Cube d'assaisonnement (facultatif — la version de référence n'en met pas)", g=0,
             mesure="0 ; un cube de 10 g ajouterait 1 560 mg de sodium à la marmite", etat="—", ref="CUBE"),
    ],
    poids_total_cuit_g=1550,
    eau_egouttee_g=1500,
    hypothese_rendement="780 g de pulpe de plantain bouillie → ≈ 790 g cuite ; les 1 500 g d'eau de cuisson sont "
                        "égouttés (la composition utilisée est celle du plantain mûr BOUILLI, FAO/INFOODS 2010 "
                        "code 02_008). Poisson braisé : 520 g de chair crue perdent environ 25 % d'eau au "
                        "braisage → ≈ 390 g cuits. Sauce piment crue ≈ 370 g. Total servi ≈ 1 550 g, soit 388 g "
                        "par personne.",
    etapes=[
        "PLAN : préparer la marinade du poisson d'abord (elle repose pendant la cuisson du plantain).",
        "Écraser l'ail, 1/2 oignon, le piment, le jus de citron et la moitié du sel. Inciser les poissons "
        "des deux côtés et les enduire de marinade, y compris à l'intérieur. Laisser reposer 15 minutes.",
        "Cuire les plantains : laver, couper en tronçons de 4 à 5 cm (avec ou sans peau), plonger dans l'eau "
        "bouillante salée et cuire 12 à 18 minutes selon la maturité. Ils sont cuits quand la chair est tendre "
        "et translucide, sans se défaire.",
        "Égoutter et réserver au chaud.",
        "BRAISER : chauffer le gril ou le braisier. Poser les poissons et cuire 8 à 12 minutes par face, à "
        "distance des flammes pour éviter de carboniser la peau.",
        "SANS GRIL : cuire le poisson à la poêle antiadhésive très chaude, sans huile ajoutée, ou au four.",
        "SAUCE PIMENT : écraser grossièrement les tomates, le reste d'oignon et le piment. Mélanger avec l'huile "
        "et une pincée de sel. Ne pas cuire : la sauce reste fraîche et croquante.",
        "Servir : 3 à 4 tronçons de plantain, 1/4 de poisson, 2 à 3 cuillères à soupe de sauce piment.",
    ],
    technique_cuisson="Plantain : cuisson à l'eau bouillante. Poisson : braisage à chaleur sèche, sans matière "
                      "grasse ajoutée — la graisse du poisson fond et s'écoule. Sauce : crue, non cuite, ce qui "
                      "préserve la vitamine C de la tomate.",
    conseils=[
        "Le plantain bien mûr (peau jaune tachetée de noir) est plus sucré et cuit plus vite ; le plantain vert "
        "est plus ferme et se comporte comme un féculent neutre.",
        "Ne pas piquer le poisson avant le braisage : le jus s'échappe et la chair sèche.",
        "Une peau légèrement grillée est appétissante ; une peau carbonisée ne l'est pas et contient des "
        "composés indésirables : retirer les parties noircies.",
        "Sans braisier, le four ou une poêle très chaude donnent un résultat proche.",
    ],
    adaptations=[
        "Bouilli plutôt que frit : économie de 10 à 15 g d'huile par portion, soit 90 à 135 kcal.",
        "Poisson braisé plutôt que frit : aucune huile absorbée, et la sauce piment apporte le goût.",
        "Sauce piment crue avec seulement 3 g d'huile par personne : c'est la sauce, pas l'huile, qui parfume.",
        "Portion de plantain : 195 g par personne, soit l'équivalent du repère « tubercules » du guide béninois.",
    ],
    portion_repere=dict(g=388, mesure="1 assiette : 198 g de plantain cuit (≈ 1 bol) + 98 g de poisson braisé + 92 g de sauce piment",
        texte="Repère à individualiser. 185 à 200 g de féculent cuit = 1 portion selon le Guide alimentaire du "
              "Bénin ; 100 g de poisson ≈ 15 à 20 g de protéines, soit la portion officielle de protéine."),
    assiette=dict(
        intro="Féculent + protéine + sauce : il manque des légumes en quantité. C'est le seul point à compléter.",
        feculent="198 g de plantain cuit ≈ 1 bol ≈ 71 g de glucides (dont 5 g de fibres).",
        legumes="La sauce piment apporte 90 g de tomate-oignon crus. Ajouter impérativement une crudité ou un "
                "légume vapeur (150 g) : concombre, carotte râpée, chou émincé au citron, ou gombo vapeur.",
        proteine="100 g de poisson braisé ≈ 20 g de protéines : portion suffisante.",
        mg="3 g d'huile dans la sauce par personne. Aucune huile de friture.",
        precautions="Si vous remplacez le plantain bouilli par de l'alloco, comptez-le comme féculent ET comme "
                    "matière grasse : la portion doit alors être réduite de moitié et le reste du repas allégé.",
        options=["Option complète : plantain bouilli + poisson braisé + salade de chou-carotte au citron.",
                 "Option économique : plantain bouilli + 2 œufs + sauce piment + tomate crue.",
                 "Option alloco maîtrisée : 100 g d'alloco (frit, égoutté sur papier) + 200 g de légumes + "
                 "poisson braisé."]),
    associations=["Salade de chou et carotte au citron", "Concombre", "Avocat", "Gombo vapeur",
                  "Sauce piment-tomate crue", "Eau"],
    precautions=[
        "Sel : ≈ 480 mg de sodium par portion (1,22 g de sel, 24 % du repère OMS de 5 g par jour) ; 1 "
        "cube (10 g) ajouté = +390 mg.",
        "Alloco de rue : huile souvent réutilisée — occasionnel, petite portion, jamais avec un autre "
        "plat frit le même jour.",
        "Poisson braisé : retirer les parties carbonisées.",
        "Gastrite, brûlures : réduire le piment.",
    ],
    variantes="Plantain bouilli, alloco (frit), plantain braisé, plantain en sauce ; poisson braisé, frit, en "
              "sauce claire ; sauce piment crue ou cuite. Version calculée : plantain mûr bouilli, poisson "
              "braisé, sauce piment crue à 12 g d'huile pour 4.",
    image="plantain_poisson.jpg",
),

# ---------------------------------------------------------------- 13
dict(
    id="niebe_sauce_tomate", num=13, categorie="legumineuses", cat_label="Plats à base de légumineuses",
    nom="Niébé en sauce tomate (haricots à la béninoise)",
    nom_local="Niébé / « beans » · Ayi (fon) · Hèvi",
    zone="Tout le Bénin ; très consommé dans le nord et dans les marchés urbains",
    origine="Le niébé (Vigna unguiculata) est la légumineuse de base de l'Afrique de l'Ouest. Le Guide "
            "alimentaire du Bénin retient 140 g de niébé cuit (1/2 bol) comme une portion de protéine végétale, "
            "et 50 g de voandzou (1/5 de bol). La table FAO/INFOODS 2010 donne pour le niébé sec : 335 kcal, "
            "21,1 g de protéines, 10,6 g de fibres et 7,8 mg de fer pour 100 g.",
    presentation="Le niébé est le meilleur rapport protéines-prix du marché béninois : un plat sans viande, "
                 "riche en fibres et en fer végétal, qui rassasie longtemps et fait monter la glycémie "
                 "lentement. Servi avec une petite portion de féculent, c'est l'un des repas les plus "
                 "intéressants pour une personne diabétique à budget serré.",
    phrase="140 g de niébé cuit = 12 g de protéines + 6 g de fibres, pour moins de 150 F CFA.",
    portions=4, temps_prep=20, temps_cuisson=60, cout=1, difficulte=1, sans_frigo=False,
    ingredients=[
        dict(nom="Niébé sec (haricots à œil noir)", g=300, mesure="1 bol et 2/3 (≈ 420 ml)", etat="cru, sec", ref="03_004"),
        dict(nom="Eau de cuisson", g=1500, mesure="6 bols", etat="—", ref="EAU"),
        dict(nom="Tomates fraîches", g=400, mesure="8 tomates moyennes", etat="crues", ref="04_021"),
        dict(nom="Oignon", g=150, mesure="1 gros oignon et 1/2", etat="cru", ref="04_018"),
        dict(nom="Huile de palme rouge ou d'arachide", g=24, mesure="1 cuillère à soupe et 2 cuillères à café",
             etat="—", ref="11_004"),
        dict(nom="Piment", g=8, mesure="1 petit piment", etat="cru", ref="PIMENT"),
        dict(nom="Ail", g=10, mesure="2 gousses", etat="cru", ref="AIL"),
        dict(nom="Afitin", g=10, mesure="1 cuillère à soupe rase", etat="sec", ref="06_014"),
        dict(nom="Cube d'assaisonnement (facultatif — la version de référence n'en met pas)", g=0,
             mesure="0 ; un cube de 10 g ajouterait 1 560 mg de sodium à la marmite", etat="—", ref="CUBE"),
        dict(nom="Sel", g=2, mesure="1/2 cuillère à café rase", etat="—", ref="SEL"),
    ],
    poids_total_cuit_g=1500,
    hypothese_rendement="300 g de niébé sec absorbent environ 2 fois leur poids d'eau → ≈ 900 g de niébé cuit "
                        "(valeur cohérente avec la table FAO : niébé sec 335 kcal/100 g → niébé bouilli "
                        "137 kcal/100 g). Avec la sauce tomate réduite (≈ 600 g), total ≈ 1 500 g, soit 375 g "
                        "par personne, dont ≈ 225 g de niébé cuit.",
    etapes=[
        "Trier et laver le niébé. Le faire tremper 6 à 12 heures dans 3 fois son volume d'eau : le trempage "
        "réduit le temps de cuisson et diminue les composés responsables des ballonnements.",
        "Jeter l'eau de trempage, rincer, mettre dans une marmite avec 1,5 L d'eau froide.",
        "Cuire à feu moyen 40 à 60 minutes (20 à 25 minutes en cocotte-minute) jusqu'à ce que les grains "
        "s'écrasent entre les doigts. Saler seulement en fin de cuisson : le sel durcit les enveloppes.",
        "Pendant ce temps, écraser les tomates, l'oignon, l'ail et le piment.",
        "Chauffer l'huile, verser la purée, ajouter l'afitin, cuire 12 à 15 minutes jusqu'à "
        "épaississement.",
        "Verser la sauce sur le niébé cuit (ou égoutter partiellement le niébé et le remettre dans la sauce). "
        "Mélanger et cuire encore 10 minutes à feu doux.",
        "Rectifier l'assaisonnement et servir avec une petite portion de féculent.",
    ],
    technique_cuisson="Cuisson par ébullition prolongée après trempage, puis incorporation à une base tomate "
                      "réduite. Le salage en fin de cuisson est déterminant pour la texture.",
    conseils=[
        "Cuire une grande quantité et conserver : le niébé cuit se garde 24 h au frais, 2 à 3 jours s'il est "
        "porté à ébullition chaque jour et conservé dans un récipient fermé, hors de portée des insectes.",
        "L'eau de cuisson peut être conservée pour épaissir une soupe (elle contient des nutriments passés "
        "dans l'eau).",
        "Ballonnements : jeter l'eau de trempage, bien cuire, et commencer par de petites portions (100 g) "
        "pour habituer l'intestin aux fibres.",
        "Le niébé sec se conserve des mois dans un bocal fermé avec une pincée de cendre ou de piment pour "
        "écarter les insectes.",
    ],
    adaptations=[
        "Ce plat n'a presque pas besoin d'adaptation : il est déjà riche en fibres et en protéines végétales. "
        "L'essentiel est la portion de féculent qui l'accompagne.",
        "Huile : 6 g par personne.",
        "Sel : pas de cube, afitin et ail en quantité — la portion reste très basse en sodium, alors même que le "
        "poisson fumé, lui, n'a pas pu être chiffré (voir « Précautions »).",
        "Ajouter 150 g de feuilles vertes ou de gombo dans la sauce en fin de cuisson pour augmenter le volume "
        "et la densité en micronutriments.",
    ],
    portion_repere=dict(g=375, mesure="1 bol et 1/2 de niébé en sauce (dont ≈ 225 g de niébé cuit) + féculent à part",
        texte="Repère à individualiser : le Guide alimentaire du Bénin retient 140 g de niébé cuit (1/2 bol) "
              "comme une portion de protéine végétale. Une portion de repas principal peut aller jusqu'à "
              "200–250 g de niébé cuit, en réduisant d'autant le féculent d'accompagnement."),
    assiette=dict(
        intro="Le niébé apporte protéines, fibres ET glucides : il compte à la fois comme protéine et comme "
              "féculent. C'est le point que beaucoup de lecteurs ignorent.",
        feculent="225 g de niébé cuit apportent déjà ≈ 50 g de glucides. Le féculent d'accompagnement doit donc "
                 "être petit : 100 à 150 g de pâte (2/3 de bol), ou 100 g de riz cuit, ou 40 g de gari sec.",
        legumes="La sauce tomate apporte 100 g de légumes. Ajouter des feuilles vertes ou une crudité pour "
                "atteindre 200 g.",
        proteine="≈ 19 g de protéines par portion : suffisant, ne pas ajouter de viande.",
        mg="6 g d'huile par personne.",
        precautions="Les fibres du niébé ralentissent la digestion : excellent pour la glycémie, mais à "
                    "augmenter progressivement pour éviter les ballonnements. Boire suffisamment d'eau.",
        options=["Option complète : niébé en sauce + 130 g de pâte de maïs + salade.",
                 "Option riz : niébé en sauce + 150 g de riz cuit + tomate crue.",
                 "Option petit-déjeuner : reste de niébé + 1/4 de bol de gari + piment."]),
    associations=["Pâte de maïs (petite portion)", "Riz blanc ou complet", "Gari", "Avocat",
                  "Tomate crue", "Feuilles vertes"],
    precautions=[
        "Sel : ≈ 220 mg de sodium par portion (0,56 g de sel, 11 % du repère OMS de 5 g par jour), "
        "minimum ; 1 cube (10 g) ajouté = +390 mg.",
        "Ne pas cumuler grande portion de niébé et grande portion de féculent : les glucides "
        "s'additionnent.",
        "Néphropathie avec restriction protéique ou potassique : portion de niébé fixée par le soignant.",
        "Tremper et bien cuire : le niébé mal cuit est indigeste.",
    ],
    variantes="Niébé en sauce tomate, niébé à l'huile rouge, niébé écrasé (purée), niébé au riz (riz aux "
              "haricots), beignets de niébé frits, niébé frais en saison. Version calculée : niébé sec trempé "
              "cuit en sauce tomate-oignon à l'huile rouge.",
    image="niebe_sauce.jpg",
),

# ---------------------------------------------------------------- 14
dict(
    id="sauce_arachide_poulet", num=14,
    note_lipides="l'arachide est un oléagineux à 45 % de lipides ; la fiche affiche la portion maîtrisée (40 g/personne) et avertit explicitement le lecteur (rubrique « Mon assiette » et précautions).", categorie="legumineuses", cat_label="Plats à base de légumineuses",
    nom="Sauce arachide au poulet, version maîtrisée",
    nom_local="Sauce arachide · « sauce d'arachide » · Azi (selon les zones)",
    zone="Tout le Bénin et toute l'Afrique de l'Ouest",
    origine="La sauce arachide est l'une des grandes sauces ouest-africaines, préparée à partir d'arachides "
            "grillées puis écrasées, ou de pâte d'arachide du commerce. La table FAO/INFOODS 2010 donne pour "
            "l'arachide séchée crue : 578 kcal, 24,1 g de protéines, 45 g de lipides et 6,2 g de fibres pour "
            "100 g. La portion d'arachides grillées retenue par le Guide alimentaire du Bénin est de 50 g "
            "(1/3 de bol).",
    presentation="La sauce arachide est nourrissante, savoureuse et appréciée des enfants. Son seul vrai "
                 "problème est la quantité : les arachides sont à 45 % de lipides, et une sauce « bien épaisse » "
                 "peut apporter 400 kcal rien qu'en arachide par personne. Cette version garde le goût et la "
                 "texture en ramenant l'arachide à 40 g par personne, et en augmentant les légumes.",
    phrase="40 g d'arachide par personne suffisent à parfumer toute une marmite.",
    portions=4, temps_prep=30, temps_cuisson=50, cout=2, difficulte=2, sans_frigo=False,
    ingredients=[
        dict(nom="Arachides décortiquées", g=160, mesure="1 bol (250 ml) ≈ 150 g + 1 cuillère à soupe",
             etat="crues, grillées puis écrasées", ref="06_010"),
        dict(nom="Poulet (chair sans peau)", g=325, mesure="1/2 poulet de 500 g en morceaux (chair sans peau ≈ 325 g)",
             etat="cru, partie comestible", ref="07_003"),
        dict(nom="Tomates fraîches", g=300, mesure="6 tomates moyennes", etat="crues", ref="04_021"),
        dict(nom="Oignon", g=150, mesure="1 gros oignon et 1/2", etat="cru", ref="04_018"),
        dict(nom="Gombo (liant naturel)", g=150, mesure="8 petits gombos", etat="cru", ref="04_017"),
        dict(nom="Chou ou feuilles vertes", g=200, mesure="1/4 de chou émincé", etat="cru", ref="04_005"),
        dict(nom="Huile d'arachide", g=12, mesure="2 cuillères à café et 1/2", etat="—", ref="11_003"),
        dict(nom="Piment", g=8, mesure="1 petit piment", etat="cru", ref="PIMENT"),
        dict(nom="Ail", g=10, mesure="2 gousses", etat="cru", ref="AIL"),
        dict(nom="Cube d'assaisonnement (facultatif — la version de référence n'en met pas)", g=0,
             mesure="0 ; un cube de 10 g ajouterait 1 560 mg de sodium à la marmite", etat="—", ref="CUBE"),
        dict(nom="Sel", g=2, mesure="1/2 cuillère à café rase", etat="—", ref="SEL"),
        dict(nom="Eau", g=1000, mesure="4 bols", etat="—", ref="EAU"),
    ],
    poids_total_cuit_g=1900,
    hypothese_rendement="Sauce réduite d'environ 1/3 : ≈ 1 400 g de sauce + 400 g de poulet cuit (perte d'eau "
                        "de 20 % sur 500 g crus). Total servi ≈ 1 800–1 900 g, soit ≈ 460 g par personne "
                        "(350 g de sauce + 110 g de poulet).",
    etapes=[
        "Griller les arachides à sec dans une poêle, à feu doux, 8 à 10 minutes en remuant, jusqu'à coloration "
        "légère. Refroidir, retirer les peaux rouges.",
        "Écraser les arachides au mortier ou les mixer en ajoutant 200 ml d'eau tiède, jusqu'à obtenir une pâte "
        "lisse. Réserver.",
        "Écraser les tomates, l'oignon, l'ail et le piment.",
        "Faire dorer les morceaux de poulet (sans peau) dans l'huile chaude, 5 minutes.",
        "Ajouter la purée de tomates et cuire 10 minutes à feu moyen.",
        "Verser 800 ml d'eau, ajouter l'afitin et le sel. Couvrir et cuire 20 minutes.",
        "Délayer la pâte d'arachide dans un peu de sauce chaude, puis verser dans la marmite en remuant "
        "constamment pour éviter les grumeaux et l'attachement.",
        "Cuire 15 minutes à feu doux en remuant régulièrement : la sauce épaissit et l'huile d'arachide remonte "
        "légèrement en surface.",
        "Ajouter le gombo coupé et le chou émincé, cuire 8 minutes de plus. Servir.",
    ],
    technique_cuisson="Émulsion chaude d'une pâte d'oléagineux dans une base tomate : la sauce épaissit par "
                      "dispersion des protéines et des lipides de l'arachide. Cuisson longue à feu doux, "
                      "agitation régulière obligatoire (la pâte d'arachide attache facilement).",
    conseils=[
        "Ne jamais faire bouillir violemment une sauce arachide : elle « tranche » et l'huile se sépare.",
        "La pâte d'arachide du commerce peut être utilisée : compter 3 cuillères à soupe (60 g) pour 4 personnes, "
        "et choisir une pâte sans huile ni sucre ajoutés.",
        "Le gombo aide à lier la sauce : il permet d'utiliser moins d'arachide pour la même texture.",
        "Une sauce arachide se conserve 24 h ; la faire bouillir avant de la resservir.",
    ],
    adaptations=[
        "Quantité d'arachide : 40 g par personne au lieu de 60 à 100 g dans les versions traditionnelles "
        "épaisses. Économie d'environ 100 à 250 kcal par portion.",
        "Liant : le gombo remplace une partie du pouvoir épaississant de l'arachide.",
        "Légumes : 350 g de légumes pour 4 personnes, contre souvent moins de 100 g.",
        "Poulet sans peau : environ 5 g de lipides en moins par portion.",
        "Huile ajoutée : 3 g par personne seulement, l'arachide apportant déjà ses lipides.",
    ],
    portion_repere=dict(g=460, mesure="1 bol de sauce (350 g) + 110 g de poulet, servis avec un féculent à part",
        texte="Repère à individualiser. La sauce arachide est dense : 1 bol suffit. Le féculent d'accompagnement "
              "doit être réduit par rapport à une sauce claire (voir « Mon assiette »)."),
    assiette=dict(
        intro="Cette sauce apporte déjà beaucoup d'énergie et de lipides : le féculent doit être modeste et les "
              "légumes généreux.",
        feculent="Réduire le féculent : 130 à 150 g de pâte de maïs (1/2 à 3/4 de bol), ou 130 g de riz cuit, "
                 "ou 150 g d'igname bouillie. Ne pas servir avec du gari en plus.",
        legumes="350 g de légumes sont dans la sauce (gombo + chou + tomate). Ajouter une crudité pour la "
                "vitamine C.",
        proteine="110 g de poulet ≈ 22 g de protéines, plus 5 g de protéines d'arachide : portion suffisante.",
        mg="Ne rien ajouter : la sauce contient déjà l'huile d'arachide et les lipides de l'arachide "
           "(≈ 18 g de lipides par portion).",
        precautions="Repas riche en lipides : la glycémie peut monter plus tardivement (3 à 5 h après le repas) "
                    "chez les personnes sous insuline. Prévoir un dîner plus léger et ne pas resservir la sauce "
                    "avec du pain.",
        options=["Option allégée : 300 g de sauce + 100 g de légumes vapeur + 130 g de pâte.",
                 "Option végétale : remplacer le poulet par du niébé cuit et doubler les légumes.",
                 "Option poisson : sauce arachide au poisson frais, 350 g pour 4 personnes."]),
    associations=["Pâte de maïs (petite portion)", "Riz", "Igname bouillie", "Légumes vapeur",
                  "Salade de tomates", "Eau"],
    precautions=[
        "Sel : ≈ 270 mg de sodium par portion (0,7 g de sel, 14 % du repère OMS de 5 g par jour) ; 1 "
        "cube (10 g) ajouté = +390 mg.",
        "Allergie à l'arachide : contre-indication absolue.",
        "Aflatoxines : arachides propres, sans odeur de moisi, grillées soi-même.",
        "Surpoids, hypertriglycéridémie : 1 fois/semaine au plus, portion mesurée.",
        "Néphropathie : portion de poulet avec le soignant.",
    ],
    variantes="Sauce arachide au poulet, au poisson frais, au poisson fumé, à la viande, aux feuilles de "
              "manioc, à la pâte d'arachide du commerce ; version épaisse « de fête » et version claire du "
              "quotidien. Version calculée : sauce arachide au poulet sans peau, 160 g d'arachides grillées "
              "pour 4 personnes, avec gombo et chou.",
    image="sauce_arachide.jpg",
),

# ---------------------------------------------------------------- 15
dict(
    id="sauce_gombo_sec", num=15, categorie="sauces", cat_label="Sauces traditionnelles",
    nom="Sauce gombo séché au poisson fumé (févi kpla)",
    nom_local="Févi kpla (gombo séché, fon) · Sauce gombo en poudre",
    zone="Tout le Bénin, particulièrement utile hors saison du gombo frais",
    origine="Le gombo est séché puis réduit en poudre pour être conservé toute l'année, pratique courante dans "
            "les zones où la saison du gombo est courte. La poudre de gombo sert à lier les sauces et à leur "
            "donner leur texture filante caractéristique. La table FAO/INFOODS 2010 donne pour le gombo frais : "
            "31 kcal, 1,7 g de protéines, 5,1 g de glucides, 103 mg de calcium pour 100 g.",
    presentation="Cette sauce est la solution des jours sans légumes frais : elle se prépare en 20 minutes, se "
                 "conserve sans réfrigérateur sous forme de poudre, et apporte du mucilage qui ralentit la "
                 "digestion. Son intérêt pour la glycémie vient de sa viscosité et de son très faible apport en "
                 "glucides.",
    phrase="Une sauce qui contient moins de 8 g de glucides par portion et qui rassasie.",
    portions=4, temps_prep=15, temps_cuisson=25, cout=1, difficulte=1, sans_frigo=True,
    ingredients=[
        dict(nom="Poudre de gombo séché", g=40, mesure="4 cuillères à soupe bombées", etat="sèche", ref="04_017"),
        dict(nom="Gombo frais (si disponible)", g=200, mesure="10 petits gombos", etat="cru", ref="04_017"),
        dict(nom="Poisson fumé", g=80, mesure="2 petites poignées émiettées", etat="fumé", ref="T4"),
        dict(nom="Tomates fraîches", g=250, mesure="5 tomates moyennes", etat="crues", ref="04_021"),
        dict(nom="Oignon", g=100, mesure="1 oignon moyen", etat="cru", ref="04_018"),
        dict(nom="Huile de palme rouge", g=20, mesure="1 cuillère à soupe et 1 cuillère à café", etat="—", ref="11_004"),
        dict(nom="Afitin", g=12, mesure="1 cuillère à soupe et 1/4", etat="sec", ref="06_014"),
        dict(nom="Piment", g=8, mesure="1 petit piment", etat="cru", ref="PIMENT"),
        dict(nom="Sel", g=1, mesure="1 pincée", etat="—", ref="SEL"),
        dict(nom="Eau", g=700, mesure="2 bols et 4/5", etat="—", ref="EAU"),
    ],
    poids_total_cuit_g=1200,
    hypothese_rendement="700 ml d'eau + ingrédients solides 620 g, réduits d'environ 15 % : ≈ 1 200 g de sauce, "
                        "soit 300 g par personne.",
    etapes=[
        "Rincer le poisson fumé à l'eau chaude, l'émietter et retirer les arêtes.",
        "Écraser les tomates, l'oignon et le piment.",
        "Chauffer l'huile, verser la purée de tomates, cuire 8 à 10 minutes à feu moyen.",
        "Ajouter le poisson fumé, l'afitin, le sel et 700 ml d'eau. Porter à ébullition et cuire 10 minutes.",
        "Si vous utilisez du gombo frais, l'ajouter coupé en rondelles à ce moment et cuire 5 minutes.",
        "Délayer la poudre de gombo dans 100 ml d'eau froide, verser en pluie dans la sauce en remuant.",
        "Cuire 5 minutes à feu doux : la sauce devient filante. Ne pas prolonger, le mucilage se dégrade.",
        "Servir avec une pâte, du riz, du gari ou de l'igname.",
    ],
    technique_cuisson="Réhydratation à froid de la poudre de gombo puis incorporation en fin de cuisson : la "
                      "dispersion à froid évite les grumeaux, et le temps court préserve le pouvoir liant du "
                      "mucilage.",
    conseils=[
        "La poudre de gombo se prépare en séchant les gombos coupés en rondelles au soleil ou au four doux, puis "
        "en les pilant ou mixant. Conserver dans un bocal fermé, à l'abri de l'humidité.",
        "Toujours délayer la poudre dans de l'eau froide avant de l'ajouter à une sauce chaude.",
        "Une sauce trop filante se détend avec un peu d'eau chaude ; trop liquide, elle se lie avec 1 cuillère "
        "à café de poudre supplémentaire.",
        "Le poisson fumé est déjà salé : goûter avant d'ajouter du sel.",
    ],
    adaptations=[
        "Le poisson fumé est ici l'élément à surveiller : 20 g par personne suffisent comme condiment. "
        "Pour augmenter la protéine sans augmenter le sodium, ajouter 1 œuf poché ou 100 g de niébé cuit.",
        "Huile : 5 g par personne.",
        "Le gombo frais ajouté à la poudre augmente le volume et les fibres sans ajouter de glucides.",
        "Supprimer le cube d'assaisonnement : l'afitin et le poisson fumé apportent déjà le goût.",
    ],
    portion_repere=dict(g=300, mesure="1 bol et 1/5 de sauce (300 g), soit 2 louches",
        texte="Repère à individualiser : une sauce peu glucidique comme celle-ci peut être servie généreusement "
              "(300 g), à condition de réduire le féculent qui l'accompagne."),
    assiette=dict(
        intro="Cette sauce est très pauvre en glucides : c'est le féculent d'accompagnement qui détermine la "
              "charge glycémique du repas.",
        feculent="Choisir : 185 à 250 g de pâte de maïs (1 bol), ou 150 g de riz cuit, ou 200 g d'igname "
                 "bouillie, ou 60 g de gari sec mouillé.",
        legumes="300 g de sauce dont environ 60 g de gombo et 60 g de tomate-oignon. Ajouter une crudité pour "
                "compléter.",
        proteine="20 g de poisson fumé ≈ 8 g de protéines. Compléter avec 1 œuf, 100 g de niébé ou 80 g de "
                 "poisson frais pour atteindre 15 à 20 g.",
        mg="5 g d'huile rouge par personne.",
        precautions="Le poisson fumé apporte du sodium : ne pas resaler à table et prévoir un autre repas sans "
                    "sel ajouté dans la journée. Boire de l'eau.",
        options=["Option complète : 250 g de pâte + 300 g de sauce + 1 œuf poché + tomate crue.",
                 "Option pauvre en glucides : 400 g de sauce + légumes vapeur + 100 g de poisson frais.",
                 "Option sans frigo : poudre de gombo, poisson fumé, tomate et oignon se conservent sans froid ; "
                 "la sauce cuite se consomme dans les 12 h."]),
    associations=["Pâte de maïs", "Akassa", "Riz", "Gari", "Igname bouillie", "Œuf poché", "Niébé",
                  "Tomate crue"],
    precautions=[
        "Sel : ≈ 110 mg de sodium par portion (0,27 g de sel, 5 % du repère OMS), minimum ; 1 cube (10 "
        "g) = +390 mg.",
        "Poisson fumé : sodium élevé, qualité variable — petite quantité, comme condiment.",
        "Hypertension ou néphropathie : poisson frais, sans resaler.",
        "Poudre de gombo mal conservée : moisissures — vérifier odeur et couleur.",
    ],
    variantes="Sauce gombo frais, sauce gombo séché, sauce gombo au poisson frais, à la viande, au crabe, "
              "sauce gombo-arachide. Version calculée : poudre de gombo + gombo frais, poisson fumé, base "
              "tomate-oignon, 20 g d'huile pour 4.",
    image="sauce_gombo_sec.jpg",
),

# ---------------------------------------------------------------- 16
dict(
    id="sauce_gboma", num=16, categorie="sauces", cat_label="Sauces traditionnelles",
    nom="Sauce gboma (amarante) à l'huile rouge",
    nom_local="Gboma (Amaranthus hybridus, fon) · Sauce verte · « sauce feuille »",
    zone="Sud et centre du Bénin ; partout où l'on trouve des maraîchères",
    origine="Le gboma (amarante) est l'une des feuilles les plus consommées au Bénin, vendue en bottes sur tous "
            "les marchés. Les analyses publiées sur Amaranthus hybridus indiquent une matière sèche d'environ "
            "15 à 16 % et des teneurs élevées en protéines, calcium et fer sur matière sèche ; la vitamine C "
            "chute fortement à la cuisson (43 mg/100 g cru → 7,9 mg/100 g bouilli, South African Journal of "
            "Clinical Nutrition, 2019).",
    presentation="Une botte de gboma coûte peu, se cuisine en 15 minutes et transforme un reste de pâte en vrai "
                 "repas. Toute la valeur de ce plat tient dans un détail : le temps de cuisson. Cuites 5 à "
                 "8 minutes, les feuilles gardent leur couleur et une grande partie de leurs micronutriments ; "
                 "bouillies 30 minutes dans beaucoup d'eau, elles deviennent un aliment vert sans intérêt.",
    phrase="8 minutes, pas 30 : c'est la seule règle qui compte ici.",
    portions=4, temps_prep=20, temps_cuisson=20, cout=1, difficulte=1, sans_frigo=False,
    ingredients=[
        dict(nom="Feuilles de gboma (amarante) fraîches", g=600,
             mesure="20 bols de feuilles lavées effeuillées (60 g ≈ 2 bols) — soit 3 grosses bottes",
             etat="crues, lavées", ref="T5"),
        dict(nom="Tomates fraîches", g=300, mesure="6 tomates moyennes", etat="crues", ref="04_021"),
        dict(nom="Oignon", g=120, mesure="1 gros oignon", etat="cru", ref="04_018"),
        dict(nom="Huile de palme rouge", g=24, mesure="1 cuillère à soupe et 2 cuillères à café", etat="—", ref="11_004"),
        dict(nom="Afitin", g=12, mesure="1 cuillère à soupe et 1/4", etat="sec", ref="06_014"),
        dict(nom="Poisson fumé ou crevettes séchées", g=40, mesure="1 petite poignée", etat="fumé/séché", ref="T4"),
        dict(nom="Piment", g=6, mesure="1 petit piment", etat="cru", ref="PIMENT"),
        dict(nom="Sel", g=2, mesure="1/2 cuillère à café rase", etat="—", ref="SEL"),
        dict(nom="Eau", g=150, mesure="2/3 de bol", etat="—", ref="EAU"),
    ],
    poids_total_cuit_g=900,
    hypothese_rendement="600 g de feuilles fraîches contiennent environ 85 % d'eau et tombent fortement à la "
                        "cuisson ; avec la base tomate réduite et l'huile, on obtient ≈ 900 g de sauce, soit "
                        "225 g par personne. Aucune eau de cuisson n'est jetée : tout reste dans la marmite.",
    etapes=[
        "Laver les feuilles à trois eaux successives, retirer les tiges dures et les feuilles abîmées, égoutter.",
        "Ciseler les feuilles en lanières de 1 à 2 cm. Ne pas les piler : l'amarante est tendre, le pilage "
        "ferait perdre du jus et de la texture.",
        "Écraser les tomates, l'oignon et le piment.",
        "Chauffer l'huile de palme rouge à feu moyen (sans la faire fumer), ajouter l'oignon et cuire 3 minutes.",
        "Ajouter la purée de tomates, l'afitin, le poisson fumé émietté et le sel. Cuire 8 à 10 minutes jusqu'à "
        "ce que la sauce épaississe.",
        "Ajouter 150 ml d'eau, porter à ébullition.",
        "Verser les feuilles ciselées d'un seul coup, mélanger pour les enrober de sauce.",
        "Couvrir et cuire 6 à 8 minutes à feu moyen. Remuer une fois à mi-cuisson. Les feuilles doivent être "
        "tombées mais encore vert foncé.",
        "Goûter, rectifier, servir immédiatement ou garder au chaud sans prolonger la cuisson.",
    ],
    technique_cuisson="Incorporation directe des feuilles crues ciselées dans une base déjà cuite, avec très peu "
                      "d'eau ajoutée, à couvert, pour un temps court (6 à 8 minutes). Aucun blanchiment, aucune "
                      "eau de cuisson jetée : c'est la technique qui minimise les pertes de vitamine C, de "
                      "potassium et de composés hydrosolubles.",
    conseils=[
        "Pourquoi ne pas bouillir l'amarante à part ? Parce que la vitamine C et le potassium passent dans l'eau "
        "de cuisson : les études sur les feuilles vertes montrent des pertes de potassium de 35 % (amarante) à "
        "72 % (crincrin) lors d'un blanchiment à grande eau. Cuire dans la sauce, avec peu d'eau, divise ces pertes.",
        "Le gboma se conserve 2 à 3 jours : bottes non lavées, dans un endroit frais et aéré, ou dans un linge "
        "humide. Jamais dans un sac plastique fermé.",
        "Trois bottes paraissent énormes avant cuisson : c'est normal, les feuilles réduisent des deux tiers.",
        "Pour attendrir des feuilles un peu âgées, prolonger de 3 minutes maximum, pas davantage.",
    ],
    adaptations=[
        "Cuisson courte avec peu d'eau et sans égouttage : c'est l'adaptation nutritionnelle principale.",
        "Huile de palme rouge en quantité mesurée (6 g par personne) : elle est conservée pour son apport en "
        "provitamine A (31 500 µg de bêta-carotène/100 g), mais mesurée à la cuillère.",
        "Afitin et poisson fumé comme exhausteurs de goût, à la place du cube.",
        "Pour augmenter les protéines sans viande : ajouter 100 g de niébé cuit ou 2 œufs pochés dans la sauce.",
    ],
    portion_repere=dict(g=225, mesure="1 bol de sauce (250 ml) bien rempli ≈ 225 g",
        texte="Repère à individualiser. Le Guide alimentaire du Bénin retient 80 g de sauce de légumes-feuilles "
              "(1/2 bol) comme une portion de référence ; 60 g de légumes-feuilles (2 bols de feuilles crues) "
              "comme portion de légumes. Cette recette fournit bien plus, ce qui est souhaitable pour un repas "
              "principal à condition d'ajuster le féculent."),
    assiette=dict(
        intro="Cette sauce est très peu glucidique et riche en micronutriments : le féculent d'accompagnement "
              "fait toute la différence.",
        feculent="185 à 250 g de pâte de maïs, d'akassa ou d'igname bouillie (1 bol), ou 150 g de riz cuit, "
                 "ou 60 g de gari sec.",
        legumes="225 g de sauce, dont ≈ 150 g de feuilles et 75 g de tomate-oignon : l'apport en légumes du "
                "repas est couvert.",
        proteine="10 g de poisson fumé + protéines des feuilles ≈ 10 g. Ajouter 1 œuf, 100 g de poisson frais "
                 "ou 140 g de niébé pour atteindre 15 à 20 g.",
        mg="6 g d'huile rouge par personne : suffisant, ne pas ajouter d'huile crue.",
        precautions="Les feuilles vertes sont riches en potassium : en cas d'insuffisance rénale ou de "
                    "traitement épargneur de potassium, la portion doit être définie avec le soignant.",
        options=["Option complète : 250 g de sauce gboma + 185 g de pâte + 100 g de poisson braisé.",
                 "Option végétale : sauce gboma + 140 g de niébé cuit + 150 g de riz.",
                 "Option express : sauce gboma + reste de pâte réchauffé à la vapeur + tomate crue."]),
    associations=["Pâte de maïs", "Akassa", "Igname bouillie", "Riz", "Gari", "Poisson braisé", "Œuf",
                  "Niébé", "Avocat"],
    precautions=[
        "Sel : ≈ 200 mg de sodium par portion (0,52 g de sel, 10 % du repère OMS), minimum ; 1 cube (10 "
        "g) = +390 mg.",
        "Lavage soigneux obligatoire (terre, résidus) : trois eaux minimum.",
        "Richesse en potassium : prudence en cas de néphropathie.",
        "Oxalates : risque de lithiase rénale — en discuter avec le soignant.",
        "Feuilles flétries, jaunies ou moisies : ne pas consommer.",
    ],
    variantes="Gboma à l'huile rouge, gboma à l'huile d'arachide, gboma au poisson frais, gboma-arachide, "
              "gboma mélangé au crincrin, gboma aux crevettes séchées. Version calculée : gboma à l'huile "
              "rouge, poisson fumé et afitin, cuisson 6 à 8 minutes sans eau de cuisson jetée.",
    image="sauce_gboma.jpg",
),

# ---------------------------------------------------------------- 17
dict(
    id="sauce_feuilles_manioc", num=17, categorie="sauces", cat_label="Sauces traditionnelles",
    nom="Sauce de feuilles de manioc (précuisson obligatoire)",
    nom_local="Feuilles de manioc · Saka-saka / pondu (appellations d'Afrique centrale) · « gboma manioc »",
    zone="Sud et centre du Bénin ; très répandue en Afrique centrale et de l'Ouest",
    origine="Les feuilles de manioc sont consommées partout où le manioc est cultivé. La table FAO/INFOODS 2010 "
            "indique pour les feuilles de manioc fraîches crues : 98 kcal, 7,4 g de protéines, 13,5 g de "
            "glucides, 223 mg de calcium, 5,6 mg de fer et une teneur très élevée en provitamine A "
            "(20 803 µg de bêta-carotène/100 g).",
    presentation="Cette fiche est volontairement l'exception du chapitre sur les légumes : ici, la précuisson "
                 "prolongée est indispensable, et non une mauvaise habitude. Les feuilles de manioc contiennent "
                 "des composés cyanogènes qui doivent être éliminés par le pilage et une cuisson longue à "
                 "découvert. Le guide ne dit donc jamais « ne faites pas bouillir les légumes » : il dit quel "
                 "traitement pour quel légume, et pourquoi.",
    phrase="Pour cette feuille-là, bouillir longtemps n'est pas une erreur : c'est une sécurité.",
    portions=4, temps_prep=35, temps_cuisson=60, cout=1, difficulte=3, sans_frigo=False,
    ingredients=[
        dict(nom="Feuilles de manioc jeunes et fraîches", g=700,
             mesure="≈ 23 bols de feuilles (60 g ≈ 2 bols) — 3 à 4 bottes", etat="crues, lavées", ref="04_008"),
        dict(nom="Tomates fraîches", g=250, mesure="5 tomates moyennes", etat="crues", ref="04_021"),
        dict(nom="Oignon", g=120, mesure="1 gros oignon", etat="cru", ref="04_018"),
        dict(nom="Huile de palme rouge", g=28, mesure="2 cuillères à soupe", etat="—", ref="11_004"),
        dict(nom="Poisson fumé ou viande", g=80, mesure="2 petites poignées émiettées", etat="fumé", ref="T4"),
        dict(nom="Afitin", g=12, mesure="1 cuillère à soupe et 1/4", etat="sec", ref="06_014"),
        dict(nom="Piment", g=8, mesure="1 petit piment", etat="cru", ref="PIMENT"),
        dict(nom="Cube d'assaisonnement (facultatif — la version de référence n'en met pas)", g=0,
             mesure="0 ; un cube de 10 g ajouterait 1 560 mg de sodium à la marmite", etat="—", ref="CUBE"),
        dict(nom="Sel", g=2, mesure="1/2 cuillère à café rase", etat="—", ref="SEL"),
        dict(nom="Eau", g=900, mesure="3 bols et 3/5", etat="—", ref="EAU"),
    ],
    poids_total_cuit_g=1500,
    hypothese_rendement="Les feuilles pilées sont cuites longuement à découvert : forte évaporation. 700 g de "
                        "feuilles + 900 ml d'eau + base tomate et poisson → ≈ 1 500 g de sauce après 45 à "
                        "60 minutes de cuisson, soit 375 g par personne.",
    etapes=[
        "Choisir des feuilles jeunes, tendres et sans tache. Retirer les pétioles et les nervures principales.",
        "Laver à trois eaux, égoutter.",
        "PILER les feuilles au mortier (ou les hacher très finement puis les écraser) jusqu'à obtenir une pâte "
        "verte humide. Le pilage rompt les cellules et permet l'élimination des composés cyanogènes : cette "
        "étape n'est pas optionnelle.",
        "Mettre la pâte de feuilles dans une marmite, couvrir d'eau froide (600 ml), porter à ébullition et "
        "cuire À DÉCOUVERT 30 à 40 minutes en remuant de temps en temps. L'odeur piquante du début doit "
        "disparaître complètement.",
        "Pendant ce temps, préparer la base : écraser tomates, oignon et piment ; chauffer l'huile, cuire la "
        "purée 10 minutes ; ajouter le poisson fumé, l'afitin et le sel.",
        "Verser la base dans la marmite de feuilles précuites, ajouter 300 ml d'eau chaude.",
        "Cuire encore 20 à 25 minutes à découvert, en remuant, jusqu'à ce que la sauce épaississe et que l'huile "
        "remonte légèrement.",
        "Goûter : la sauce doit être douce, sans aucune âcreté. Servir avec un féculent.",
    ],
    technique_cuisson="Pilage puis cuisson longue à découvert (55 à 65 minutes au total). La cuisson à découvert "
                      "permet l'évaporation des composés volatils issus des glucosides cyanogènes ; le pilage "
                      "préalable est indispensable pour les libérer. C'est le seul cas du chapitre où la "
                      "précuisson à grande eau est justifiée — et l'eau n'est pas jetée, elle est réduite.",
    conseils=[
        "Ne jamais consommer de feuilles de manioc crues, insuffisamment pilées ou insuffisamment cuites : "
        "risque d'intoxication cyanogène (maux de tête, vomissements, troubles neurologiques).",
        "L'odeur est le meilleur indicateur : une odeur âcre persistante signifie que la cuisson n'est pas "
        "terminée.",
        "La cuisson longue détruit une grande partie de la vitamine C : servir avec un aliment cru riche en "
        "vitamine C (tomate crue, citron, orange, goyave) compense cette perte.",
        "Cette sauce se prépare en grande quantité : elle se conserve 24 à 48 h et se réchauffe bien.",
    ],
    adaptations=[
        "Huile : 7 g par personne, l'huile de palme rouge restant préférée pour la provitamine A.",
        "Le poisson fumé est utilisé comme condiment (20 g par personne) ; pour une version plus riche en "
        "protéines et moins salée, utiliser 100 g de poisson frais par personne.",
        "Le poisson fumé est déjà salé : goûter avant d'ajouter du sel.",
        "Servir systématiquement avec une crudité ou un fruit riche en vitamine C.",
    ],
    portion_repere=dict(g=375, mesure="1 bol et 1/2 de sauce (375 g), soit 2 à 3 louches",
        texte="Repère à individualiser : cette sauce est peu glucidique et très dense en micronutriments ; elle "
              "peut être servie généreusement, le féculent étant alors la variable d'ajustement."),
    assiette=dict(
        intro="Sauce très peu glucidique, riche en protéines végétales, calcium, fer et provitamine A.",
        feculent="185 à 250 g de pâte de maïs, d'akassa ou de foufou d'igname ; ou 150 g de riz cuit ; ou "
                 "60 g de gari sec.",
        legumes="375 g de sauce, dont environ 175 g de feuilles de manioc et 60 g de tomate-oignon.",
        proteine="20 g de poisson fumé + protéines des feuilles (≈ 13 g) ≈ 20 g de protéines : c'est déjà un "
                 "apport protéique complet.",
        mg="7 g d'huile rouge par personne.",
        precautions="Ajouter un aliment cru riche en vitamine C au repas (tomate crue, citron, fruit) pour "
                    "compenser la destruction de la vitamine C par la cuisson longue.",
        options=["Option poisson frais : sauce feuilles de manioc au poisson frais + 185 g de pâte + tomate crue.",
                 "Option végétale : sauce feuilles de manioc à l'afitin + 140 g de niébé + riz.",
                 "Option batch-cooking : grande marmite le dimanche, portions réchauffées à ébullition les "
                 "jours suivants avec un féculent frais."]),
    associations=["Pâte de maïs", "Akassa", "Foufou d'igname", "Riz", "Gari", "Tomate crue", "Citron",
                  "Orange ou goyave"],
    precautions=[
        "Sel : ≈ 200 mg de sodium par portion (0,51 g de sel, 10 % du repère OMS de 5 g par jour), "
        "minimum ; 1 cube (10 g) ajouté = +390 mg.",
        "SÉCURITÉ : pilage et cuisson longue à découvert obligatoires ; jamais de feuilles crues ou "
        "insuffisamment cuites.",
        "Variétés très amères : précuisson prolongée.",
        "Femmes enceintes, enfants : cuisson complète, sans raccourci.",
        "Néphropathie : potassium élevé, à discuter avec le soignant.",
    ],
    variantes="Feuilles pilées ou hachées ; à l'huile rouge ou à l'huile d'arachide ; au poisson fumé, au "
              "poisson frais, à la viande, aux crevettes séchées ; avec ou sans aubergine amère. Version "
              "calculée : feuilles pilées, précuites 35 minutes à découvert, sauce à l'huile rouge et au "
              "poisson fumé.",
    image="sauce_feuilles_manioc.jpg",
),

# ---------------------------------------------------------------- 18
dict(
    id="sauce_tomate_base", num=18, categorie="sauces", cat_label="Sauces traditionnelles",
    nom="Sauce tomate-oignon-piment de base (le fond de la cuisine béninoise)",
    nom_local="Sauce tomate · « la base » · Azi tomáti (fon)",
    zone="Tout le Bénin",
    origine="Toute la cuisine béninoise part de cette base : tomate, oignon, piment, huile, sel — parfois "
            "concentré, ail, laurier, afitin ou cube. Elle sert de fond aux sauces au poisson, à la viande, aux "
            "légumes-feuilles et au riz au gras. Le Guide alimentaire du Bénin retient 100 g de sauce tomate "
            "comme une portion (1 bol) et 100 g de tomate fraîche (2 tomates moyennes).",
    presentation="Cette fiche n'est pas une recette de plus : c'est l'outil qui permet de reprendre le contrôle "
                 "de tous les autres plats. C'est ici que se décident la quantité d'huile, la quantité de sel et "
                 "la présence ou non du cube. Apprendre à faire une base bonne sans excès, c'est améliorer dix "
                 "plats d'un coup.",
    phrase="Une bonne base se reconnaît à son goût, pas à la quantité d'huile qui flotte dessus.",
    portions=4, temps_prep=15, temps_cuisson=20, cout=1, difficulte=1, sans_frigo=True,
    ingredients=[
        dict(nom="Tomates fraîches", g=600, mesure="12 tomates moyennes (≈ 3 bols)", etat="crues", ref="04_021"),
        dict(nom="Oignon", g=200, mesure="2 gros oignons", etat="cru", ref="04_018"),
        dict(nom="Huile (palme rouge ou arachide)", g=20, mesure="1 cuillère à soupe et 1 cuillère à café",
             etat="—", ref="11_004"),
        dict(nom="Piment frais", g=10, mesure="1 piment", etat="cru", ref="PIMENT"),
        dict(nom="Ail", g=10, mesure="2 gousses", etat="cru", ref="AIL"),
        dict(nom="Afitin", g=10, mesure="1 cuillère à soupe rase", etat="sec", ref="06_014"),
        dict(nom="Sel", g=3, mesure="3/4 de cuillère à café rase", etat="—", ref="SEL"),
        dict(nom="Cube d'assaisonnement (facultatif — la recette de référence s'en passe)", g=0,
             mesure="0 ou 1/2 cube selon l'habitude familiale", etat="—", ref="CUBE"),
        dict(nom="Eau", g=100, mesure="1/2 bol (facultatif)", etat="—", ref="EAU"),
    ],
    poids_total_cuit_g=800,
    hypothese_rendement="810 g d'ingrédients réduits d'environ 25 % par évaporation : ≈ 800 g de sauce, soit "
                        "200 g par personne. Si un demi-cube (5 g) est ajouté, le sodium de la portion passe "
                        "d'environ 320 mg à 1 100 mg.",
    etapes=[
        "Laver les tomates, peler l'oignon et l'ail.",
        "Écraser les tomates, l'oignon, l'ail et le piment au mortier ou au mixeur. Un écrasement grossier donne "
        "une sauce plus texturée ; un mixage fin donne une sauce plus homogène.",
        "Chauffer l'huile dans une marmite à feu moyen. L'huile doit être chaude mais ne jamais fumer.",
        "Verser la purée (attention aux projections). Cuire 15 à 20 minutes en remuant régulièrement.",
        "La sauce est prête quand elle a épaissi, foncé, et que l'huile commence à se séparer légèrement sur "
        "les bords.",
        "Ajouter l'afitin en fin de cuisson, goûter, saler si nécessaire.",
        "Utiliser immédiatement comme base, ou conserver en bocal fermé 24 à 48 h.",
    ],
    technique_cuisson="Réduction à feu moyen d'une purée de tomates et d'oignons dans une petite quantité "
                      "d'huile. La réduction concentre les saveurs (réaction de Maillard et caramélisation des "
                      "sucres de la tomate) : c'est elle qui donne le goût, pas la quantité d'huile.",
    conseils=[
        "Cuire à découvert et remuer : une base qui bout doucement et régulièrement développe son goût en 15 "
        "minutes.",
        "Hors saison des tomates fraîches, utiliser des tomates conservées (séchées ou en purée maison "
        "stérilisée) plutôt que du concentré industriel très salé et sucré.",
        "Préparer une grande quantité le jour du marché et la répartir en portions congelées ou bouillies "
        "chaque jour.",
        "L'afitin (néré fermenté) est le meilleur remplaçant du cube : goût puissant, 36,8 g de protéines "
        "pour 100 g et pas de sel ajouté.",
    ],
    adaptations=[
        "Huile : 5 g par personne au lieu de 10 à 20 g fréquemment utilisés. Le goût est conservé par la "
        "réduction et l'afitin.",
        "Sel : 3 g pour 4 personnes (0,75 g chacun), soit ≈ 300 mg de sodium par portion, contre 1 500 mg si un "
        "cube entier est utilisé.",
        "Suppression du cube : c'est la modification la plus rentable pour la tension artérielle.",
        "Ajout d'ail, d'oignon et d'afitin comme exhausteurs de goût naturels.",
    ],
    portion_repere=dict(g=200, mesure="3/4 de bol de sauce (200 g) par personne, comme base d'un plat",
        texte="Repère à individualiser : 100 g de sauce tomate constituent une portion de référence selon le "
              "Guide alimentaire du Bénin ; 200 g correspondent à une sauce servie généreusement sur un féculent."),
    assiette=dict(
        intro="Cette base n'est pas un plat : elle devient un plat selon ce qu'on y ajoute.",
        feculent="Elle accompagne 185 à 250 g de pâte, d'akassa, d'igname bouillie ou 150 g de riz cuit.",
        legumes="200 g de sauce = déjà une portion de légumes. Ajouter des feuilles vertes, du gombo ou une "
                "crudité pour atteindre 250 à 300 g.",
        proteine="Ajouter dans la base : 100 à 150 g de poisson, ou 100 g de viande maigre, ou 2 œufs, ou "
                 "140 g de niébé cuit, ou 50 g de wagashi.",
        mg="5 g d'huile par personne déjà présents : ne pas en ajouter ensuite.",
        precautions="En cas d'hypertension ou de maladie rénale, préparer cette base sans cube et sans sel "
                    "ajouté, et aromatiser avec ail, oignon, afitin, piment et citron.",
        options=["Base + poisson frais + gombo = sauce claire (voir fiche 21).",
                 "Base + feuilles vertes = sauce gboma ou crincrin (fiches 5 et 16).",
                 "Base + arachide écrasée = sauce arachide (fiche 14).",
                 "Base + riz et légumes = riz au gras (fiche 6)."]),
    associations=["Poisson frais ou fumé", "Poulet", "Bœuf maigre", "Œuf", "Niébé", "Wagashi",
                  "Gombo", "Feuilles vertes", "Tous les féculents locaux"],
    precautions=[
        "Sel : ≈ 310 mg de sodium par portion (0,78 g de sel, 16 % du repère OMS), minimum ; 1 cube (10 "
        "g) = +390 mg.",
        "Ne pas chauffer l'huile jusqu'au point de fumée : dégradation des acides gras.",
        "1 cube (10 g) = 1,5 à 2 g de sodium : un seul cube dans une marmite familiale couvre la moitié "
        "du repère quotidien (5 g de sel = 2 g de sodium).",
        "Sauce conservée : ébullition complète avant de resservir.",
    ],
    variantes="Base à l'huile rouge ou à l'huile d'arachide ; avec ou sans concentré de tomate ; avec ail, "
              "laurier, gingembre ; avec afitin, soumbala ou cube ; piment frais ou piment séché en poudre. "
              "Version calculée : base tomate-oignon-piment à l'huile rouge, sans cube, avec afitin, "
              "3 g de sel pour 4 personnes.",
    image="sauce_tomate_base.jpg",
),

# ---------------------------------------------------------------- 19
dict(
    id="sauce_egusi", num=19, categorie="sauces", cat_label="Sauces traditionnelles",
    nom="Sauce egusi aux feuilles vertes (graine de melon)",
    nom_local="Egusi / agushi (graines de Cucumeropsis ou Citrullus) · « sauce graine de melon »",
    zone="Sud-Bénin et zones urbaines ; très répandue au Nigeria et au Cameroun",
    origine="Les graines de melon séchées et moulues sont un épaississant et une source de protéines et de "
            "lipides dans toute l'Afrique de l'Ouest. La table FAO/INFOODS 2010 donne pour les graines de melon "
            "crues : 609 kcal, 27,5 g de protéines, 49,7 g de lipides, 11,3 g de glucides, 510 mg de "
            "magnésium et 867 mg de phosphore pour 100 g.",
    presentation="Une sauce épaisse, onctueuse, très nourrissante — et très dense : comme l'arachide, l'egusi "
                 "est à moitié composée de lipides. La clé est la même : réduire la quantité de graines par "
                 "personne et augmenter les feuilles, pour garder la texture sans multiplier l'énergie.",
    phrase="30 g d'egusi par personne : la sauce reste épaisse, l'assiette reste légère.",
    portions=4, temps_prep=25, temps_cuisson=40, cout=2, difficulte=2, sans_frigo=False,
    ingredients=[
        dict(nom="Graines de melon (egusi) décortiquées et moulues", g=120,
             mesure="3/4 de bol de poudre (≈ 120 g)", etat="sèches, moulues", ref="06_013"),
        dict(nom="Feuilles vertes (gboma, crincrin ou feuilles de citrouille)", g=300,
             mesure="10 bols de feuilles (60 g ≈ 2 bols)", etat="crues, lavées, ciselées", ref="T5"),
        dict(nom="Poisson frais (chair) ou poulet", g=400, mesure="4 darnes de 100 g (chair) ou 1 poisson de 615 g",
             etat="cru, partie comestible", ref="09_006"),
        dict(nom="Tomates fraîches", g=250, mesure="5 tomates moyennes", etat="crues", ref="04_021"),
        dict(nom="Oignon", g=120, mesure="1 gros oignon", etat="cru", ref="04_018"),
        dict(nom="Huile de palme rouge", g=20, mesure="1 cuillère à soupe et 1 cuillère à café", etat="—", ref="11_004"),
        dict(nom="Poisson fumé (condiment)", g=30, mesure="1 petite poignée émiettée", etat="fumé", ref="T4"),
        dict(nom="Piment", g=8, mesure="1 petit piment", etat="cru", ref="PIMENT"),
        dict(nom="Cube d'assaisonnement (facultatif — la version de référence n'en met pas)", g=0,
             mesure="0 ; un cube de 10 g ajouterait 1 560 mg de sodium à la marmite", etat="—", ref="CUBE"),
        dict(nom="Sel", g=2, mesure="1/2 cuillère à café rase", etat="—", ref="SEL"),
        dict(nom="Eau", g=800, mesure="3 bols et 1/5", etat="—", ref="EAU"),
    ],
    poids_total_cuit_g=1800,
    hypothese_rendement="Sauce épaissie par l'egusi, réduite d'environ 20 % : ≈ 1 400 g de sauce + 380 g de "
                        "poisson cuit. Total ≈ 1 800 g, soit 450 g par personne.",
    etapes=[
        "Moudre les graines d'egusi (ou acheter la poudre prête, de couleur crème et sans odeur de rance).",
        "Délayer la poudre d'egusi dans 250 ml d'eau froide jusqu'à obtenir une pâte homogène.",
        "Écraser les tomates, l'oignon et le piment ; chauffer l'huile et cuire la purée 10 minutes.",
        "Ajouter le poisson frais, le poisson fumé, le sel et 550 ml d'eau. Cuire 15 minutes à couvert.",
        "Verser la pâte d'egusi délayée en remuant immédiatement et continuellement pour éviter les grumeaux.",
        "Cuire 15 à 20 minutes à feu doux, à découvert, en remuant toutes les 3 minutes : la sauce épaissit, "
        "fonce et l'huile remonte en surface.",
        "Ajouter les feuilles ciselées, mélanger et cuire 6 à 8 minutes seulement.",
        "Servir chaud avec un féculent en portion mesurée.",
    ],
    technique_cuisson="Épaississement par dispersion d'une poudre d'oléagineux délayée à froid, puis cuisson "
                      "prolongée à feu doux sous agitation. Les feuilles sont ajoutées en dernier, pour un temps "
                      "court.",
    conseils=[
        "Toujours délayer l'egusi à froid avant de l'ajouter à une sauce chaude : c'est le seul moyen d'éviter "
        "les grumeaux.",
        "L'egusi attache au fond de la marmite : utiliser une marmite à fond épais et remuer régulièrement.",
        "Conserver la poudre d'egusi dans un bocal fermé, à l'abri de la chaleur : elle rancit vite.",
        "Une sauce trop épaisse se détend avec de l'eau chaude ajoutée en fin de cuisson.",
    ],
    adaptations=[
        "Quantité d'egusi : 30 g par personne au lieu de 50 à 80 g dans les versions très épaisses, soit une "
        "économie d'environ 100 à 250 kcal par portion.",
        "Feuilles vertes en quantité (75 g par personne) : elles donnent du corps à la sauce sans lipides.",
        "Huile ajoutée : 5 g par personne, l'egusi apportant déjà ses lipides.",
        "Poisson frais plutôt que viande grasse ; poisson fumé limité à un rôle de condiment.",
    ],
    portion_repere=dict(g=450, mesure="1 bol et 4/5 de sauce (450 g) avec son morceau de poisson",
        texte="Repère à individualiser : cette sauce étant riche en lipides, 1 bol suffit ; le féculent "
              "d'accompagnement doit être réduit."),
    assiette=dict(
        intro="Sauce riche en lipides et en protéines : l'assiette doit être complétée en fibres et allégée en "
              "féculent.",
        feculent="130 à 185 g de pâte de maïs ou de riz cuit (3/4 de bol), ou 150 g d'igname bouillie.",
        legumes="75 g de feuilles vertes + 60 g de tomate-oignon dans la sauce. Ajouter une crudité ou un "
                "légume vapeur (150 g).",
        proteine="100 g de poisson ≈ 19 g de protéines + 7 g de protéines d'egusi : apport suffisant.",
        mg="Environ 17 g de lipides par portion (egusi + huile). Ne rien ajouter et éviter un second plat gras "
           "dans la journée.",
        precautions="Repas dense : à privilégier au déjeuner. En cas de surpoids ou d'hyperlipidémie, réduire "
                    "l'egusi à 20 g par personne et doubler les feuilles.",
        options=["Option allégée : 20 g d'egusi + 150 g de feuilles + poisson frais + 130 g de pâte.",
                 "Option végétale : egusi + 200 g de niébé cuit + feuilles, sans poisson.",
                 "Option fête : version calculée, avec salade d'accompagnement et eau."]),
    associations=["Pâte de maïs", "Riz", "Igname bouillie", "Foufou", "Salade verte", "Tomate crue", "Eau"],
    precautions=[
        "Sel : ≈ 290 mg de sodium par portion (0,73 g de sel, 15 % du repère OMS de 5 g par jour), "
        "minimum ; 1 cube (10 g) ajouté = +390 mg.",
        "Allergie connue aux cucurbitacées : prudence.",
        "Densité en lipides élevée : à compter dans le total quotidien des matières grasses.",
        "Poudre d'egusi rance ou mal conservée : ne pas consommer.",
        "Néphropathie : portion de poisson et sel avec le soignant.",
    ],
    variantes="Egusi aux feuilles de citrouille, aux épinards locaux, au gombo ; egusi à la viande, au poisson "
              "fumé, aux crevettes séchées ; version boule (egusi cuit en papillote). Version calculée : egusi "
              "aux feuilles vertes (gboma), poisson frais, 120 g de poudre pour 4 personnes.",
    image="sauce_egusi.jpg",
),

# ---------------------------------------------------------------- 20
dict(
    id="poisson_braise_crudites", num=20, categorie="poissons", cat_label="Plats à base de poisson",
    nom="Poisson braisé, sauce piment-tomate et crudités",
    nom_local="Poisson braisé · Sauce piment (kanmi) · « poisson au charbon »",
    zone="Tout le Bénin ; littoral (Cotonou, Ouidah, Grand-Popo) et marchés urbains",
    origine="Le poisson braisé au charbon de bois est l'une des préparations les plus populaires du Bénin, du "
            "déjeuner de travail au repas de fête. Les poissons utilisés sont le maquereau/chinchard, la carpe, "
            "le tilapia, le capitaine ou le barracuda. La table FAO/INFOODS 2010 donne pour le maquereau "
            "espagnol cru : 133 kcal, 21,1 g de protéines et 2,8 g de lipides pour 100 g.",
    presentation="Le poisson braisé est la meilleure façon de manger une protéine complète sans matière grasse "
                 "ajoutée : la graisse du poisson fond et s'écoule sur les braises. Servi avec une sauce piment "
                 "crue et des crudités, c'est un repas rapide, peu coûteux et parfaitement adapté au diabète.",
    phrase="Braiser, c'est cuire sans ajouter : le poisson apporte son propre gras.",
    portions=4, temps_prep=25, temps_cuisson=25, cout=2, difficulte=2, sans_frigo=False,
    ingredients=[
        dict(nom="Poisson frais entier (maquereau, carpe ou tilapia)", g=650,
             mesure="2 gros poissons de 1 kg (chair ≈ 650 g)", etat="cru, écaillé, vidé, partie comestible",
             ref="09_003"),
        dict(nom="Tomates fraîches (sauce piment)", g=300, mesure="6 tomates moyennes", etat="crues", ref="04_021"),
        dict(nom="Oignon", g=150, mesure="1 gros oignon et 1/2", etat="cru", ref="04_018"),
        dict(nom="Piment frais", g=15, mesure="2 petits piments", etat="cru", ref="PIMENT"),
        dict(nom="Jus de citron", g=30, mesure="2 cuillères à soupe", etat="frais", ref="05_014"),
        dict(nom="Ail", g=12, mesure="3 gousses", etat="cru", ref="AIL"),
        dict(nom="Huile (sauce piment)", g=12, mesure="2 cuillères à café et 1/2", etat="—", ref="11_003"),
        dict(nom="Concombre ou chou pour crudité", g=200, mesure="1 concombre ou 1/4 de chou émincé", etat="cru",
             ref="04_005"),
        dict(nom="Carotte (crudité)", g=108, mesure="2 carottes moyennes de 120 g (≈ 108 g épluchées, râpées)",
             etat="crue, épluchée", ref="04_006"),
        dict(nom="Sel", g=4, mesure="1 cuillère à café rase", etat="—", ref="SEL"),
    ],
    poids_total_cuit_g=1500,
    hypothese_rendement="650 g de chair de poisson crue perdent ≈ 25 % d'eau au braisage → ≈ 490 g cuits. "
                        "Sauce piment crue ≈ 450 g ; crudités ≈ 520 g (aucune perte). Total ≈ 1 460 g, arrondi "
                        "à 1 500 g, soit 375 g par personne.",
    etapes=[
        "Écailler, vider et laver les poissons. Les inciser en trois endroits de chaque côté pour que la marinade "
        "pénètre et que la cuisson soit régulière.",
        "Écraser l'ail, la moitié de l'oignon, un piment, le jus de citron et la moitié du sel.",
        "Enduire les poissons de cette marinade, à l'extérieur et à l'intérieur. Laisser reposer 20 minutes.",
        "Préparer le braisier : braises vives sans flammes (les flammes carbonisent la peau).",
        "Poser les poissons sur la grille, cuire 10 à 12 minutes par face. Retourner une seule fois.",
        "Le poisson est cuit quand la chair se détache de l'arête centrale et que l'œil est blanc.",
        "SAUCE PIMENT : écraser grossièrement les tomates, le reste d'oignon et le piment. Ajouter l'huile, le "
        "sel restant et un filet de citron. Ne pas cuire.",
        "CRUDITÉS : émincer le concombre ou le chou, râper la carotte, assaisonner de citron et d'une pincée de "
        "sel.",
        "Servir immédiatement : 1/4 de poisson, 3 cuillères à soupe de sauce piment, une portion de crudités, "
        "et le féculent choisi.",
    ],
    technique_cuisson="Braisage à chaleur rayonnante sur braises, sans matière grasse ajoutée. La cuisson est "
                      "rapide (20 à 25 minutes), ce qui limite la perte en acides gras oméga-3 du poisson. "
                      "Sauce crue non cuite : préservation intégrale de la vitamine C de la tomate.",
    conseils=[
        "Choisir un poisson à l'œil brillant, aux branchies rouges et à la chair ferme.",
        "Ne pas huiler la grille : elle accroche moins si elle est bien chaude et si le poisson est sec.",
        "Retirer systématiquement les parties noircies ou carbonisées avant de manger.",
        "Sans braisier : four à 200 °C pendant 25 minutes, ou poêle très chaude sans huile.",
        "La sauce piment se prépare à l'avance et se conserve quelques heures à l'ombre.",
    ],
    adaptations=[
        "Cuisson sans matière grasse ajoutée : c'est l'atout majeur de cette fiche.",
        "Sauce piment crue à 3 g d'huile par personne, au lieu de sauces cuites à 10-20 g.",
        "Crudités systématiques : 130 g de légumes crus par personne, fibres et vitamine C intactes.",
        "Sel mesuré (1 g par personne) ; le citron remplace une partie du sel en renforçant le goût.",
    ],
    portion_repere=dict(g=375, mesure="1 assiette : 120 g de poisson braisé (chair) + 110 g de sauce piment + 130 g de crudités + féculent à part",
        texte="Repère à individualiser : 100 à 150 g de chair de poisson correspondent à une portion de "
              "protéine du Guide alimentaire du Bénin (critère : 15 g de protéines)."),
    assiette=dict(
        intro="Il manque un féculent : c'est la seule chose à décider, et sa quantité fait toute la différence.",
        feculent="Choisir un seul féculent : 185 à 250 g de pâte de maïs ou d'akassa (1 bol), ou 150 g de riz "
                 "cuit, ou 200 g d'igname bouillie, ou 60 g de gari sec, ou 150 g d'attiéké.",
        legumes="130 g de crudités + 110 g de sauce piment : l'apport en légumes est déjà correct.",
        proteine="120 g de chair de poisson ≈ 25 g de protéines : portion suffisante, ne pas ajouter de viande.",
        mg="3 g d'huile dans la sauce piment. Aucune autre matière grasse.",
        precautions="Le poisson braisé de rue est souvent servi avec une grande portion de féculent et une "
                    "boisson sucrée : ce sont ces deux éléments, pas le poisson, qui déséquilibrent le repas.",
        options=["Option équilibrée : 120 g de poisson + 185 g d'attiéké + crudités + eau.",
                 "Option pauvre en glucides : 150 g de poisson + 250 g de crudités et légumes vapeur, sans "
                 "féculent (à valider avec le soignant si traitement par insuline).",
                 "Option famille : 1 gros poisson braisé partagé en 4 + grande assiette de crudités + pâte pour "
                 "chacun selon l'activité."]),
    associations=["Attiéké", "Pâte de maïs", "Akassa", "Riz", "Gari", "Igname bouillie", "Plantain bouilli",
                  "Salade", "Avocat", "Bissap peu sucré"],
    precautions=[
        "Sel : ≈ 510 mg de sodium par portion (1,3 g de sel, 26 % du repère OMS) ; 1 cube (10 g) = +390 "
        "mg.",
        "Retirer les parties carbonisées (composés indésirables de la cuisson à haute température).",
        "Poisson de rue : fraîcheur, propreté du poste de braisage, absence de réchauffage répété.",
        "Allergie au poisson : contre-indiqué.",
        "Goutte, hyperuricémie : purines (poissons gras, petits poissons entiers) — voir soignant.",
    ],
    variantes="Poisson braisé au charbon, au four, à la poêle ; poisson frit ; poisson en sauce claire ; sauce "
              "piment crue ou cuite ; accompagnement attiéké, gari, plantain ou pâte. Version calculée : "
              "poisson braisé au charbon, sauce piment crue à 12 g d'huile pour 4, crudités concombre-carotte.",
    image="poisson_braise.jpg",
),
]
