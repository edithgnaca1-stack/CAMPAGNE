"PARTIE V, BOÎTE À OUTILS.\n\nSections de référence : portions, équivalences, douze assiettes composées,\nmenus sur sept jours, listes de courses, calendrier du marché, glossaire,\nméthode de calcul, bibliographie, remerciements. Les assiettes sont dessinées\npar le moteur `assiette.dessiner_assiette` via le bloc (« assiette »)."

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                                "06_graphisme"))
from charte import ALERTE, INDIGO, ROUGE_BRIQUE, VERT_OLIVE  # noqa: E402

import json as _json

_CHEMIN_INDEX = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             "index_lignes.json")
try:
    with open(_CHEMIN_INDEX, encoding="utf-8") as _f:
        INDEX_LIGNES = _json.load(_f)
except OSError:
    INDEX_LIGNES = []

SECTIONS = [
    # ---------------------------------------------------------------- 1
    dict(
        num=1,
        titre="Tableau des portions repères",
        chapeau="Toutes les portions du livre, en grammes et en mesures ménagères "
                "béninoises. Une page à photocopier pour le mur de la cuisine.",
        blocs=[
            ("tableau", ["Aliment cuit", "Portion repère", "Mesure ménagère"],
             [["Pâte de maïs (akassa, pâte rouge)", "185 g", "1 bol moyen (250 ml)"],
              ["Riz cuit", "220 g", "1 bol moyen"],
              ["Gari sec / reconstitué", "60 g / 180 g", "4 c. à s. bombées / 1 bol"],
              ["Foufou d'igname", "200 g", "1 bol moyen"],
              ["Patate douce bouillie", "200 g", "1 bol moyen"],
              ["Plantain bouilli", "180 g", "1 bol moyen"],
              ["Niébé cuit", "140 g", "1 bol moyen"],
              ["Feuilles cuites (gboma, crincrin)", "150 g", "1 bonne poignée"],
              ["Gombo cuit", "150 g", "1 bol moyen"],
              ["Poisson frais cuit", "100 g", "1 paume"],
              ["Poulet cuit", "90 g", "1 paume"],
              ["Œuf", "50 g", "1 unité"],
              ["Wagashi grillé", "80 g", "1 tranche épaisse"],
              ["Huile (toutes)", "13 g", "1 c. à s."],
              ["Papaye, mangue", "150 g", "1 part moyenne"],
              ["Orange", "130 g", "1 unité"]],
             [0.46, 0.22, 0.32]),
            ("p", "Ces repères viennent du Guide alimentaire du Bénin quand il en publie "
                  "(féculents cuits 50 g de glucides, protéines 15 g, fruits 15 g) et des "
                  "tables de composition pour les grammes correspondants. Ils sont un point "
                  "de départ : votre soignant ajuste."),
            ("encadre", "Les portions au quotidien",
                        ["Choisissez un féculent, une protéine, un à deux légumes par "
                         "repas.",
                         "Mesurez une semaine avec le bol et la paume : ensuite l'œil "
                         "suffit.",
                         "En cas de doute entre deux portions, prenez la plus petite et "
                         "complétez en feuilles.",
                         ""], INDIGO),
            ("reteniens", [
                "Bol 250 ml, paume, poignée, cuillère : quatre mesures, zéro balance.",
                "Le féculent se mesure, le légume se remplit.",
                "Une semaine de mesure suffit à caler l'œil.",
            ]),
            ("demain", "Notez ce tableau au dos d'une porte de cuisine ou dans votre "
                       "téléphone : il doit être consultable pendant le service."),
        ],
    ),
    # ---------------------------------------------------------------- 2
    dict(
        num=2,
        titre="Équivalences en mesures ménagères",
        chapeau="Bol de 250 ml, verre bamboo de 215 ml, louche, poignée, cuillères : ce que "
                "tient chaque objet de la cuisine, aliment par aliment.",
        blocs=[
            ("tableau", ["Mesure", "Contenance", "Équivalents courants"],
             [["Bol moyen de service", "250 ml", "185 g pâte cuite · 220 g riz cuit · "
                                                "140 g niébé cuit"],
              ["Verre bamboo", "215 ml", "1 verre d'eau · ½ bol · 1 portion de fruit "
                                          "liquide non sucré"],
              ["Louche de service", "≈ 120 ml", "½ bol · 1 portion de sauce feuilles"],
              ["Poignée creuse (adulte)", "—", "1 portion de feuilles crues · 1 portion "
                                              "de légumineuse sèche"],
              ["Poing fermé", "—", "1 portion de féculent cuit (repas léger)"],
              ["Paume (sans doigts)", "—", "1 portion de protéine (90-100 g cuit)"],
              ["Pouce entier", "—", "1 portion de matière grasse ajoutée"],
              ["Cuillère à soupe", "15 ml", "13 g d'huile · 15 g de gari sec"],
              ["Cuillère à café", "5 ml", "5 g de sel (repère max/j : 1 c. à c. rase)"]],
             [0.30, 0.16, 0.54]),
            ("p", "Ces équivalences ont été vérifiées sur les aliments du livre : un bol "
                  "moyen rempli de pâte cuite pèse environ 185 g, contre 587 g observés en "
                  "moyenne dans une étude de consommation au sud-Bénin (Levesque, Delisle & "
                  "Agueh, 2014). Cet écart explique une grande part des glycémies "
                  "incomprises : ce n'est pas la recette, c'est le bol."),
            ("encadre", "Fabriquez votre bol repère",
                        "Prenez le bol le plus courant de la maison, remplissez-le d'eau à ras bord et versez cette eau dans une bouteille graduée ou dans des verres bamboo comptés : vous connaîtrez son volume réel. Marquez-le d'un trait de peinture : c'est désormais LE bol repère de la famille.", VERT_OLIVE),
            ("reteniens", [
                "Un bol = 250 ml = 185 g de pâte cuite, pas 500 g.",
                "Louche = ½ bol ; paume = protéine ; pouce = gras.",
                "Le bol repère marqué d'un trait règle la maison entière.",
            ]),
            ("demain", "Mesurez aujourd'hui le volume réel de votre bol habituel avec de "
                       "l'eau et un verre bamboo : notez le chiffre."),
        ],
    ),
    # ---------------------------------------------------------------- 3
    dict(
        num=3,
        titre="Douze assiettes composées, du matin au soir",
        chapeau="Douze modèles d'assiette dessinés à l'échelle du livre : midi, soir, "
                "déjeuner léger, repas de fête adapté. Regardez les proportions, pas les "
                "grammes.",
        blocs=[
            ("assiette", {"feculent": 120, "legume": 220, "proteine": 90,
                          "matiere_grasse": 10},
             "Midi type : pâte rouge, sauce gboma au poisson", False, 46),
            ("p", "L'assiette de midi la plus courante du livre : un quart de féculent, la "
                  "moitié en feuilles, un quart de protéine, un filet d'huile de palme "
                  "rouge dans la sauce."),
            ("assiette", {"feculent": 100, "legume": 260, "proteine": 80,
                          "matiere_grasse": 8},
             "Soir léger : riz complet, gombo, niébé", False, 46),
            ("p", "Le soir, le féculent recule d'un cran et les légumes gagnent : digestion "
                  "plus calme, glycémie du réveil plus basse."),
            ("assiette", {"feculent": 90, "legume": 200, "proteine": 110,
                          "matiere_grasse": 12},
             "Repas de travail physique : foufou, feuilles, poulet", False, 46),
            ("p", "Journée de champ ou de chantier : la protéine et le féculent remontent "
                  "d'un cran, les feuilles restent majoritaires."),
            ("assiette", {"feculent": 140, "legume": 180, "proteine": 90,
                          "matiere_grasse": 10},
             "Matin nourrissant : bouillie épaisse, œuf, papaye en marge", False, 46),
            ("p", "Le matin, la bouillie non sucrée tient lieu de féculent ; l'œuf et le "
                  "fruit complètent sans alourdir."),
            ("assiette", {"feculent": 110, "legume": 240, "proteine": 100,
                          "matiere_grasse": 9},
             "Gargote maîtrisée : riz, salade, poisson braisé", False, 46),
            ("p", "Dehors, la même logique tient : féculent d'un quart, cru et feuilles "
                  "d'une moitié, poisson d'un quart."),
            ("assiette", {"feculent": 130, "legume": 200, "proteine": 95,
                          "matiere_grasse": 11},
             "Fête adaptée : igname pilée, sauce feuilles, viande maigre", False, 46),
            ("p", "Même le plat d'honneur se range dans l'assiette repère : c'est le second "
                  "service, pas le premier, qui déborde."),
            ("reteniens", [
                "Moitié légumes, quart féculent, quart protéine : la forme ne change pas.",
                "Le soir, le féculent recule ; le jour de force, il avance d'un cran.",
                "Regardez la forme de l'assiette, pas la balance.",
            ]),
            ("demain", "Composez demain midi une assiette en suivant la forme dessinée, "
                       "puis comparez-la à votre assiette habituelle : notez la différence "
                       "visible."),
        ],
    ),
    # ---------------------------------------------------------------- 4
    dict(
        num=4,
        titre="Menus types sur sept jours",
        chapeau="Une semaine complète, matin-midi-soir, bâtie avec les recettes de la "
                "Partie III et les repères de la Partie V. À recopier, à adapter.",
        blocs=[
            ("tableau", ["Jour", "Matin", "Midi", "Soir"],
             [["Lun", "Koko non sucré + beignet niébé", "Pâte rouge + sauce gboma poisson",
               "Riz complet + niébé tomate"],
              ["Mar", "Bouillie mil + arachides", "Akassa + sauce crincrin maquereau",
               "Igname bouillie + sauce feuilles"],
              ["Mer", "Papaye + œuf mollet", "Riz + poulet sauce légère + salade",
               "Pâte rouge + gombo niébé"],
              ["Jeu", "Koko + banane", "Foufou + sauce feuilles de manioc poisson",
               "Soupe légumes + wagashi grillé"],
              ["Ven", "Bouillie koko + pomme de cajou", "Pâte + sauce arachide poulet",
               "Riz complet + poisson braisé + crudités"],
              ["Sam", "Ananas + beignet niébé", "Attiéké maison + poisson grillé",
               "Patate douce + sauce gboma œuf"],
              ["Dim", "Pâte légère + sauce tomate-œuf", "Repas de famille (plat d'honneur)",
               "Dîner léger : feuilles + niébé + ½ bol"]],
             [0.10, 0.27, 0.33, 0.30]),
            ("p", "Chaque ligne respecte la trame : féculent mesuré, protéine présente deux "
                  "fois par jour, feuilles à midi et au soir, fruit au matin ou en "
                  "collation. Les collations (fruit + oléagineux, yaourt nature, bissap "
                  "sans sucre) se placent entre les repas selon la faim et le traitement."),
            ("encadre", "Intervertir sans recompter",
                        "Dans ce menu, tous les midis sont interchangeables entre eux, et tous les soirs entre eux : ils ont la même forme d'assiette. Changer l'ordre des jours ne change donc rien à l'équilibre de la semaine, c'est le principe qui rend ce menu vivable.", INDIGO),
            ("reteniens", [
                "Sept jours écrits : plus de décision à prendre au réveil.",
                "Midis interchangeables, soirs interchangeables.",
                "Le dimanche garde son plat d'honneur, en assiette repère.",
            ]),
            ("demain", "Recopiez cette semaine sur une feuille visible, et cochez chaque "
                       "repas fait : à la fin, vous verrez vos trois points forts."),
        ],
    ),
    # ---------------------------------------------------------------- 5
    dict(
        num=5,
        titre="Listes de courses et calendrier du marché",
        chapeau="Deux listes prêtes à l'emploi, semaine ordinaire, semaine de fête, et le calendrier mois par mois de ce que le marché donne en abondance.",
        blocs=[
            ("h3", "Liste « semaine ordinaire » (4 personnes)"),
            ("ul", [
                "Sec : maïs grain 2 kg, riz 2 kg, niébé 1 kg, gari 1 kg, arachide 500 g.",
                "Racines et fruits féculents : igname ou manioc 3 kg, plantain 1 régime.",
                "Feuilles : gboma 2 bottes, crincrin 1 botte, gombo 500 g.",
                "Frais : tomate 1 kg, oignon 500 g, piment, ail, gingembre, citron.",
                "Protéines : poisson frais 1,5 kg, poisson fumé 200 g, œufs 10, wagashi "
                "400 g.",
                "Fruits : 6 pièces de saison. Huile de palme rouge 1 l. Sel 250 g.",
            ]),
            ("h3", "Liste « semaine de fête » (ajouts)"),
            ("ul", [
                "Igname supplémentaire 2 kg (pilée), viande ou volaille 1,5 kg.",
                "Huile de friture 1 l (comptée dans la semaine), épices de fête.",
                "Fruits d'honneur : ananas, papaye mûre, oranges.",
                "Bissap sec et gingembre pour les boissons sans sucre.",
            ]),
            ("h3", "Calendrier d'abondance"),
            ("tableau", ["Mois", "Au meilleur prix"],
             [["Janv. – mars", "Orange, mandarine, ananas, papaye, igname nouvelle"],
              ["Avil – juin", "Mangue, ananas, papaye, maïs frais"],
              ["Juil. – sept.", "Banane, pastèque, pomme de cajou, tomate de saison"],
              ["Oct. – déc.", "Papaye, orange précoce, avocat, igname de garde"]],
             [0.28, 0.72]),
            ("encadre", "La règle de l'abondance",
                        "Un aliment en saison est moins cher, plus goûteux et se conserve mieux. Construire les menus du mois sur deux fruits et deux feuilles de saison couvre tous les besoins sans importation ni surprix.", VERT_OLIVE),
            ("reteniens", [
                "Deux listes : ordinaire et fête, la fête s'ajoute, elle ne remplace pas.",
                "Le calendrier commande les menus du mois.",
                "Sec d'abord, frais le jour de cuisson.",
            ]),
            ("demain", "Recopiez la liste « semaine ordinaire » et barredez ce que vous "
                       "avez déjà : ce qui reste est votre prochaine course."),
        ],
    ),
    # ---------------------------------------------------------------- 6
    dict(
        num=6,
        titre="Glossaire : fon, français, cuisine",
        chapeau="Les mots du marché et de la cuisine, expliqués simplement. Certains varient "
                "d'une région à l'autre : c'est normal, la langue suit le plat.",
        blocs=[
            ("tableau", ["Terme", "Ce que c'est"],
             [["Akassa", "Pâte de maïs fermenté cuite, enveloppée en feuilles"],
              ["Afitin / soumbala", "Graines de néré fermentées, assaisonnement umami"],
              ["Alloco", "Plantain mûr frit en morceaux"],
              ["Attiéké", "Semoule de manioc fermenté cuite vapeur"],
              ["Bissap", "Infusion de calyces d'hibiscus, bue froide"],
              ["Crincrin", "Feuilles de corchorus, sauce filante"],
              ["Foufou", "Pâte pilée d'igname ou de manioc"],
              ["Gari", "Semoule de manioc fermentée grillée, sèche ou reconstituée"],
              ["Gboma", "Feuilles d'amarante, base de sauce verte"],
              ["Ginger", "Boisson de gingembre pilé, souvent sucrée en rue"],
              ["Koko", "Bouillie de maïs fermenté, matin"],
              ["Wagashi", "Fromage frais peulh, grillé ou en sauce"],
              ["Vernonia / ndolé", "Feuille amère du Sud, blanchie"],
              ["Voandzou", "Petite légumineuse souterraine (pois de terre)"],
              ["Egusi", "Graines de melon pilées, lient les sauces"],
              ["Bol moyen", "Bol de service courant, repère 250 ml du livre"]],
             [0.30, 0.70]),
            ("p", "Ce glossaire ne prétend pas à l'uniformité : le même plat change de nom "
                  "entre Cotonou, Parakou et Porto-Novo. Quand deux noms désignent la même "
                  "chose, les fiches de recettes citent les deux."),
            ("reteniens", [
                "Un mot = un aliment précis : c'est lui qui porte la portion repère.",
                "Les noms varient par région, les gestes restent.",
            ]),
            ("demain", "Ajoutez à ce glossaire les deux mots de votre langue que le livre "
                       "n'a pas : il devient le vôtre."),
        ],
    ),
    # ---------------------------------------------------------------- 7
    dict(
        num=7,
        titre="Valeurs nutritionnelles : sources et limites",
        chapeau="Sources et limites des estimations nutritionnelles : origine des données et "
                "ce qu'ils ne savent pas dire.",
        blocs=[
            ("h3", "Les sources"),
            ("ul", [
                "Table de composition FAO 2010 (FAO/INFOODS) pour les aliments africains "
                "courants, par 100 g de partie comestible.",
                "Tables complémentaires béninoises et ouest-africaines pour gari, attiéké, "
                "wagashi, poisson fumé, gboma, cube, pâtes cuites.",
                "Repères officiels : Guide alimentaire du Bénin, OMS (sel < 5 g/j, sucres "
                "libres < 50 g/j, fibres ≥ 25 g/j), ADA 2025 (14 g de fibres/1 000 kcal).",
            ]),
            ("h3", "La méthode"),
            ("ol", [
                "Chaque recette est décomposée en ingrédients pesés crus ou cuits selon le "
                "cas, avec facteur de partie comestible.",
                "L'énergie est calculée par les facteurs d'Atwater (4 kcal/g glucides et "
                "protéines, 9 kcal/g lipides, 2 kcal/g fibres).",
                "Les glucides annoncés sont les glucides disponibles (totaux moins fibres) : "
                "ce sont eux qui montent la glycémie.",
                "Le sodium est converti en sel (sel = sodium × 2,5) et comparé au repère "
                "OMS ; un cube optionnel est toujours chiffré à part (+390 mg de sodium).",
                "Les écarts de cohérence retenus sont de ±20 % pour l'énergie et ±30 % pour le "
                "sodium par rapport aux références.",
            ]),
            ("h3", "Les limites, dites clairement"),
            ("ul", [
                "Les tables donnent des moyennes : votre igname n'est pas celle du voisin.",
                "Aucune valeur d'index glycémique propre à ces recettes béninoises n'est retenue ici faute de mesure vérifiable. L'absence de valeur dans le guide ne prouve pas l'absence de toute étude.",
                "Les pertes de cuisson en vitamines sont estimées, pas mesurées en "
                "laboratoire.",
                "Ces valeurs informent ; elles ne remplacent jamais l'avis de votre "
                "soignant.",
            ]),
            ("encadre", "Pourquoi annoncer des glucides « disponibles »",
                        "Les fibres traversent l'intestin sans passer dans le sang : les compter dans les glucides qui montent la glycémie surestimerait l'effet du plat. Annoncer les glucides disponibles rapproche le chiffre de ce que votre corps reçoit vraiment.", INDIGO),
            ("reteniens", [
                "FAO 2010 + tables béninoises + repères OMS/Bénin/ADA.",
                "Atwater 4-4-9-2, glucides disponibles, sel = sodium × 2,5.",
                "Les estimations ne sont pas des analyses de laboratoire.",
            ]),
            ("demain", "Relisez une fiche de la Partie III en sachant ceci : vous saurez "
                       "désormais d'où vient chacun de ses chiffres."),
        ],
    ),
    # ---------------------------------------------------------------- 8
    dict(
        num=8,
        titre="Bibliographie et contacts utiles",
        chapeau="Les documents et institutions sur lesquels ce livre s'appuie, et où "
                "trouver de l'aide près de chez vous.",
        blocs=[
            ("h3", "Sources principales"),
            ("ul", [
                "FAO/INFOODS, Table de composition des aliments d'Afrique de l'Ouest, 2010.",
                "Guide alimentaire du Bénin (repères de portions et de consommation).",
                "Organisation mondiale de la Santé : sel et sodium, sucres libres, fibres "
                "(repères adultes).",
                "American Diabetes Association, Standards of Care 2025 : fibres et "
                "assiette.",
                "Levesque, Delisle & Agueh (2014) : consommation et portions au "
                "sud-Bénin.",
                "Étude STEPS Bénin 2008 et enquêtes urbaines (Cotonou, Porto-Novo) : "
                "prévalence du diabète.",
                "CNHU-HKM de Cotonou (2021) : profil des diabétiques suivis.",
                "Fédération internationale du diabète, Atlas 2021 : Afrique, 24,6 millions "
                "de personnes diabétiques.",
            ]),
            ("h3", "Contacts utiles"),
            ("ul", [
                "Centre national hospitalier et universitaire (CNHU-HKM) de Cotonou, "
                "service de diabétologie.",
                "Hôpitaux de zone et centres de santé communaux : consultation de suivi et "
                "éducation thérapeutique.",
                "Associations de personnes diabétiques du Bénin : groupes d'entraide et "
                "causeries cuisine.",
                "Votre pharmacie de quartier : lecture des étiquettes et conservation des "
                "traitements.",
            ]),
            ("encadre", "Avertissement",
                        "Ce livre est un outil d'éducation alimentaire. Il ne remplace ni "
                        "un diagnostic, ni une prescription, ni le suivi de votre équipe "
                        "soignante. Toute modification importante de votre alimentation "
                        "sous traitement (insuline, sulfamides) doit être accompagnée : "
                        "les doses se règlent avec le soignant, pas avec un livre.",
                        ALERTE),
            ("reteniens", [
                "Des sources nommées, des limites déclarées.",
                "Le soignant reste le pilote ; le livre tient la carte.",
            ]),
            ("demain", "Notez dans ce livre le numéro de votre service de suivi : il doit "
                       "être trouvable en dix secondes un jour de doute."),
        ],
    ),
]

SECTIONS.append(
    dict(
        num=9,
        titre="Index alphabétique : aliments et notions du livre",
        chapeau="Où trouver chaque aliment, chaque geste et chaque chiffre : les "
                "folios renvoient aux pages du livre.",
        blocs=[
            ("p", "Chaque entrée renvoie aux "
                  "pages où le terme apparaît vraiment, en tête de chapitre, dans un "
                  "tableau ou dans une fiche. Les variantes locales sont regroupées "
                  "sous le nom le plus courant au marché."),
            ("tableau", ["Terme", "Pages"],
             INDEX_LIGNES or [["(généré par 08_livre/make_index.py)", "—"]],
             [0.72, 0.28]),
            ("reteniens", [
                "Un terme, plusieurs pages : commencez par la première, c'est souvent "
                "la fiche ou le chapitre qui explique.",
                "Les noms locaux renvoient au glossaire de la section 06.",
            ]),
            ("demain", "Cherchez dans cet index l'aliment que vous cuisinez le plus : "
                       "ouvrez la première page citée, c'est votre porte d'entrée dans "
                       "le livre."),
        ],
    ),
)

# Figure cotée des capacités ménagères, incorporée aux deux formats.
from visuels import figure_mesures
SECTIONS[1]["blocs"].insert(0, ("image", str(figure_mesures()), 190 / 440))

# Références identifiées ; les limites des sources complémentaires figurent au relevé.
SECTIONS[7]['blocs'][1] = ('ul', [
    'Stadlmayr B. et al. Composition of Selected Foods from West Africa. FAO/INFOODS, Rome, 2010.',
    'FAO. Guide alimentaire du Bénin, page pays des recommandations alimentaires, 2015.',
    'Levesque S., Delisle H., Agueh V. Contribution to the development of a food guide in Benin: linear programming for the optimization of local diets. Public Health Nutrition. 2015;18(4):622-631. Publication en ligne en 2014. doi:10.1017/S1368980014000706.',
    'Organisation mondiale de la Santé. Alimentation saine. Fiche repère, 26 janvier 2026 ; apport en glucides pour les adultes et les enfants, 2023 ; sucres chez l’adulte et l’enfant, 2015. who.int.',
    'Organisation mondiale de la Santé. Cinq clefs pour des aliments plus sûrs. WHO/SDE/PHE/FOS/01.1.',
    'American Diabetes Association Professional Practice Committee. Facilitating Positive Health Behaviors and Well-being to Improve Health Outcomes. Standards of Care in Diabetes, 2025. Diabetes Care. 48(Suppl. 1):S86 et suivantes.',
    'Centers for Disease Control and Prevention. Treatment of Low Blood Sugar (Hypoglycemia). 5 juin 2024. cdc.gov/diabetes/treatment/treatment-low-blood-sugar-hypoglycemia.html.',
    'International Diabetes Federation. IDF Diabetes Atlas, 11e édition, 2025. Région Afrique : estimations de 2024 et projections pour 2050. diabetesatlas.org/data-by-location/region/africa/.',
    'Kérékou-Hodé A., Dedjan H.-A., Lissanon C. Évaluation du coût du diabète à la Clinique universitaire d’endocrinologie, métabolisme, nutrition du CNHU-HKM de Cotonou, Bénin. Médecine des maladies Métaboliques, 2023. Étude conduite en 2021 ; source secondaire pour STEPS Bénin 2008. PII:S1957255723000834.',
    'Prévalence du diabète sucré dans la population adulte à Cotonou, Bénin. Enquête 2007, article de 2012. PII:S1957255712703863.',
    'Prevalence and Risk Factors of Diabetes Mellitus in the Adult Population of Porto-Novo (Benin). Journal of Diabetes Mellitus. 2015;5:135-140. Enquête de 2014. doi:10.4236/jdm.2015.53016.',
    'Traditional green leafy vegetables as underutilised sources of micronutrients in a rural farming community in south-west Nigeria I: estimation of vitamin C, carotenoids and mineral contents. South African Journal of Clinical Nutrition. 2021;34(2):40-45. Publication en ligne en 2019. doi:10.1080/16070658.2019.1652963.',
    'Dossou A. W., Seko Orou B. M. T., Komagbe G. et al. Nutritional Composition and Chemical Safety of Wagashi Gassirè Cheese Sold in the Southern Benin Markets. Dairy. 2024;5(2):271-286. doi:10.3390/dairy5020022. Cette référence ne valide pas les anciennes valeurs de macronutriments attribuées au wagashi.',
    'Dossou-Yovo P., Tossou L. T. C., Sezan A., Yelouassi R. A. C. Évaluation de la qualité nutritionnelle des bouillons « cube » les plus consommés au Sud-Bénin. International Journal of Innovation and Applied Studies. 2016;17(1):94-99. Référence conservée du dossier documentaire ; données à confirmer.',
    'Adjangba K. M. et al. Cooking Salt Content in Food Cubes Commonly used in Northern Togo. Open Journal of Nutrition and Food Sciences. 2020;2(1):1012. Référence conservée du dossier documentaire ; données à confirmer.',
])

SECTIONS[6]['titre'] = 'Comprendre les valeurs des tableaux'
SECTIONS[6]['chapeau'] = 'Une même unité de comparaison, des sources identifiées et des limites à connaître.'
SECTIONS[6]['blocs'] = [
    ('h3', 'Comparer sur la même base'),
    ('p', 'Les tableaux de composition sont exprimés pour 100 g de partie comestible. Vérifier si l’aliment est cru, bouilli ou séché avant de comparer les lignes. La cuisson et l’ajout d’eau changent les valeurs pour 100 g.'),
    ('h3', 'Glucides, fibres et énergie'),
    ('p', 'Les glucides disponibles sont ceux qui peuvent être digérés et absorbés. Les fibres sont présentées séparément. Les valeurs viennent principalement de la table FAO/INFOODS 2010 ; certaines données complémentaires restent à confirmer.'),
    ('p', 'Les facteurs d’Atwater attribuent environ 4 kcal/g aux protéines et aux glucides disponibles, 9 kcal/g aux lipides et 2 kcal/g aux fibres. Ils servent à estimer l’énergie, sans mesurer la réponse glycémique d’un repas.'),
    ('h3', 'Sel et sodium'),
    ('p', 'Le sel et le sodium ne sont pas la même mesure. Pour estimer l’équivalent en sel, multiplier la masse de sodium par environ 2,5, en gardant la même unité. Les besoins individuels et les précautions médicales se discutent avec le soignant.'),
    ('encadre', 'Les limites à garder en tête', 'Les tables donnent des moyennes, non des analyses du plat servi. Une donnée absente ou dont l’attribution n’est pas confirmée est indiquée par un tiret. Aucun chiffre d’index glycémique n’est attribué aux recettes sans mesure vérifiable.', ALERTE),
    ('reteniens', ['Comparer des aliments dans le même état de préparation.', 'Ne pas confondre capacité du récipient et masse de l’aliment.', 'Un chiffre de composition ne remplace pas un conseil médical individuel.']),
]
