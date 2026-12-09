"""PARTIE II — REDÉCOUVRIR NOS ALIMENTS LOCAUX.

Neuf sections : familles d'aliments, tableaux comparatifs calculés directement
depuis `05_calculs/composition_fao2010.csv` (valeurs par 100 g de partie
comestible) et fiches techniques des légumes locaux.
"""
import csv
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                                "06_graphisme"))
from charte import ALERTE, INDIGO, ROUGE_BRIQUE, VERT_OLIVE  # noqa: E402

CSV_FAO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                       "05_calculs", "composition_fao2010.csv")
CSV_COMP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                        "05_calculs", "composition_sources_complementaires.csv")


def _charge():
    tab = {}
    for chemin in (CSV_FAO, CSV_COMP):
        with open(chemin, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                if "code" not in row:  # CSV complémentaire : clés différentes
                    row = {**row, "code": row["id"], "aliment_fr": row["aliment"],
                           "na_mg": row.get("sodium_mg", "0")}
                tab[row["code"]] = row
    return tab


TAB = _charge()


def _f(v, fmt="{:.1f}"):
    try:
        return fmt.format(float(v))
    except (TypeError, ValueError):
        return "—"


def ligne_tab(code, nom=None):
    r = TAB[code]
    return [nom or r["aliment_fr"],
            _f(r["energie_kcal"], "{:.0f}"),
            _f(r["glucides_dispo_g"]),
            _f(r["fibres_g"]),
            _f(r["proteines_g"])]


ENTETE = ["Aliment (100 g, partie comestible)", "kcal", "Gluc. disp. (g)",
          "Fibres (g)", "Prot. (g)"]
REL = [0.44, 0.12, 0.16, 0.14, 0.14]

SECTIONS = [
    # ---------------------------------------------------------------- 1
    dict(
        num=1,
        titre="Céréales et féculents : le carburant de nos repas",
        chapeau="Maïs, mil, sorgho, riz : quatre grains nourrissent l'Afrique de l'Ouest. "
                "Aucun n'est ennemi du diabète : ce sont la mouture, la cuisson et le bol "
                "qui décident.",
        blocs=[
            ("p", "Le féculent est le socle du repas : il apporte l'énergie qui tient le "
                  "corps debout. Dans le diabète, on ne le supprime pas ; on le choisit, on "
                  "le mesure et on l'entoure. Un grain entier ou peu raffiné, cuit juste ce "
                  "qu'il faut, garde ses fibres et monte moins vite qu'une farine blanche "
                  "longuement cuite."),
            ("tableau", ENTETE,
             [ligne_tab("01_004", "Maïs blanc grain entier, cru"),
              ligne_tab("01_005", "Maïs blanc grain entier, bouilli"),
              ligne_tab("01_015", "Mil grain entier, cru"),
              ligne_tab("01_039", "Sorgho grain entier, cru"),
              ligne_tab("01_034", "Riz complet, cru"),
              ligne_tab("01_038", "Riz blanc, bouilli")], REL),
            ("p", "Lisez le tableau comme une carte, pas comme un verdict : le riz blanc "
                  "bouilli n'est pas « mauvais », il est simplement pauvre en fibres et vite "
                  "digéré — donc à entourer davantage (feuilles, protéine, un peu de gras) et "
                  "à servir en bol mesuré. Le mil et le sorgho entiers, eux, apportent deux à "
                  "trois fois plus de fibres : ce sont les meilleurs amis des repas du soir."),
            ("h3", "Et le fonio ?"),
            ("p", "Le fonio, petite céréale ancienne, revient sur les marchés du Nord. Il "
                  "n'est pas dans la table FAO 2010 consultée : ce livre ne publie donc pas "
                  "de chiffre pour lui. Par parenté (céréale entière peu raffinée), on le "
                  "traite comme le mil : portion mesurée, bien entouré. Niveau C : hypothèse "
                  "déclarée."),
            ("encadre", "Mouture et cuisson : les deux gestes qui changent tout",
                        ["Une farine fine très cuite (bouillie lisse, pâte longue) est "
                         "digérée vite : la glycémie monte plus fort.",
                         "Un grain concassé, une pâte ferme, une cuisson juste : la digestion "
                         "ralentit.",
                         "Refroidir puis réchauffer une pâte ou un riz forme un peu d'amidon "
                         "résistant : effet modeste mais réel. Niveau B : ce que disent les "
                         "études."], VERT_OLIVE),
            ("reteniens", [
                "Aucun féculent n'est interdit : on le mesure et on l'entoure.",
                "Grains entiers et peu raffinés = plus de fibres = montée plus douce.",
                "Farine fine + cuisson longue = digestion rapide : à réserver.",
            ]),
            ("demain", "Repérez le féculent le plus raffiné de votre semaine (farine blanche, "
                       "riz très cuit) et remplacez-le une fois par un grain entier ou une "
                       "cuisson plus ferme."),
        ],
    ),
    # ---------------------------------------------------------------- 2
    dict(
        num=2,
        titre="Tubercules et plantain : igname, manioc, patate douce",
        chapeau="L'igname des fêtes, le manioc de tous les jours, la patate douce sucrée, le "
                "plantain du bord de route : quatre féculents de racine et de fruit, quatre "
                "façons de les servir sans excès.",
        blocs=[
            ("tableau", ENTETE,
             [ligne_tab("02_019", "Igname tubercule, crue"),
              ligne_tab("02_001", "Manioc racine, cru"),
              ligne_tab("02_003", "Manioc bouilli"),
              ligne_tab("02_013", "Patate douce à chair jaune, crue"),
              ligne_tab("02_014", "Patate douce à chair jaune, bouillie"),
              ligne_tab("02_005", "Taro/macabo, cru"),
              ligne_tab("02_007", "Plantain mûr, cru"),
              ligne_tab("02_008", "Plantain mûr, bouilli")], REL),
            ("p", "L'igname est la racine des grandes occasions : elle se bouillit, se pile "
                  "en foufou, ou se frit. Bouillie et pilée sans excès d'huile, elle reste un "
                  "féculent honnête ; frite, elle double d'énergie à poids égal. Le manioc, "
                  "lui, se mange en gari, en foufou, en cossettes : le gari sec est dense "
                  "(60 g suffisent pour un bol), attention aux bols « remplis à ras »."),
            ("p", "La patate douce à chair jaune apporte en plus des caroténoïdes (la "
                  "couleur orange) : la bouillir avec la peau puis la peler garde ses "
                  "fibres. Le plantain, fruit féculent, se consomme mûr bouilli (doux) ou "
                  "vert en tajine de sauce : l'alloco frit reste un plat de fête."),
            ("encadre", "Pourquoi ce livre préfère le bouilli au frit",
                        "La friture ajoute 10 à 20 g d'huile par portion et dégrade une "
                        "partie des vitamines. Bouillir, cuire à la vapeur ou braiser sans "
                        "matière grasse conserve l'eau, les sels minéraux et le volume qui "
                        "rassasie. Quand la friture fait la fête, la portion rétrécit. "
                        "Niveau A : repère officiel.", ROUGE_BRIQUE),
            ("reteniens", [
                "Igname, manioc, patate, plantain : féculents à part entière, à mesurer.",
                "Bouilli et vapeur d'abord ; frit pour les fêtes, en portion de fête.",
                "Gari sec = concentré : 60 g = un bol reconstitué.",
            ]),
            ("demain", "Si vous fritiez cette semaine : choisissez un tubercule et cuisez-le "
                       "à l'eau ou à la vapeur, relevé d'une sauce aux herbes."),
        ],
    ),
    # ---------------------------------------------------------------- 3
    dict(
        num=3,
        titre="Légumineuses et oléagineux : les protéines du marché",
        chapeau="Niébé, voandzou, soja, arachide, egusi, afitin : six graines qui nourrissent "
                "sans élever, et qui remplacent souvent la viande sans appauvrir le plat.",
        blocs=[
            ("tableau", ENTETE,
             [ligne_tab("03_004", "Niébé sec, cru"),
              ligne_tab("03_007", "Niébé bouilli"),
              ligne_tab("03_001", "Voandzou sec, cru"),
              ligne_tab("03_008", "Soja sec, cru"),
              ligne_tab("06_010", "Arachide séchée, crue"),
              ligne_tab("06_013", "Graines de melon (egusi), crues"),
              ligne_tab("06_014", "Afitin (néré fermenté)")], REL),
            ("p", "Les légumineuses sont le double cadeau : protéines et fibres. Un bol de "
                  "niébé cuit (140 g) apporte environ 140 kcal, 8 à 9 g de protéines et 5 à "
                  "6 g de fibres : c'est l'assiette végétale la plus complète du marché. Le "
                  "soja, plus riche encore, se cuisine en bouillie non sucrée ou en tofu "
                  "local."),
            ("p", "Les oléagineux (arachide, egusi, afitin) assaisonnent et protègent : "
                  "l'afitin, graine fermentée du néré, donne le goût umami que l'on cherche "
                  "dans le cube — sans sodium ajouté. L'arachide et l'egusi apportent des "
                  "matières grasses : on les compte dans le total du repas, sans peur mais "
                  "avec mesure."),
            ("encadre", "Trempage et cuisson des légumineuses",
                        ["Tremper le niébé 6 à 12 h puis jeter l'eau : cuisson plus courte, "
                         "meilleure digestion.",
                         "Cuire complètement : une légumineuse ferme est indigeste.",
                         "Conserver l'eau de cuisson des légumineuses dans la sauce : les "
                         "minéraux partis dans l'eau reviennent dans l'assiette. "
                         "Niveau B : ce que disent les études."], VERT_OLIVE),
            ("reteniens", [
                "Légumineuses = protéines + fibres : le duo qui ralentit la glycémie.",
                "Afitin = umami sans sodium : l'allié des sauces sans cube.",
                "Oléagineux : précieux mais denses — une à deux cuillères par personne.",
            ]),
            ("demain", "Prévoyez un repas de niébé cette semaine : trempage la veille, "
                       "cuisson complète, sauce tomate-oignon sans cube."),
        ],
    ),
    # ---------------------------------------------------------------- 4
    dict(
        num=4,
        titre="Légumes locaux : la fiche technique de chaque feuille",
        chapeau="Onze légumes, onze gestes. Tous ne se cuisent pas de la même façon : certains "
                "perdent tout à trop bouillir, d'autres exigent une précaution. Fiches "
                "courtes, une par légume.",
        blocs=[
            ("h3", "Gombo"),
            ("p", "Frais, coupé fin, cuit 8 à 10 minutes : le mucilage épaissit la sauce sans "
                  "farine. Riche en fibres solubles (environ 3 g/100 g), il adoucit la "
                  "montée du sucre. Trop cuit, il tourne en eau ; frit, il se charge "
                  "d'huile."),
            ("h3", "Crincrin (feuilles de corchorus)"),
            ("p", "Feuilles filantes, lavées à trois eaux, cuites 10 à 15 minutes. Séchées, "
                  "elles se gardent sans frigo. Leur texture remplace l'okara dans les "
                  "sauces maigres."),
            ("h3", "Gboma / amarante"),
            ("p", "L'une des feuilles les plus consommées au Bénin. Cuisson courte (5 à 8 "
                  "minutes) : la vitamine C chute fortement à la cuisson prolongée (43 mg/100 "
                  "g crue contre 7,9 mg bouillie dans une étude sud-africaine). Feuilles "
                  "riches en calcium, fer et protéines sur matière sèche (15 à 16 %)."),
            ("h3", "Feuilles de manioc"),
            ("p", "Sécurité d'abord : pilage et cuisson longue à découvert obligatoires, "
                  "jamais crues ni croquantes — les feuilles mal cuites gardent des composés "
                  "cyanogéniques. Bien cuites, elles sont un légume sûr et nourrissant."),
            ("h3", "Vernonia (ndolé)"),
            ("p", "Feuille amère du Sud, lavée puis blanchie une fois pour adoucir. L'amertume "
                  "vient de composés sans danger ; ne pas la confondre avec une feuille "
                  "abîmée."),
            ("h3", "Tomate, oignon, piment"),
            ("p", "Le trio de base des sauces. La tomate cuite libère son lycopène ; l'oignon "
                  "et l'ail parfument sans sodium ; le piment relève sans sucre. Ce trio "
                  "remplace avantageusement le concentré industriel, souvent salé et sucré."),
            ("h3", "Carotte, aubergine, moringa"),
            ("p", "La carotte, crue râpée ou juste cuite, garde son croquant et ses "
                  "caroténoïdes. L'aubergine locale, peu calorique, boit l'huile : cuisez-la "
                  "à l'étouffée. Le moringa, feuille poudre d'appoint, se saupoudre en fin de "
                  "cuisson : trop cuit, il perd ses vitamines."),
            ("encadre", "Pourquoi ne pas tout bouillir à grande eau",
                        ["Les vitamines hydrosolubles (C, certaines B) partent dans l'eau "
                         "jetée : cuire à couvert, avec peu d'eau, ou réutiliser l'eau de "
                         "cuisson dans la sauce.",
                         "La cuisson courte garde couleur, croquant et micronutriments ; "
                         "la surcuisson transforme un légume en eau verte.",
                         "Les feuilles se lavent ENTIÈRES avant découpe : coupées d'abord, "
                         "elles perdent leurs sucs au lavage. Niveau B : ce que disent les "
                         "études."], INDIGO),
            ("reteniens", [
                "Chaque feuille a son temps de cuisson : court pour le gboma, long pour le "
                "manioc.",
                "Peu d'eau, couvercle, et l'eau de cuisson retourne dans la sauce.",
                "Laver entier, couper après : le geste qui garde les sucs.",
            ]),
            ("demain", "Choisissez une feuille que vous cuisez toujours longtemps et "
                       "essayez une cuisson courte à couvert sur une petite quantité : "
                       "comparez couleur et goût."),
        ],
    ),
    # ---------------------------------------------------------------- 5
    dict(
        num=5,
        titre="Fruits locaux : sucre naturel, fibres et saisons",
        chapeau="Le fruit entier n'est pas un dessert : c'est une portion de glucides "
                "accompagnée de fibres. Encore faut-il savoir lequel, combien, et quand.",
        blocs=[
            ("tableau", ENTETE,
             [ligne_tab("05_017", "Papaye mûre"),
              ligne_tab("05_015", "Mangue mûre"),
              ligne_tab("05_003", "Banane fruit"),
              ligne_tab("05_016", "Orange"),
              ligne_tab("05_010", "Goyave"),
              ligne_tab("05_018", "Ananas pulpe"),
              ligne_tab("05_022", "Pastèque"),
              ligne_tab("05_002", "Avocat pulpe")], REL),
            ("p", "Le repère officiel du Guide alimentaire du Bénin : une portion de fruit "
                  "apporte environ 15 g de glucides — une papaye moyenne (150 g), une orange, "
                  "une demi-mangue. Une à deux portions par jour, en fruit entier, à la fin "
                  "du repas ou en collation accompagnée (arachides, niébé), montent peu."),
            ("p", "Ce qui change tout : la forme. Le fruit entier garde ses fibres ; le jus, "
                  "même pressé maison, les perd et concentre le sucre. La mangue très mûre "
                  "est plus sucrée que la mangue ferme ; la banane tachetée plus que la "
                  "banane verte. Ce ne sont pas des interdits : ce sont des choix informés."),
            ("h3", "Le calendrier du marché"),
            ("tableau", ["Saison", "Fruits au meilleur prix"],
             [["Déc. – févr.", "Orange, mandarine, papaye, ananas"],
              ["Mars – mai", "Mangue, ananas, papaye"],
              ["Juin – août", "Banane, papaye, pastèque, pomme de cajou"],
              ["Sept. – nov.", "Papaye, banane, orange précoce, avocat"]],
             [0.30, 0.70]),
            ("reteniens", [
                "Fruit entier = glucides + fibres : une à deux portions par jour.",
                "Le jus, même maison, concentre le sucre et perd les fibres.",
                "Acheter en saison : meilleur prix, meilleur goût, moins de perte.",
            ]),
            ("demain", "Remplacez une boisson ou un biscuit sucré de votre journée par un "
                       "fruit entier de saison, mangé avec une poignée d'arachides."),
        ],
    ),
    # ---------------------------------------------------------------- 6
    dict(
        num=6,
        titre="Poissons et protéines : frais, fumé, séché, wagashi",
        chapeau="La protéine ne monte pas la glycémie : elle rassasie et protège le muscle. "
                "Encore faut-il choisir la forme — et connaître les précautions du fumé et "
                "du séché.",
        blocs=[
            ("tableau", ENTETE,
             [ligne_tab("09_006", "Perche blanche (mérou)"),
              ligne_tab("09_004", "Sardine"),
              ligne_tab("09_003", "Maquereau espagnol"),
              ligne_tab("09_005", "Thon"),
              ligne_tab("08_001", "Œuf entier"),
              ligne_tab("07_003", "Poulet (chair)"),
              ligne_tab("T3", "Wagashi (fromage peulh)"),
              ligne_tab("T4", "Poisson fumé")], REL),
            ("p", "Le poisson frais du littoral et des fleuves reste la protéine la plus "
                  "maigre et la moins chère du repas : une paume (90 à 100 g) apporte 18 à "
                  "22 g de protéines. Les petits poissons entiers (sardines, anchois) "
                  "apportent en plus du calcium — mais aussi des purines pour les personnes "
                  "souffrant de goutte."),
            ("p", "Le poisson fumé parfume les sauces avec très peu de quantité : c'est un "
                  "condiment protéiné, pas une portion principale. Son sodium n'est pas "
                  "chiffré dans les tables consultées : les fiches qui l'utilisent le "
                  "signalent et ne resalent pas. Le wagashi, fromage peulh grillé, est la "
                  "protéine végétale-laitière du Nord : 15 à 20 g de protéines par tranche de "
                  "100 g, selon les analyses béninoises."),
            ("encadre", "Frais, fumé, séché : trois précautions",
                        ["Frais : œil brillant, branchies rouges, odeur marine — un poisson "
                         "mal conservé donne des intoxications histaminiques.",
                         "Fumé : rincer, retirer les parties carbonisées, petite quantité.",
                         "Séché : vérifier l'absence de moisissure et de parasites avant "
                         "trempage. Niveau B : ce que disent les études."], ALERTE),
            ("reteniens", [
                "Une paume de protéine par repas : poisson, œuf, wagashi, niébé.",
                "Le fumé assaisonne, le frais nourrit.",
                "Fraîcheur et propreté avant tout : le prix bas ne compense pas le risque.",
            ]),
            ("demain", "Au prochain marché, appliquez le test des trois signes (œil, "
                       "branchies, odeur) avant d'acheter votre poisson."),
        ],
    ),
    # ---------------------------------------------------------------- 7
    dict(
        num=7,
        titre="Matières grasses : mesurer sans supprimer",
        chapeau="L'huile de palme rouge n'est pas un ennemi : c'est une source de provitamine "
                "A et de saveur. Le problème n'est jamais l'huile — c'est la louche.",
        blocs=[
            ("tableau", ENTETE,
             [ligne_tab("11_004", "Huile de palme rouge"),
              ligne_tab("11_003", "Huile d'arachide"),
              ligne_tab("11_002", "Huile de coco"),
              ligne_tab("06_017", "Amandes de palme"),
              ligne_tab("06_003", "Noix de coco, amande")], REL),
            ("p", "Toutes les huiles apportent environ 900 kcal pour 100 g : c'est l'aliment "
                  "le plus dense de la cuisine. Une cuillère à soupe = 13 g = 117 kcal. Dans "
                  "une sauce pour quatre personnes, 80 g d'huile de palme rouge suffisent à "
                  "porter la couleur, la saveur et la provitamine A : au-delà, le repas "
                  "double d'énergie sans nourrir davantage."),
            ("p", "L'huile de palme rouge supporte mal la friture prolongée : chauffée "
                  "jusqu'au point de fumée, elle se dégrade. Pour frire, préférez des "
                  "cuissons courtes et comptez-les dans la semaine. L'huile d'arachide, "
                  "neutre, sert aux cuissons vives ; la coco, parfumée, reste occasionnelle."),
            ("encadre", "Le pouce comme mesure",
                        "La matière grasse ajoutée du repas tient dans un pouce entier par "
                        "personne : huile de la sauce, pâte d'arachide, amandes pilées. "
                        "Au-delà de deux pouces par jour, l'énergie déborde sans que la "
                        "satiété suive. Niveau A : repère officiel adapté.", VERT_OLIVE),
            ("reteniens", [
                "Huile = 900 kcal/100 g : la densité la plus haute de la cuisine.",
                "Palme rouge = provitamine A : on la garde, on la mesure.",
                "Point de fumée = stop : une huile qui fume se dégrade.",
            ]),
            ("demain", "Mesurez l'huile de votre prochaine sauce à la cuillère, avant de la "
                       "verser : notez le nombre de cuillères par personne."),
        ],
    ),
    # ---------------------------------------------------------------- 8
    dict(
        num=8,
        titre="Boissons : ce qui se boit, ce qui se paie cher en sucre",
        chapeau="L'eau reste la seule boisson indispensable. Tout le reste se choisit en "
                "connaissance : bissap sans sucre, ginger, sodas, jus industriels, alcool.",
        blocs=[
            ("p", "Le bissap (infusion de calyces d'hibiscus), le ginger (gingembre pilé) et "
                  "les tisanes de menthe ou de citronnelle ne contiennent aucun glucide tant "
                  "qu'on n'y ajoute pas de sucre : ce sont les boissons de fête sans "
                  "conséquence glycémique. Le problème arrive avec le sucre ajouté : un "
                  "verre de bissap de rue peut cacher 20 à 30 g de sucre, soit la moitié du "
                  "repère quotidien de sucres libres."),
            ("p", "Les sodas et jus industriels apportent 10 à 12 g de sucre par verre de "
                  "215 ml : deux verres = le maximum de sucres libres d'une journée. Les "
                  "« jus » reconstitués et boissons lactées sucrées cumulent sucre et "
                  "gras. L'alcool, lui, fait baisser la glycémie plusieurs heures : jamais à "
                  "jeun, surtout sous insuline ou sulfamides."),
            ("tableau", ["Boisson (verre bamboo, 215 ml)", "Sucres ajoutés typiques"],
             [["Eau, eau de coco fraîche", "0 g"],
              ["Bissap / ginger sans sucre", "0 g"],
              ["Bissap de rue sucré", "20 à 30 g"],
              ["Soda, jus industriel", "22 à 26 g"],
              ["Koko sucré (bol 250 ml)", "15 à 20 g"]],
             [0.60, 0.40]),
            ("encadre", "La règle du verre",
                        "Une boisson sucrée se compte comme un aliment : elle entre dans les "
                        "50 g de sucres libres du jour (OMS), et idéalement beaucoup moins. "
                        "Servie à un repas de fête, elle remplace le sucre du dessert — elle "
                        "ne s'y ajoute pas. Niveau A : repère officiel.", ROUGE_BRIQUE),
            ("reteniens", [
                "Eau, bissap et ginger sans sucre : les boissons du quotidien.",
                "Un verre de soda = la moitié du repère quotidien de sucres libres.",
                "Alcool jamais à jeun : hypoglycémie retardée.",
            ]),
            ("demain", "Préparez un bissap ou un ginger sans sucre pour la maison : "
                       "infusion, citron, menthe — et le sucre reste dans le placard."),
        ],
    ),
    # ---------------------------------------------------------------- 9
    dict(
        num=9,
        titre="Produits transformés : lire les sucres et sels cachés",
        chapeau="Cube, biscuit, margarine, yaourt sucré, pain de mie : le sucre et le sel se "
                "cachent là où personne ne les cherche. Trois réflexes suffisent.",
        blocs=[
            ("h3", "Le cube d'assaisonnement"),
            ("p", "Un cube de 10 g apporte 1,5 à 2 g de sodium, soit 4 à 5 g de sel : un seul "
                  "cube dans une marmite familiale couvre la moitié du repère OMS de la "
                  "journée. Au sud-Bénin, les cubes fournissent environ 39 % du sel consommé. "
                  "Les recettes de ce livre s'en passent : afitin, ail, oignon, gingembre, "
                  "piment et citron donnent le goût. Le cube reste une option, chiffrée."),
            ("h3", "Biscuits, pains, margarines, yaourts"),
            ("p", "Un biscuit sec du commerce apporte 4 à 5 g de sucre et 2 à 3 g de gras par "
                  "unité ; le pain de mie, de la farine ultra-raffinée et parfois du sucre ; "
                  "les yaourts parfumés, 12 à 15 g de sucre par pot. Ce ne sont pas des "
                  "poisons : ce sont des aliments de dépannage, à compter dans la journée."),
            ("h3", "Trois réflexes de lecture"),
            ("ol", [
                "Regarder l'ordre de la liste d'ingrédients : si sucre, sirop ou sel "
                "apparaissent dans les trois premiers, le produit en est plein.",
                "Chercher les noms cachés du sucre : sirop de glucose, maltodextrine, "
                "dextrose, « arôme » sucré.",
                "Comparer le sodium pour 100 g : au-delà de 1,2 g de sel (0,5 g de sodium) "
                "pour 100 g, le produit est très salé.",
            ]),
            ("encadre", "Transformé ne veut pas dire mauvais",
                        "Le gari, l'attiéké, la farine de maïs sont des transformés "
                        "traditionnels : fermentés, séchés, ils se conservent sans frigo et "
                        "nourrissent bien. Ce chapitre vise les transformés industriels "
                        "ultra-sucreux ou ultra-salés, pas le savoir-faire local. "
                        "Niveau C : hypothèse déclarée.", VERT_OLIVE),
            ("reteniens", [
                "Un cube = la moitié du sel du jour : les aromates le remplacent.",
                "Sucre ou sel en tête de liste = produit plein de sucre ou de sel.",
                "Transformé traditionnel ≠ ultra-transformé industriel.",
            ]),
            ("demain", "Prenez un paquet de votre placard et lisez les trois premiers "
                       "ingrédients : notez ce que vous y trouvez."),
        ],
    ),
]
