"PARTIE I, COMPRENDRE LE DIABÈTE ET SON ALIMENTATION.\n\nContenu éditorial structuré en blocs pour le moteur `layout.flux_apres_chapitre`.\nTon : phrases courtes, voix active, « vous », aucun vocabulaire de la faute\n(ÉTAPE 2 §8). Chaque chapitre se termine par « À retenir » et\n« Ce que je fais dès demain »."

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                                "06_graphisme"))
from charte import ALERTE, INDIGO, ROUGE_BRIQUE, VERT_OLIVE  # noqa: E402

CHAPITRES = [
    # ---------------------------------------------------------------- 1
    dict(
        num=1,
        titre="Comprendre le diabète : la clé et la serrure",
        chapeau="Avant de parler d'assiette, il faut savoir ce qui se joue dans le corps. "
                "Tout tient dans une image : une clé, une serrure, et une porte qui laisse "
                "entrer le sucre dans les cellules.",
        blocs=[
            ("p", "Quand vous mangez, votre corps transforme une partie des aliments en "
                  "glucose, un sucre qui passe dans le sang. Le glucose est le carburant de "
                  "vos muscles, de votre cerveau, de tout votre corps. Mais pour entrer dans "
                  "les cellules, il a besoin d'une clé : l'insuline, une hormone fabriquée par "
                  "le pancréas. L'insuline ouvre la serrure de la cellule, le sucre entre, et "
                  "le sang se retrouve avec juste ce qu'il faut de glucose."),
            ("p", "Le diabète apparaît quand ce mécanisme se grippe. Soit le pancréas ne "
                  "fabrique plus assez de clé. Soit la serrure rouille : la cellule répond mal "
                  "à l'insuline, on parle de résistance à l'insuline. Dans les deux cas, le "
                  "glucose reste dans le sang au lieu de nourrir les cellules. C'est cela, "
                  "l'hyperglycémie : trop de sucre dans le sang, jour après jour."),
            ("h3", "Les trois visages du diabète"),
            ("ul", [
                "Diabète de type 2 : le plus fréquent au Bénin. La serrure rouille d'abord, "
                "puis les clés s'épuisent. Il vient souvent sans bruit, après 40 ans, et se "
                "découvre parfois par une complication.",
                "Diabète de type 1 : le pancréas ne fabrique plus aucune clé. Il commence "
                "surtout chez l'enfant et le jeune adulte. L'insuline est alors indispensable "
                "chaque jour, ce n'est pas un choix.",
                "Diabète gestationnel : un sucre élevé qui apparaît pendant la grossesse et "
                "disparaît généralement après. Il se surveille de près, pour la mère comme "
                "pour l'enfant.",
            ]),
            ("h3", "Le diabète chez nous, en chiffres"),
            ("chiffres", [
                ("24,6 M", "adultes de 20 à 79 ans, région Afrique de la FID, 2024", ROUGE_BRIQUE),
                ("72,6 %", "des adultes diabétiques non diagnostiqués, région Afrique de la FID", ALERTE),
                ("2,6 %", "prévalence mesurée au Bénin (enquête STEPS, 2008)", INDIGO),
                ("95,5 %", "des 157 patients de la série CNHU-HKM, 2021, ont un type 2", VERT_OLIVE),
            ]),
            ("p", "Ces chiffres disent une chose simple : la majorité des personnes diabétiques d'Afrique l'ignorent. Le diabète de type 2 ne fait pas mal au début. Il fatigue, il donne soif, il fait uriner la nuit, ou rien du tout. C'est pour cela que les campagnes de dépistage comptent autant : un diabète découvert tôt se prend en charge beaucoup mieux qu'un diabète découvert par une complication."),
            ("encadre", "Les chiffres de nos villes",
                        ["L'enquête STEPS Bénin 2008 rapporte 2,6 % de diabète dans la population étudiée, selon Kérékou-Hodé et al. (2023). Les enquêtes urbaines citées ont mesuré 4,6 % à Cotonou en 2007 et 6,7 % à Porto-Novo en 2014. Au CNHU-HKM, 150 des 157 patients de la série suivie en 2021 avaient un type 2, soit 95,5 % (Kérékou-Hodé et al., 2023). Ces populations et périodes ne sont pas directement comparables.",
                         ""], INDIGO),
            ("p", "Retenez ceci : le diabète n'est pas une punition, ni une fatalité, ni une "
                  "maladie de riche. C'est un mécanisme que l'on comprend, que l'on mesure, et "
                  "sur lequel l'alimentation agit chaque jour. C'est exactement le sujet de ce "
                  "livre."),
            ("reteniens", [
                "L'insuline est la clé qui fait entrer le sucre dans les cellules ; le "
                "diabète, c'est la clé ou la serrure qui se grippe.",
                "Le type 2 domine dans la série hospitalière de Cotonou citée ; cette observation ne mesure pas sa proportion dans toute la population béninoise.",
                "Un dépistage précoce change tout : le diabète découvert tôt se prend en charge bien mieux.",
            ]),
            ("demain", "Si vous avez plus de 40 ans, ou un parent diabétique, notez sur votre carnet la date de votre prochain contrôle de glycémie à jeun, et prenez rendez-vous."),
        ],
    ),
    # ---------------------------------------------------------------- 2
    dict(
        num=2,
        titre="Ce que l'alimentation peut, et ne peut pas, faire",
        chapeau="Beaucoup de promesses circulent. Voici exactement ce que votre assiette "
                "change, et ce qu'elle ne change pas. Sans exagération, sans fausse pudeur.",
        blocs=[
            ("h3", "Ce que l'alimentation ne fait pas"),
            ("ul", [
                "Elle ne guérit pas le diabète. Aucun aliment, aucune plante, aucune « cure » "
                "ne remet le pancréas à neuf.",
                "Elle ne remplace pas un traitement. Si votre soignant vous prescrit un "
                "comprimé ou de l'insuline, l'assiette vient en plus, jamais à la place.",
                "Elle ne se juge pas sur un seul repas. Une fête, un écart, un plat riche : "
                "ce qui compte, c'est la tendance des semaines, pas l'assiette d'hier soir.",
            ]),
            ("h3", "Ce que l'alimentation fait vraiment"),
            ("ul", [
                "Elle commande la montée du sucre après chaque repas. Même traitement, même "
                "personne : deux assiettes différentes donnent deux courbes de glycémie "
                "différentes.",
                "Elle protège à long terme. Un sucre sanguin trop souvent haut abîme les "
                "petits vaisseaux des yeux, des reins, des nerfs et des pieds. Manger "
                "autrement, c'est ralentir cette usure.",
                "Elle peut alléger le travail du traitement. Chez beaucoup de personnes de type 2, une assiette mieux composée permet, avec le soignant, de stabiliser les doses, jamais de les arrêter seule.",
                "Elle tient toute la famille. Les plats de ce livre sont des plats familiaux : "
                "on ne cuisine pas deux fois. Seule la portion change d'une assiette à "
                "l'autre.",
            ]),
            ("citation", "Vivre avec le diabète ne signifie pas renoncer à sa cuisine. Les aliments disponibles dans nos marchés permettent de composer des repas variés, adaptés aux habitudes familiales et aux ressources du foyer."),
            ("p", "Trois leviers résument tout ce livre. La composition de l'assiette : plus "
                  "de feuilles et de légumes, une portion mesurée de féculent, une protéine à "
                  "chaque repas. La quantité : le même plat, en bol plus petit, ne donne pas "
                  "la même glycémie. La préparation : bouillir plutôt que frire, cuire juste "
                  "ce qu'il faut, saler légèrement, écraser moins finement."),
            ("encadre", "Les repères essentiels",
                        "L’équilibre alimentaire accompagne le traitement, sans le remplacer. "
                        "Mesurer les portions, varier les aliments et adapter les cuissons "
                        "aident à agir au quotidien. Les besoins individuels se précisent "
                        "avec un professionnel de santé.", VERT_OLIVE),
            ("reteniens", [
                "L'assiette ne remplace jamais le traitement ; elle travaille avec lui.",
                "Composition, quantité, préparation : trois leviers, pas un de plus.",
                "On ne cuisine pas deux fois : le plat est familial, la portion est "
                "individuelle.",
            ]),
            ("demain", "Choisissez un plat que vous cuisinez chaque semaine et notez ce que "
                       "vous pouvez y changer cette semaine-ci : une louche de féculent en "
                       "moins, une poignée de feuilles en plus."),
        ],
    ),
    # ---------------------------------------------------------------- 3
    dict(
        num=3,
        titre="Douze idées reçues, démontrées une par une",
        chapeau="« On dit que… » Au marché, au quartier, dans les groupes : les rumeurs sur "
                "le diabète voyagent plus vite que les faits. Voici les douze plus "
                "courantes, et ce que disent les sources.",
        blocs=[
            ("h3", "1. « C'est le sucre qui donne le diabète »"),
            ("p", "Non. Le type 2 s'installe par un ensemble de facteurs : âge, hérédité, "
                  "excès de graisse autour du ventre, manque d'activité. Mais les boissons "
                  "très sucrées ajoutent du sucre vite absorbé et des calories inutiles : "
                  "elles augmentent le risque de prendre du poids, donc le risque de type 2. "
                  "Le sucre n'est pas la cause unique ; il est un accélérateur."),
            ("h3", "2. « Un diabétique ne mange plus de pâte, plus de riz »"),
            ("p", "Faux. Le féculent est le carburant du repas. Ce qui change, c'est la "
                  "quantité et l'accompagnement : une portion mesurée de pâte, entourée de "
                  "sauce aux feuilles et d'une protéine, monte moins vite qu'un bol de pâte "
                  "seul. On retire rarement un aliment ; on rééquilibre l'assiette."),
            ("h3", "3. « L'œuf donne le diabète »"),
            ("p", "On ne peut pas attribuer le diabète à la consommation d'un seul aliment. L'œuf est une protéine complète, disponible et bon marché. Ce qui alourdit un plat, c'est l'huile de friture et le féculent qui l'accompagne, pas l'œuf lui-même."),
            ("h3", "4. « Le citron, l'amertume ou telle plante guérissent le diabète »"),
            ("p", "Aucune plante testée sérieusement ne remplace un traitement. Pire : "
                  "certaines tisanes interagissent avec les comprimés ou fatiguent le foie. "
                  "Le citron dans la sauce, oui, pour le goût et pour ralentir un peu la "
                  "montée du sucre. La « cure » qui fait arrêter l'insuline, non."),
            ("h3", "5. « L'insuline, c'est le dernier recours, on devient dépendant »"),
            ("p", "L'insuline est un traitement, pas une punition. Dans le type 1, elle est "
                  "vitale dès le diagnostic. Dans le type 2 avancé, elle protège quand le "
                  "pancréas s'épuise. La « dépendance » dont on parle est celle du corps qui "
                  "en a besoin pour vivre, comme de l'eau."),
            ("h3", "6. « Le diabète est une maladie de riches »"),
            ("p", "Les chiffres disent l'inverse : l'urbanisation rapide, les aliments "
                  "transformés bon marché et le dépistage tardif touchent tous les milieux. "
                  "Au Bénin, la prévalence mesurée en population ne distingue pas les "
                  "revenus."),
            ("h3", "7. « Si ma glycémie est bonne ce matin, je peux manger n'importe quoi »"),
            ("p", "La glycémie à jeun est une photo. Ce qui protège vos vaisseaux, c'est la "
                  "stabilité sur la journée et sur les mois. Un matin normal n'ouvre pas un "
                  "droit au frit du soir."),
            ("h3", "8. « Un diabétique doit manger à part, un repas spécial »"),
            ("p", "C'est même le contraire de la méthode de ce livre : le plat est familial, "
                  "l'assiette est individuelle. Servir la même marmite à tous évite la "
                  "stigmatisation et apprend aux enfants à composer leur assiette."),
            ("h3", "9. « Jeûner nettoie le sucre »"),
            ("p", "Jeûner sans avis médical expose à deux dangers : l'hypoglycémie si un "
                  "traitement pousse le sucre à baisser, et l'hyperglycémie de rebond sur les "
                  "repas de rupture. Le jeûne se prépare avec le soignant, jamais contre "
                  "lui."),
            ("h3", "10. « Le sucre roux et le miel valent mieux que le sucre blanc »"),
            ("p", "Pour la glycémie, ce sont des sucres libres dans les trois cas : même "
                  "montée rapide, mêmes limites de l'OMS (moins de 50 g par jour, et "
                  "idéalement moins). Le miel parfume ; il ne soigne pas."),
            ("h3", "11. « Le diabète se transmet par le contact »"),
            ("p", "Non. Ce n'est ni contagieux, ni une malédiction. L'hérédité existe : avoir "
                  "un parent diabétique augmente le risque, donc l'intérêt du dépistage et "
                  "d'une assiette préventive pour toute la famille."),
            ("h3", "12. « Quand on est mince, on est à l'abri »"),
            ("p", "La minceur visible ne dit rien de la graisse autour du foie et du "
                  "pancréas, ni de la résistance à l'insuline. Des personnes minces vivent "
                  "avec un type 2, surtout quand le diabète arrive tard ou après un diabète "
                  "gestationnel."),
            ("reteniens", [
                "Aucun aliment unique ne donne ni ne guérit le diabète : c'est l'assiette "
                "globale qui compte.",
                "Le plat est familial, la portion est individuelle : personne ne mange à "
                "part.",
                "Un traitement ne s'arrête jamais pour une rumeur : on en parle à son "
                "soignant.",
            ]),
            ("demain", "Repérez une idée reçue que vous entendez souvent autour de vous et "
                       "préparez la phrase simple qui la corrige : vous deviendrez, vous "
                       "aussi, une source fiable."),
        ],
    ),
    # ---------------------------------------------------------------- 4
    dict(
        num=4,
        titre="Glucides et glycémie : amidon, sucres et fibres",
        chapeau="Le mot « glucide » fait peur à tort. Il recouvre trois familles très "
                "différentes : l'amidon qui tient au corps, les sucres qui filent vite, et "
                "les fibres qui freinent tout. Apprenez à les distinguer.",
        blocs=[
            ("p", "Les glucides sont la première source d'énergie du corps. Dans nos "
                  "cuisines, ils viennent surtout de l'amidon : pâte de maïs, akassa, gari, "
                  "riz, igname, patate douce, plantain, foufou. L'amidon est une longue "
                  "chaîne de sucres que la digestion découpe morceau par morceau : la "
                  "montée de glycémie est progressive, surtout si le plat contient des "
                  "fibres, des protéines et un peu de gras."),
            ("p", "Les sucres simples, eux, arrivent d'un coup : sucre ajouté du koko, "
                  "boissons sucrées, miel, jus industriels. La glycémie grimpe en flèche, "
                  "puis redescend vite, avec la faim qui revient. C'est la famille à "
                  "surveiller en priorité, car elle s'ajoute à tout le reste sans rassasier."),
            ("p", "Les fibres sont des glucides que votre intestin ne digère pas : elles "
                  "tiennent dans les feuilles, les légumes, les graines entières, les fruits "
                  "avec leur chair. Elles forment une sorte de filet qui ralentit le passage "
                  "du sucre dans le sang. Elles nourrissent aussi le bon fonctionnement de "
                  "l'intestin. Un repas riche en fibres est un repas qui monte moins vite."),
            ("h3", "Glucides totaux, glucides disponibles : pourquoi deux chiffres"),
            ("p", "Dans les tableaux de ce livre, vous lirez « glucides » et « dont "
                  "disponibles ». Les glucides totaux comptent tout, fibres comprises. Les "
                  "glucides disponibles retirent les fibres : ce sont eux qui font monter la "
                  "glycémie. Un plat de feuilles peut afficher des glucides totaux corrects "
                  "et très peu de disponibles : c'est normal, et c'est une bonne nouvelle."),
            ("tableau",
             ["Famille", "Où la trouver chez nous", "Effet sur la glycémie"],
             [["Amidon", "Pâte, akassa, gari, riz, igname, plantain, foufou",
               "Montée progressive, freinée par fibres et protéines"],
              ["Sucres libres", "Sucre du koko, boissons sucrées, miel, jus",
               "Pic rapide, faim qui revient"],
              ["Fibres", "Feuilles, gombo, crincrin, légumes, fruits entiers",
               "Ralentissent l'absorption, ne montent pas"]],
             [0.18, 0.40, 0.42]),
            ("encadre", "Le repère officiel des sucres libres",
                        "Moins de 50 g de sucres libres par jour, et idéalement moins (OMS). Un seul verre de soda sucré du commerce approche 35 g. Un bol de koko sucré à quatre cuillères à café en apporte déjà 15 à 20 g.", ROUGE_BRIQUE),
            ("p", "En pratique, vous n'avez pas besoin de compter les grammes à chaque "
                  "repas. Regardez plutôt la forme du repas : un féculent en portion mesurée, "
                  "entouré de sauce aux feuilles et d'une protéine, donne une courbe douce. "
                  "Le même féculent seul, ou noyé de sucre, donne une montagne. Le chapitre "
                  "suivant explique pourquoi le plat composé compte plus que l'aliment "
                  "isolé."),
            ("reteniens", [
                "Amidon, sucres libres, fibres : trois familles, trois effets différents.",
                "Les fibres sont vos alliées gratuites : feuilles, légumes, fruits entiers.",
                "Les tableaux du livre distinguent glucides totaux et disponibles : ce sont "
                "les disponibles qui montent.",
            ]),
            ("demain", "Remplacez une boisson sucrée de votre journée par de l'eau ou un "
                       "bissap sans sucre ajouté : c'est le geste le plus rapide de tout le "
                       "livre."),
        ],
    ),
    # ---------------------------------------------------------------- 5
    dict(
        num=5,
        titre="Index glycémique : pourquoi le plat compte plus que l'aliment",
        chapeau="On entend partout « index glycémique ». Voici ce que ce mot mesure vraiment, "
                "ce qu'il ne mesure pas, et pourquoi ce livre raisonne en assiette plutôt "
                "qu'en index.",
        blocs=[
            ("p", "L'index glycémique, ou IG, classe un aliment selon la montée de sucre "
                  "qu'il provoque chez une personne à jeun, par rapport à un repère (le "
                  "glucose ou le pain blanc). Un IG haut monte vite, un IG bas monte "
                  "lentement. La charge glycémique, elle, multiplie cet index par la "
                  "quantité de glucides réellement mangée : elle dit ce qui se passe dans "
                  "votre assiette, pas dans un laboratoire."),
            ("h3", "Ce que l'IG ne dit pas"),
            ("ul", [
                "Il mesure un aliment isolé, à jeun. Or personne ne mange de la pâte nue à "
                "jeun : on la mange avec une sauce, des feuilles, du poisson, un peu "
                "d'huile.",
                "Il varie avec la cuisson, la maturité, la variété, le refroidissement. Une "
                "igname trop cuite monte plus qu'une igname juste cuite ; un riz réchauffé "
                "ne se comporte pas comme un riz sortant de la marmite.",
                "Il ne dit rien des autres nutriments : un aliment d'IG modéré peut être "
                "très salé ou très gras.",
            ]),
            ("encadre", "Notre choix d'honnêteté : aucun chiffre d'IG béninois",
                        ["À notre connaissance, aucune étude publiée n'a mesuré l'index "
                         "glycémique d'un plat béninois complet. Les rares données "
                         "ouest-africaines portent sur des aliments isolés d'autres pays "
                         "(attiéké autour de 63, placali autour de 106, tô de maïs élevé).",
                         "Ce livre ne publie donc aucun chiffre d'IG de plat local. Il raisonne en profil glycémique attendu : structure du repas, fibres, lipides, protéines."],
                        ALERTE),
            ("h3", "Ce qui ralentit vraiment la montée, dans votre cuisine"),
            ("ul", [
                "Les fibres : feuilles et légumes dans la sauce, légumes crus à côté.",
                "Les protéines : poisson, niébé, afitin, wagashi, œuf à chaque repas.",
                "Un peu de matière grasse : elle retarde la vidange de l'estomac.",
                "L'acidité : citron, tomate, fermentation (akassa, gari) abaissent "
                "légèrement la réponse.",
                "La cuisson juste : trop cuire éclate l'amidon et accélère la montée ; "
                "écraser trop fin fait pareil.",
            ]),
            ("p", "Retenez l'idée forte : mélanger change tout. Un féculent moyen, bien entouré, vaut mieux qu'un féculent « bas » mangé seul. C'est précisément la méthode de l'assiette du chapitre 7, et c'est pour cela que chaque fiche de recette de ce livre montre une assiette composée, pas un aliment."),
            ("reteniens", [
                "L'IG mesure un aliment isolé ; votre repas, lui, est un mélange.",
                "Fibres, protéines, un peu de gras, acidité, cuisson juste : cinq freins "
                "concrets.",
                "Aucun IG de plat béninois n'est publié ici, faute de mesure : c'est un "
                "choix d'honnêteté.",
            ]),
            ("demain", "À votre prochain repas de pâte, ajoutez une poignée de feuilles ou "
                       "de crudités avant la première bouchée de féculent."),
        ],
    ),
    # ---------------------------------------------------------------- 6
    dict(
        num=6,
        titre="Fibres, protéines, matières grasses : les trois alliés",
        chapeau="Trois familles d'aliments ralentissent la montée du sucre, rassasient et "
                "protègent. Elles sont toutes disponibles au marché, toute l'année.",
        blocs=[
            ("h3", "Les fibres, le filet de sécurité"),
            ("p", "Les fibres retiennent l'eau, gonflent, et forment un gel dans l'intestin : "
                  "le sucre passe plus lentement dans le sang. Elles calent aussi l'estomac, "
                  "ce qui évite de se resservir. Les repères officiels : au moins 25 g par "
                  "jour (OMS), et au moins 14 g pour 1 000 kcal (Association américaine du "
                  "diabète, 2025)."),
            ("p", "Où les trouver chez nous ? Les feuilles d'abord : gboma, crincrin, "
                  "feuilles de manioc, vernonia, moringa. Les légumes ensuite : gombo, "
                  "aubergine, tomate, carotte, chou. Puis les graines entières : niébé avec "
                  "sa peau, maïs non raffiné. Un repas de sauce aux feuilles bien garnie "
                  "approche les repères ; un repas de pâte seule en est très loin."),
            ("h3", "Les protéines, la charpente"),
            ("p", "Les protéines ne font quasiment pas monter la glycémie. Elles "
                  "rassasient, entretiennent le muscle, et ralentissent la digestion du "
                  "féculent voisin. Le repère pratique : environ 15 g de protéines par "
                  "repas, soit une paume de poisson, deux œufs, un bol de niébé cuit. Nos "
                  "sources locales : poisson frais ou fumé, niébé, soja, afitin, wagashi, "
                  "œuf, poulet."),
            ("h3", "Les matières grasses, le frein à double tranchant"),
            ("p", "Un peu de gras retarde la vidange de l'estomac et adoucit la courbe. Trop de gras alourdit le repas en calories sans rassasier autant. L'huile de palme rouge, elle, apporte de la provitamine A : on la garde, en quantité mesurée, une à deux cuillères à soupe par personne et par jour suffisent dans la plupart des sauces."),
            ("tableau",
             ["Allié", "Repère par repas", "Sources du marché"],
             [["Fibres", "1 bonne portion de feuilles ou légumes",
               "Gboma, crincrin, feuilles de manioc, gombo, aubergine"],
              ["Protéines", "≈ 15 g (une paume)",
               "Poisson, niébé, soja, afitin, wagashi, œuf, poulet"],
              ["Matière grasse", "1 à 2 c. à s. d'huile",
               "Huile de palme rouge, arachide, coco (occasionnelle)"]],
             [0.20, 0.32, 0.48]),
            ("reteniens", [
                "Fibres : feuilles et légumes à chaque repas, c'est le geste n° 1.",
                "Protéines : une paume par repas, animale ou végétale.",
                "Matière grasse : on la mesure, on ne la supprime pas.",
            ]),
            ("demain", "Comptez vos sources de fibres d'aujourd'hui : s'il n'y a aucune "
                       "feuille ni légume dans vos deux repas principaux, ajoutez-en un "
                       "demain."),
        ],
    ),
    # ---------------------------------------------------------------- 7
    dict(
        num=7,
        titre="Composer un repas équilibré : la méthode de l'assiette",
        chapeau="Une assiette ronde, trois zones, et une règle simple à voir : la moitié en "
                "légumes, un quart en féculent, un quart en protéine. Voici comment "
                "l'appliquer à nos plats, sans balance.",
        blocs=[
            ("p", "La méthode de l'assiette vient d'un constat : compter les grammes à "
                  "chaque repas est impossible au quotidien. Regarder son assiette, si. On "
                  "imagine l'assiette divisée en trois : la moitié pour les légumes et "
                  "feuilles, un quart pour le féculent, un quart pour la protéine. La "
                  "matière grasse vient de la cuisson, mesurée à la cuillère."),
            ("h3", "Traduire la méthode dans nos plats"),
            ("p", "Nos repas ne ressemblent pas à une assiette européenne : le féculent est "
                  "souvent une pâte ou une boule, et les légumes sont dans la sauce. La "
                  "traduction est directe. La pâte, le riz ou l'igname = le quart féculent. "
                  "La sauce aux feuilles, aux légumes = la moitié légumes. Le poisson, le "
                  "niébé, l'œuf, le wagashi dans ou à côté de la sauce = le quart "
                  "protéine. Une sauce sans morceaux protéinés n'est pas une assiette "
                  "complète : on y ajoute une protéine, même modeste."),
            ("assiette", {"feculent": 185, "legume": 220, "proteine": 90,
                          "matiere_grasse": 10},
             "Exemple : akassa 185 g + sauce feuilles 220 g + poisson 90 g", False),
            ("p", "Dans chaque fiche de recette de la Partie III, un dessin d'assiette "
                  "vectoriel montre les proportions réelles calculées à partir des grammes "
                  "de la recette : c'est la même règle, appliquée plat par plat, avec les "
                  "quantités en grammes et en mesures ménagères."),
            ("h3", "Trois assiettes types de chez nous"),
            ("ul", [
                "Matin : koko peu sucré (féculent) + un œuf bouilli ou du niébé (protéine) + "
                "un fruit (fibres). Le bol de bouillie seul est un repas incomplet.",
                "Midi : pâte ou riz en portion mesurée (féculent) + sauce feuilles ou "
                "gombo (légumes) + poisson ou niébé (protéine).",
                "Soir : plat léger, légumes vapeur ou soupe + petite portion de féculent + protéine maigre. Le soir, la portion de féculent peut descendre d'un cran.",
            ]),
            ("encadre", "L'ordre des bouchées, un geste simple",
                        "Commencer par les feuilles ou les crudités, puis la protéine, puis le féculent, adoucit légèrement la montée du sucre chez certaines personnes. L'effet est modeste et variable, mais le geste est gratuit et sans risque.",
                        INDIGO),
            ("reteniens", [
                "Moitié légumes, quart féculent, quart protéine : la règle tient dans "
                "l'œil.",
                "Une sauce sans protéine n'est pas une assiette complète.",
                "Chaque fiche recette montre son assiette réelle, calculée en grammes.",
            ]),
            ("demain", "Au prochain repas, servez d'abord la sauce aux feuilles dans "
                       "l'assiette, puis le féculent par-dessus en portion mesurée : "
                       "regardez la proportion avant de manger."),
        ],
    ),
    # ---------------------------------------------------------------- 8
    dict(
        num=8,
        titre="Gérer les portions : le bol, la main, la louche",
        chapeau="La même recette peut être un médicament ou un excès selon le bol. Voici les "
                "repères béninois qui remplacent la balance : bol de 250 ml, verre bamboo, "
                "paume, poignée.",
        blocs=[
            ("p", "Au Bénin, l'unité de repas est le bol : environ 250 ml, soit le bol émaillé courant. Le verre « bamboo » tient environ 215 ml. La capacité de la louche varie : la mesurer avec le bol repère avant de l'utiliser pour servir. Ces objets sont vos instruments de mesure : ce livre exprime toutes ses portions avec eux."),
            ("h3", "Les repères officiels, et ce que les gens mangent vraiment"),
            ("p", "L'étude du Guide alimentaire du Bénin (Levesque, Delisle et Agueh, 2014, "
                  "541 adultes du sud-Bénin) donne des portions repères : une portion de "
                  "céréales apporte 50 à 60 g de glucides, une portion de protéines 15 g, "
                  "une portion de fruit 15 g de glucides. Mais la même étude observe ce que "
                  "les gens servent réellement : jusqu'à 587 g de pâte par repas, contre "
                  "185 g pour le repère de ce livre. Cet écart n'est pas une faute : c'est "
                  "le point de départ du travail sur les portions."),
            ("tableau",
             ["Aliment", "Portion repère du livre", "En mesure ménagère"],
             [["Pâte / akassa", "185 g", "1 bol moyen (250 ml)"],
              ["Riz cuit", "220 g", "1 bol moyen"],
              ["Gari sec", "60 g", "4 c. à s. bombées"],
              ["Feuilles cuites", "60 g", "1 bonne poignée"],
              ["Niébé cuit", "140 g", "1 bol moyen"],
              ["Papaye", "150 g", "1 part moyenne"],
              ["Wagashi", "50 g", "1 tranche épaisse"]],
             [0.30, 0.32, 0.38]),
            ("h3", "La main comme balance"),
            ("ul", [
                "Une paume (sans les doigts) ≈ une portion de protéine : poisson, poulet, "
                "wagashi.",
                "Un poing fermé ≈ une portion de féculent cuit pour un repas léger ; deux "
                "poings pour un repas de travail physique.",
                "Une poignée creuse ≈ une portion de feuilles crues avant cuisson, ou de "
                "légumes crus.",
                "Un pouce entier ≈ la matière grasse ajoutée du repas (huile, pâte "
                "d'arachide).",
            ]),
            ("p", "Le principe d'individualisation : la portion repère du livre est un point "
                  "de départ, pas une ordonnance. Un travailleur de chantier, une femme "
                  "enceinte, un enfant et une personne sédentaire ne mangent pas le même "
                  "bol. Votre soignant et votre faim réelle ajustent ; le repère donne "
                  "l'échelle."),
            ("encadre", "On ne cuisine pas deux fois",
                        "La marmite est familiale. Ce qui change d'une assiette à l'autre, c'est le bol de service : bol plein pour qui travaille, bol moyen pour qui est sédentaire, plus de sauce aux feuilles pour la personne diabétique, plus de pâte pour les enfants qui grandissent.", VERT_OLIVE),
            ("reteniens", [
                "Bol 250 ml, verre 215 ml, paume, poignée, pouce : votre balance.",
                "Le repère n'est pas une ordonnance : il donne l'échelle, vous ajustez.",
                "Même marmite pour tous, bols différents : personne n'est mis à part.",
            ]),
            ("demain", "Mesurez une fois votre bol habituel avec un verre : combien de "
                       "verres bamboo tient-il ? Notez le chiffre, c'est votre point de "
                       "départ."),
        ],
    ),
    # ---------------------------------------------------------------- 9
    dict(
        num=9,
        titre="Hypoglycémie : reconnaître, traiter, prévenir",
        chapeau="Le sucre peut aussi descendre trop bas, surtout sous insuline ou "
                "sulfamides. Trois signes, un geste, une règle : le 15-15. Ce chapitre peut "
                "sauver une journée, voire une vie.",
        blocs=[
            ("p", "L'hypoglycémie, c'est une glycémie trop basse : en dessous d'environ "
                  "0,70 g de glucose par litre de sang. Elle survient surtout quand un "
                  "traitement pousse le sucre à baisser (insuline, sulfamides) et que le "
                  "repas ou le grignotage ne suit pas : repas sauté, marche longue, travail "
                  "physique, alcool à jeun."),
            ("h3", "Les signes qui doivent alerter"),
            ("ul", [
                "Tremblements, sueurs froides, cœur qui bat vite.",
                "Faim intense, faiblesse soudaine, vertige.",
                "Confusion, parole difficile, comportement étrange : la personne ne sait "
                "pas toujours qu'elle est en hypoglycémie.",
            ]),
            ("encadre", "La règle du 15-15",
                        ["1. Si la personne est consciente et peut avaler sans risque, donner 15 g de glucides rapidement absorbés. Vérifier la quantité sur l'étiquette du jus ou des comprimés de glucose ; le poids des morceaux de sucre varie (CDC, 2024).",
                         "2. Attendre 15 minutes, assis, sans reprendre de sucre entre-temps.",
                         "3. Contrôler si possible ; sinon, resservir 15 g si les signes "
                         "persistent.",
                         "4. Puis faire manger un repas ou une collation lente (féculent + "
                         "protéine) pour tenir.",
                         "Ne rien donner par la bouche à une personne inconsciente, convulsant ou incapable d'avaler. Alerter les secours ; si elle respire normalement, la placer sur le côté. Administrer le glucagon prescrit si disponible et si une personne sait l'utiliser (CDC, 2024)."], ALERTE),
            ("h3", "Prévenir à table"),
            ("ul", [
                "Ne pas sauter de repas quand on prend insuline ou sulfamides ; décaler le "
                "traitement se fait avec le soignant, pas seul.",
                "Avant un effort long (champ, marché, marche), prendre une collation : "
                "fruit + arachides.",
                "Garder toujours sur soi quelque chose de sucré : morceaux de sucre, jus en "
                "brique.",
                "Attention à l'alcool à jeun : il bloque la remontée du sucre plusieurs "
                "heures.",
            ]),
            ("reteniens", [
                "Tremblements, sueurs, confusion : penser hypoglycémie avant tout.",
                "Règle du 15-15 : 15 g de sucre rapide, 15 minutes d'attente, contrôle.",
                "Sous insuline ou sulfamides : aucun repas sauté, un sucre toujours sur "
                "soi.",
            ]),
            ("demain", "Préparez un petit sachet de 3 morceaux de sucre ou une brique de "
                       "jus et placez-le dans le sac ou la poche que vous prenez chaque "
                       "jour."),
        ],
    ),
    # ---------------------------------------------------------------- 10
    dict(
        num=10,
        titre="Situations particulières : grossesse, reins, jeûne, maladie",
        chapeau="Certains moments de la vie demandent des précautions supplémentaires. Ce "
                "chapitre dit quoi surveiller et, surtout, quand parler à son soignant "
                "avant d'agir.",
        blocs=[
            ("h3", "Grossesse et diabète gestationnel"),
            ("p", "Pendant la grossesse, le sucre se répartit autrement : trois repas et "
                  "deux à trois collations évitent les grands creux et les grands pics. Le "
                  "dépistage du diabète gestationnel se fait en consultation ; s'il est "
                  "présent, l'assiette devient un outil central, avec un suivi rapproché. "
                  "Les fiches de ce livre signalent les précautions de grossesse quand un "
                  "aliment le justifie (lait cru, feuilles très riches en potassium, "
                  "caféine)."),
            ("h3", "Reins fragiles"),
            ("p", "Quand le diabète touche les reins, trois choses se discutent avec "
                  "l'équipe soignante : la quantité de protéines par jour, le sel, et le "
                  "potassium (les feuilles vertes, la patate douce, la banane en "
                  "contiennent beaucoup). Ce livre ne donne pas de régime rénal : il "
                  "signale, fiche par fiche, les plats riches en potassium ou en sel pour "
                  "que la discussion soit informée."),
            ("h3", "Jeûne et fêtes religieuses"),
            ("p", "Jeûner avec un diabète est possible pour beaucoup de personnes, mais se "
                  "prépare avant : ajustement des horaires de traitement, choix des "
                  "aliments du repas de rupture (féculent complet, protéine, eau), "
                  "surveillance des signes d'hypoglycémie en journée. La décision se prend "
                  "avec le soignant, plusieurs semaines avant. Pendant le jeûne, tout "
                  "signe d'hypoglycémie impose de rompre le jeûne : la santé passe "
                  "d'abord."),
            ("h3", "Maladie, fièvre, vomissements"),
            ("p", "Un jour de maladie, la glycémie peut monter même sans manger, et la "
                  "déshydratation guette. On ne coupe jamais l'insuline de soi-même ; on "
                  "boit par petites gorgées régulières ; on contrôle plus souvent ; on "
                  "consulte vite si les vomissements empêchent de boire ou si la "
                  "respiration devient rapide."),
            ("h3", "Activité physique"),
            ("p", "Marcher, cultiver, porter : l'activité fait baisser la glycémie, "
                  "pendant et plusieurs heures après. C'est une excellente nouvelle, à "
                  "condition d'anticiper : collation avant l'effort long, sucre sur soi, et "
                  "attention aux séances inhabituelles chez les personnes sous insuline."),
            ("encadre", "Le réflexe unique de ce chapitre",
                        "Dans chacune de ces situations, le premier geste n'est pas alimentaire : c'est un rendez-vous. Grossesse, reins, jeûne, maladie, sport intense, on ajuste l'assiette ET le traitement avec le soignant, jamais l'un sans l'autre.", ALERTE),
            ("reteniens", [
                "Grossesse : repas fractionnés et dépistage ; reins : protéines, sel et "
                "potassium se discutent avec l'équipe.",
                "Jeûne : se prépare avant, se rompt au premier signe d'hypoglycémie.",
                "Maladie ou effort : on surveille plus souvent, on ne coupe jamais un "
                "traitement seul.",
            ]),
            ("demain", "Si vous vivez une de ces situations (ou accompagnez quelqu'un qui "
                       "la vit), notez la question précise à poser au prochain "
                       "rendez-vous : « comment adapter mon assiette et mes horaires de "
                       "traitement ? »"),
        ],
    ),
]

from pedagogie import bloc as _schema
CHAPITRES[8]["blocs"].insert(0, _schema("hypoglycemie"))
CHAPITRES[7]["blocs"].insert(0, _schema("portions_main"))
CHAPITRES[6]["blocs"].insert(0, _schema("assiette_equilibree"))
CHAPITRES[0]["blocs"].insert(0, _schema("types_diabete"))
CHAPITRES[0]["blocs"].insert(0, _schema("insuline"))

# Présentation des trois leviers conforme à l'extrait de référence.
for _i, _b in enumerate(CHAPITRES[1]['blocs']):
    if _b[0] == 'p' and _b[1].startswith('Trois leviers résument'):
        CHAPITRES[1]['blocs'][_i:_i+1] = [
            ('citation', 'Vivre avec le diabète ne signifie pas renoncer à sa culture alimentaire. Il faut apprendre à mieux manger avec les aliments de son environnement.'),
            ('p', 'Trois leviers aident à composer les repas.'),
            ('h3', 'La composition de l’assiette'),
            ('ul', ['Plus de feuilles et de légumes.', 'Une portion mesurée de féculent et un aliment riche en protéines à chaque repas.']),
            ('h3', 'La quantité'),
            ('p', 'Le même plat, servi en quantité différente, ne donne pas la même réponse glycémique.'),
            ('h3', 'La préparation'),
            ('ul', ['Bouillir plutôt que frire.', 'Cuire juste ce qu’il faut.', 'Saler légèrement.', 'Éviter de réduire systématiquement les aliments en purée très fine.']),
        ]
        break
for _i, _b in enumerate(CHAPITRES[6]['blocs']):
    if _b[0] == 'p' and _b[1].startswith('Dans chaque fiche de recette'):
        CHAPITRES[6]['blocs'][_i] = ('p', 'Les proportions de l’assiette sont un repère visuel. Elles s’adaptent aux plats composés, à la faim et aux besoins définis avec le soignant.')
    elif _b[0] == 'reteniens':
        CHAPITRES[6]['blocs'][_i] = ('reteniens', [t for t in _b[1] if 'Chaque fiche recette montre' not in t])
