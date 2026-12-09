"""Pages liminaires : introduction et mode d'emploi du livre."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                                "06_graphisme"))
from charte import ALERTE  # noqa: E402

INTRO = [
    ("citation", "On peut rester de chez soi et bien manger."),
    ("p", "Vivre avec le diabète ne signifie pas renoncer à sa cuisine. Les aliments des marchés d'Abomey-Calavi, de Cotonou ou de Parakou permettent de composer des repas variés, adaptés aux habitudes familiales et aux ressources du foyer."),
    ("p", "Les portions, la fréquence des repas et les modes de préparation comptent autant que le choix des aliments. Une pâte accompagnée de légumes-feuilles et de poisson peut garder sa place à table : la quantité de féculent et l'équilibre du repas sont essentiels."),
    ("p", "Les repères de portions associent pesées, bols, poignées et paumes. La moitié de l'assiette revient aux légumes, un quart aux féculents et un quart aux aliments riches en protéines. Ces proportions s'adaptent aux besoins individuels avec l'équipe soignante."),
    ("p", "Les valeurs nutritionnelles sont des estimations issues de tables de composition, non des analyses de laboratoire. Une valeur absente est indiquée par un tiret. Les niveaux de preuve distinguent les recommandations institutionnelles (A), les résultats d'études publiées (B) et les adaptations pratiques ou hypothèses locales (C)."),
    ("encadre", "Précaution médicale", "L'éducation nutritionnelle ne remplace ni le diagnostic, ni une prescription, ni le suivi par un professionnel de santé. Ne jamais modifier ou arrêter un traitement sans avis médical.", ALERTE),
]
