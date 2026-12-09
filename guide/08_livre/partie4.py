"PARTIE IV, BIEN MANGER AU QUOTIDIEN.\n\nSix chapitres pratiques : menus de la semaine, marché, petit budget, rue et\ngargotes, repas familial unique, fêtes et cérémonies. Même ton et mêmes blocs\nque les parties précédentes (ÉTAPE 2 §8)."

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                                "06_graphisme"))
from charte import ALERTE, INDIGO, ROUGE_BRIQUE, VERT_OLIVE  # noqa: E402

CHAPITRES = [
    # ---------------------------------------------------------------- 1
    dict(
        num=1,
        titre="Composer ses menus de la semaine",
        chapeau="Trois modèles prêts à l'emploi, 1 800, 2 000 et 2 200 kcal, bâtis avec les recettes de ce livre. Choisissez celui qui ressemble à votre journée, puis ajustez avec votre soignant.",
        blocs=[
            ("p", "Un menu de semaine réussi n'est pas un régime : c'est une trame. Chaque "
                  "jour apporte un féculent mesuré, une portion de protéine, deux à trois "
                  "portions de légumes ou feuilles, une à deux portions de fruit, et de "
                  "l'eau. Les modèles ci-dessous respectent cette trame avec les aliments du "
                  "marché."),
            ("h3", "Modèle 1 800 kcal: journée sédentaire"),
            ("tableau", ["Repas", "Composition"],
             [["Matin", "Koko non sucré (1 bol) + beignet niébé (1) + papaye (1 part)"],
              ["Midi", "Pâte rouge (1 bol) + sauce gboma au poisson fumé + crudités"],
              ["Collation", "Orange (1) + arachides grillées (1 poignée)"],
              ["Soir", "Riz complet (½ bol) + niébé sauce tomate + feuilles sautées"]],
             [0.22, 0.78]),
            ("h3", "Modèle 2 000 kcal: journée active"),
            ("tableau", ["Repas", "Composition"],
             [["Matin", "Bouillie koko (1 bol) + œuf mollet (1) + mangue (½)"],
              ["Midi", "Akassa (1 part) + sauce crincrin au maquereau + salade"],
              ["Collation", "Yaourt nature (1 pot) + pomme de cajou (3)"],
              ["Soir", "Igname bouillie (1 bol) + poulet sauce légère + gombo"]],
             [0.22, 0.78]),
            ("h3", "Modèle 2 200 kcal: travail physique"),
            ("tableau", ["Repas", "Composition"],
             [["Matin", "Pâte rouge légère (1 bol) + sauce tomate-œuf + ananas (1 part)"],
              ["Midi", "Riz blanc (1 bol) + sauce arachide poulet + feuilles"],
              ["Collation", "Bissap sans sucre + beignet niébé (1) + banane (½)"],
              ["Soir", "Foufou igname (1 bol) + sauce feuilles de manioc poisson + crudités"]],
             [0.22, 0.78]),
            ("p", "Ces modèles sont des points de départ chiffrés avec les fiches de la "
                  "Partie III : l'énergie annoncée vient des calculs du livre, pas d'une "
                  "estimation. Votre soignant reste seul juge des quantités finales : "
                  "grossesse, insuffisance rénale, traitement insulinique changent la donne."),
            ("encadre", "Comment adapter un modèle à votre journée",
                        ["Travail de force : ajoutez un demi-bol de féculent au repas qui "
                         "précède l'effort.",
                         "Journée assise : retirez le féculent du soir, gardez légumes et "
                         "protéine.",
                         "Faim entre les repas : complétez la collation (fruit + oléagineux) "
                         "plutôt que d'agrandir les repas.",
                         ""], VERT_OLIVE),
            ("reteniens", [
                "Une trame quotidienne : féculent mesuré, protéine, légumes, fruit, eau.",
                "Trois modèles chiffrés : 1 800, 2 000, 2 200 kcal.",
                "On ajuste le féculent à l'activité, jamais les légumes.",
            ]),
            ("demain", "Recopiez le modèle le plus proche de votre vie sur une feuille, et "
                       "notez en face ce que vous mangez vraiment aujourd'hui : l'écart est "
                       "votre point de départ."),
        ],
    ),
    # ---------------------------------------------------------------- 2
    dict(
        num=2,
        titre="Organiser ses courses au marché",
        chapeau="Une liste, une saison, une méthode de conservation sans frigo : trois outils "
                "pour que le marché nourrisse la semaine sans rien perdre.",
        blocs=[
            ("h3", "La liste type d'une semaine pour quatre personnes"),
            ("ul", [
                "Féculents : maïs grain ou farine (2 kg), riz (2 kg), igname ou manioc "
                "(3 kg), gari (1 kg).",
                "Légumineuses : niébé sec (1 kg), arachide décortiquée (500 g), afitin "
                "(100 g).",
                "Feuilles et légumes : gboma ou crincrin (2 bottes), gombo (500 g), tomate "
                "(1 kg), oignon (500 g), piment, ail, gingembre.",
                "Protéines : poisson frais (1,5 kg), poisson fumé (200 g), œufs (10), "
                "wagashi (400 g) selon marché.",
                "Fruits de saison : papaye, orange, mangue (4 à 6 pièces).",
                "Huile de palme rouge (1 l), citron, sel (petit paquet).",
            ]),
            ("p", "Cette liste couvre environ 28 repas complets pour quatre personnes. Elle "
                  "se remplit en une seule fois au grand marché, ou en deux passages : "
                  "sec et tubercules le premier jour, feuilles et poisson frais le jour de "
                  "cuisson."),
            ("h3", "Conserver sans réfrigérateur"),
            ("tableau", ["Aliment", "Geste de conservation"],
             [["Feuilles vertes", "Laver, essorer, envelopper dans un linge humide, "
                                  "consommer sous 48 h"],
              ["Tomate, oignon, piment", "À l'air, à l'ombre, jamais en sac fermé"],
              ["Poisson frais", "Cuisson ou fumage le jour même ; sinon salage léger "
                                 "24 h"],
              ["Niébé, maïs grain", "Sec, en boîte fermée avec une feuille de neem "
                                    "contre les charançons"],
              ["Gari, farine", "Sac tissé surélevé, loin du mur humide"],
              ["Papaye, mangue", "Mûrir à l'ombre ; une fois mûres, 2 à 3 jours"]],
             [0.32, 0.68]),
            ("encadre", "Le marché a son calendrier",
                        "Acheter un fruit hors saison, c'est payer trois fois son prix pour moitié moins de goût. Le calendrier de la Partie V liste mois par mois ce que le marché donne en abondance : c'est là que se construisent les menus économiques.",
                        VERT_OLIVE),
            ("reteniens", [
                "Une liste écrite évite l'achat impulsif sucré du bord d'étal.",
                "Feuilles : linge humide, 48 h maximum.",
                "Sec et tubercules d'abord, frais le jour de cuisson.",
            ]),
            ("demain", "Écrivez votre liste de la semaine avant d'aller au marché, en "
                       "cochant les quatre familles : féculent, légumineuse, feuilles, "
                       "protéine."),
        ],
    ),
    # ---------------------------------------------------------------- 3
    dict(
        num=3,
        titre="Manger avec un petit budget",
        chapeau="Le repas complet le moins cher du marché existe : niébé, feuilles, pâte de "
                "maïs, huile mesurée. Démonstration chiffrée, sans misérabilisme.",
        blocs=[
            ("p", "Un diabète bien nourri n'exige ni viande quotidienne ni produit importé. "
                  "Le trio légumineuse-feuille-féculent local couvre protéines, fibres et "
                  "énergie pour une fraction du prix d'un plat de viande : le niébé sec "
                  "reste, au gramme de protéine, l'un des aliments les moins chers du "
                  "marché."),
            ("tableau", ["Repas complet économique (1 personne)", "Apport"],
             [["Pâte de maïs fermentée (1 bol moyen, 185 g)", "≈ 210 kcal"],
              ["Sauce feuilles (gboma/crincrin, 150 g) à l'huile mesurée", "≈ 120 kcal"],
              ["Niébé bouilli assaisonné (80 g)", "≈ 90 kcal, 7 g protéines"],
              ["Tomate-oignon-piment crus en accompagnement", "≈ 25 kcal"],
              ["Total du repas", "≈ 445 kcal"]],
             [0.68, 0.32]),
            ("p", "Ce repas apporte des protéines végétales complémentaires (céréale + "
                  "légumineuse), des fibres, du calcium et du fer des feuilles, et très peu "
                  "de sodium si le cube reste au placard. Il coûte, selon les prix de marché "
                  "courants, moins cher qu'un seul beignet frit du coin de rue."),
            ("h3", "Cinq gestes qui baissent la note sans baisser la qualité"),
            ("ol", [
                "Acheter sec en gros (niébé, maïs) plutôt qu'en petits sachets : le sachet "
                "coûte 20 à 30 % plus cher au kilo.",
                "Choisir les feuilles de saison : la botte hors saison vaut trois bottes "
                "en saison.",
                "Remplacer une partie de la viande par légumineuse ou wagashi.",
                "Mesurer l'huile à la cuillère : une louche d'huile = le prix du repas.",
                "Cuisiner en marmite unique pour deux repas : le feu aussi se compte.",
            ]),
            ("encadre", "Pas cher ne veut pas dire pauvre",
                        "Le repas économique ci-dessus est plus riche en fibres, folates et fer que bien des plats uniques de rue. La contrainte budgétaire n'oblige à aucun compromis sanitaire : elle oblige seulement à revenir aux aliments de base, exactement ceux que ce livre recommande.", INDIGO),
            ("reteniens", [
                "Céréale + légumineuse + feuilles = protéines complètes à petit prix.",
                "Le sec acheté en gros baisse la note de 20 à 30 %.",
                "L'huile mesurée est la première économie du repas.",
            ]),
            ("demain", "Calculez le prix de votre dernier repas de rue et comparez-le au "
                       "repas économique ci-dessus : gardez le chiffre en tête au marché."),
        ],
    ),
    # ---------------------------------------------------------------- 4
    dict(
        num=4,
        titre="Manger dans les gargotes et dans la rue",
        chapeau="Le midi se mange souvent dehors. La méthode des cinq questions permet de "
                "choisir un plat de rue sans quitter sa culture ni sa glycémie.",
        blocs=[
            ("h3", "La méthode des cinq questions"),
            ("ol", [
                "Où est le féculent, et quelle taille fait-il dans le plat ? (bol, monticule, "
                "assiette pleine)",
                "Y a-t-il des feuilles ou des légumes visibles, ou seulement une sauce "
                "colorée ?",
                "Quelle protéine accompagne : poisson frais, fumé, œuf, viande frite ?",
                "Comment cuit : bouilli, vapeur, braisé: ou frit dans un bain d'huile noircie ?",
                "Qu'est-ce que je bois avec : eau, bissap sans sucre: ou soda ?",
            ]),
            ("p", "Cinq questions, dix secondes, et le choix devient clair. Un plat de riz "
                  "au poisson braisé avec un peu de salade passe ; un monticule de riz frit "
                  "accompagné d'un soda dépasse le repas entier prévu."),
            ("tableau", ["Plat de rue", "Choix conseillé"],
             [["Riz + poisson braisé + salade", "Oui, portion de riz mesurée à l'œil (1 bol)"],
              ["Pâte + sauce feuilles + poisson", "Oui, le meilleur choix de gargote"],
              ["Ablo / akassa + sauce claire", "Oui, accompagné d'une protéine"],
              ["Riz frit, alloco frit, poulet frit", "Occasionnel, petite portion"],
              ["Bouillie sucrée + beignets", "Matin de fête, pas matin quotidien"],
              ["Soda ou jus sucré en accompagnement", "À remplacer par eau ou bissap"]],
             [0.45, 0.55]),
            ("encadre", "Le piège de la sauce unique",
                        "Certaines gargotes lient leurs sauces à la farine et au cube : goût uniforme, sodium élevé, glucides ajoutés. Préférez les sauces où l'on voit les feuilles et les morceaux, et demandez « sans cube supplémentaire » quand c'est possible : beaucoup de cuisinières savent déjà le faire pour leurs clients habitués.", ALERTE),
            ("reteniens", [
                "Cinq questions avant de commander : féculent, feuilles, protéine, cuisson, "
                "boisson.",
                "Pâte ou riz + sauce feuilles + poisson : le choix roi de la gargote.",
                "Le frit reste un plat de fête, même dehors.",
            ]),
            ("demain", "Au prochain repas dehors, posez les cinq questions à voix basse avant de choisir, et notez mentalement celle qui a fait basculer votre choix."),
        ],
    ),
    # ---------------------------------------------------------------- 5
    dict(
        num=5,
        titre="Adapter les repas familiaux : un seul plat, des assiettes différentes",
        chapeau="On ne cuisine pas deux fois. La même marmite nourrit tout le monde : c'est "
                "dans l'assiette, au moment du service, que chacun reçoit ce qui lui "
                "convient.",
        blocs=[
            ("p", "La crainte la plus fréquente au diagnostic : devoir cuisiner à part, "
                  "devenir « celui ou celle qui mange autrement ». La méthode de l'assiette "
                  "supprime ce problème : la marmite est unique, le service est individualisé. "
                  "L'enfant qui grandit reçoit un bol plus plein de pâte ; la personne "
                  "diabétique, un bol mesuré entouré de feuilles ; la femme enceinte, une "
                  "part de protéine en plus."),
            ("tableau", ["Personne", "Féculent", "Légumes", "Protéine"],
             [["Enfant 6-12 ans", "1 bol plein", "½ bol", "½ paume"],
              ["Adolescent, travail physique", "1 bol et demi", "1 bol", "1 paume"],
              ["Adulte diabétique", "1 bol mesuré (repère du livre)", "1 bol et demi",
               "1 paume"],
              ["Femme enceinte ou allaitante", "1 bol", "1 bol", "1 paume et demie"],
              ["Personne âgée, peu active", "¾ de bol", "1 bol", "¾ de paume"]],
             [0.34, 0.24, 0.20, 0.22]),
            ("p", "Servir d'abord les légumes dans chaque assiette, puis la protéine, puis "
                  "le féculent : ce simple ordre rend visible la part de chacun sans "
                  "comptage. La louche de sauce arrive en dernier, huile comprise."),
            ("encadre", "Parler à la famille sans faire de leçon",
                        ["Annoncez le changement comme un choix de santé pour tous, pas "
                         "comme un régime pour un seul.",
                         "Impliquez les enfants au marché et au service : ils repèrent vite "
                         "le bol repère.",
                         "Gardez un plat de fête frit ou sucré par semaine : l'interdit total casse la table familiale."],
                        INDIGO),
            ("reteniens", [
                "Une marmite, des assiettes différentes : personne n'est mis à part.",
                "Ordre de service : légumes, protéine, féculent, sauce en dernier.",
                "Le plat de fête hebdomadaire tient la famille entière.",
            ]),
            ("demain", "Au prochain repas familial, servez vous-même les assiettes dans "
                       "l'ordre légumes-protéine-féculent : observez les portions sans rien "
                       "dire."),
        ],
    ),
    # ---------------------------------------------------------------- 6
    dict(
        num=6,
        titre="Fêtes, cérémonies, deuils : manger avec les autres",
        chapeau="Mariages, baptêmes, funérailles : au Bénin, on ne refuse pas un plat offert. On peut honorer l'hospitalité sans perdre l'équilibre, avec trois gestes simples.",
        blocs=[
            ("p", "Les cérémonies durent, et la nourriture y circule toute la journée : "
                  "ignames pilées, riz gras, viandes frites, boissons sucrées. Refuser "
                  "publiquement blesse ; tout accepter dérègle la glycémie pour deux jours. "
                  "Entre les deux, il y a la manière."),
            ("h3", "Trois gestes qui sauvent la fête"),
            ("ol", [
                "Manger avant d'arriver : un repas complet à la maison évite d'avoir faim "
                "face au buffet.",
                "Choisir un seul plat d'honneur et l'accompagner d'eau : la part d'igname "
                "ou de riz offerte se mange lentement, en parlant.",
                "Bouger pendant la fête : saluer, danser, accompagner, la marche après le plat fait baisser la montée.",
            ]),
            ("p", "L'alcool des cérémonies mérite une mention : il provoque des "
                  "hypoglycémies retardées, parfois la nuit suivante. Sous insuline ou "
                  "sulfamides, ne jamais boire à jeun, alterner avec de l'eau, et prévenir "
                  "un proche de confiance. Le chapitre 9 de la Partie I rappelle la règle "
                  "des 15-15."),
            ("encadre", "Ce que l'on peut dire, simplement",
                        "« Je mange un peu aujourd'hui, le docteur veille » suffit : dans la plupart des familles, cette phrase protège sans expliquer. Personne n'a à justifier son assiette devant l'assemblée.", VERT_OLIVE),
            ("reteniens", [
                "Manger avant la fête, choisir un plat d'honneur, boire de l'eau.",
                "Bouger pendant la cérémonie : la marche fait partie du traitement.",
                "Alcool jamais à jeun ; prévenir un proche.",
            ]),
            ("demain", "Préparez votre phrase simple (« je mange un peu, le docteur "
                       "veille ») et dites-la une fois à un proche : elle servira toute "
                       "l'année."),
        ],
    ),
]

from pedagogie import bloc as _schema
CHAPITRES[1]["blocs"].insert(0, _schema("securite"))
CHAPITRES[0]["blocs"].insert(0, _schema("quotidien"))

# Les menus n'ont pas été calculés comme des journées énergétiques complètes.
CHAPITRES[0]['chapeau'] = "Trois exemples de journées pour organiser les repas avec les aliments du marché. Ils ne constituent pas des prescriptions énergétiques ; les quantités s’adaptent avec le soignant."
_noms = ['Exemple de journée sédentaire', 'Exemple de journée active', 'Exemple de journée de travail physique']
_compte = 0
for _i, _b in enumerate(CHAPITRES[0]['blocs']):
    if _b[0] == 'h3' and _b[1].startswith('Modèle '):
        CHAPITRES[0]['blocs'][_i] = ('h3', _noms[_compte]); _compte += 1
    elif _b[0] == 'reteniens':
        CHAPITRES[0]['blocs'][_i] = ('reteniens', ['Trois exemples de journées à adapter, sans objectif énergétique validé.'] + [x for x in _b[1] if 'modèles chiffrés' not in x.lower()])
