"""Pages liminaires : introduction et mode d'emploi du livre."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                                "06_graphisme"))
from charte import ALERTE  # noqa: E402

INTRO = [
    ("citation", "On peut rester de chez soi et bien manger."),
    ("p", "Ce livre est né d'une colère douce. Autour de nous, trop de personnes "
          "diabétiques quittent leur cuisine : on leur annonce une liste d'interdits qui "
          "ressemble à un exil. Plus de pâte, plus de sauce rouge, plus de repas de fête. "
          "En échange, des aliments importés, chers, sans histoire. Nous pensons l'inverse : "
          "le diabète se manage aussi — et d'abord — avec ce que le marché d'Abomey-Calavi, "
          "de Cotonou ou de Parakou propose toute l'année."),
    ("p", "Nos plats ne sont pas le problème. Nos portions, nos fréquences et certaines "
          "préparations, parfois, le deviennent. La différence est essentielle : elle rend "
          "le changement possible sans reniement. Une pâte bien entourée de feuilles et de "
          "poisson, servie dans le bol qui convient, reste un plat béninois — et devient un "
          "repas qui protège."),
    ("p", "Vous trouverez ici trente recettes de chez nous, pesées et calculées, chacune "
          "avec son assiette dessinée à l'échelle réelle ; les repères de portions du Guide "
          "alimentaire du Bénin traduits en bols, en poignées et en paumes ; et une méthode "
          "simple : moitié de légumes, quart de féculent, quart de protéine. Rien "
          "d'importé n'est imposé. Rien n'est promis qui ne soit sourcé."),
    ("p", "Ce livre est un outil d'éducation, pas un ordonnance. Il ne remplace ni un "
          "diagnostic, ni un traitement, ni votre soignant. Il vous donne les mots, les "
          "mesures et les gestes pour travailler avec eux — en gardant votre cuisine, votre "
          "famille et votre plaisir de manger."),
]

USAGE = [
    ("h2", "Comment utiliser ce livre"),
    ("h3", "Trois niveaux d'affirmation, toujours signalés"),
    ("ul", [
        "Niveau A — Repère officiel : recommandation d'une institution (OMS, Association "
        "américaine du diabète, Guide alimentaire du Bénin). Encadrés verts ou mentions "
        "« repère ».",
        "Niveau B — Ce que disent les études : résultat publié, évalué par des pairs, avec "
        "ses limites. Encadrés sable portant la mention « niveau B ».",
        "Niveau C — En pratique chez vous : hypothèse de travail, expérience de terrain, "
        "adaptation locale. Toujours déclarée comme hypothèse.",
    ]),
    ("h3", "Le code couleur"),
    ("ul", [
        "Chaque partie a sa couleur d'ouverture ; chaque catégorie de recettes a son "
        "bandeau (ocre des petits-déjeuners, brique des céréales, indigo des poissons…).",
        "Le rouge d'alerte signale uniquement ce qui protège : hypoglycémie, précautions, "
        "sel. Ce n'est jamais une punition, c'est un garde-fou.",
        "Les chiffres nutritionnels portent toujours la mention « estimation » : ce sont "
        "des ordres de grandeur calculés, pas des analyses de laboratoire.",
    ]),
    ("h3", "Les pictogrammes"),
    ("ul", [
        "Horloge : temps de préparation. Marmite : temps de cuisson.",
        "Pièces (1 à 3) : coût du repas au marché. Flocon barré : se passe de "
        "réfrigérateur.",
        "Bol et assiette vus du dessus : proportions réelles calculées pour la recette.",
    ]),
    ("h3", "Par où commencer ?"),
    ("ul", [
        "Vous cuisinez pour une personne diabétique : Partie III, choisissez cinq recettes, "
        "suivez l'assiette dessinée.",
        "Vous voulez comprendre d'abord : Partie I, chapitres 1, 7 et 8.",
        "Vous animez un groupe : chapitres 3 (idées reçues) et 8 (portions), puis la page "
        "de méthode en fin de livre.",
    ]),
    ("encadre", "Mention d'usage",
                "Ce guide est un outil d'éducation nutritionnelle. Il ne remplace ni un "
                "diagnostic, ni une prescription, ni le suivi par un professionnel de "
                "santé. Il ne propose jamais de modifier ou d'arrêter un traitement.",
                ALERTE),
]
