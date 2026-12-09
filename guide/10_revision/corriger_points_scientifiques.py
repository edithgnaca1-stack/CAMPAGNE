"""Corrections ciblées documentées ; aucune quantité d'ingrédient n'est recalculée."""
import ast
import json
from pathlib import Path

G = Path(__file__).resolve().parents[1]
JOURNAL = []


def corriger(s):
    original = s
    if 'Les niveaux de preuve distinguent' in s:
        s = s[:s.index(' Les niveaux de preuve distinguent')] + ' Les adaptations locales sont des repères pratiques à discuter avec le soignant, non des résultats démontrés pour chaque plat.'
    if s.startswith("Vivre avec le diabète ne signifie"):
        s = "Vivre avec le diabète ne signifie pas renoncer à sa cuisine. Les aliments disponibles dans nos marchés permettent de composer des repas variés, adaptés aux habitudes familiales et aux ressources du foyer."
    if s.startswith('Version enrichie en calcium : ajouter 1 cuillère à café de poudre de coquilles'):
        s = "Pour varier les sources de calcium, servir avec du petit poisson consommé avec ses arêtes, bien cuit. Ne pas ajouter de poudre de coquilles d'œufs préparée à domicile."
    if '250 g de soja sec donnent 6 bols' in s:
        s = 'Une préparation de soja non sucrée, à cuire complètement et à consommer rapidement.'
    if s.startswith('Ne pas sucrer la marmite') and 'divise par 10' in s:
        s = 'Ne pas sucrer la marmite. Ajouter du sucre augmente les sucres libres du petit-déjeuner.'
    if s.startswith('Sucrer au bol plutôt qu’à la marmite') or s.startswith("Sucrer au bol plutôt qu'à la marmite"):
        s = "Si du sucre est utilisé, le mesurer au bol plutôt que le verser sans mesure dans la marmite."
    if 'facteurs antinutritionnels du soja (trypsine)' in s:
        s = s.replace('facteurs antinutritionnels du soja (trypsine)', 'inhibiteurs de la trypsine du soja')
    if s.startswith('Prévoir la sauce en avance : elle est meilleure réchauffée'):
        s = "Préparer la sauce à l'avance uniquement si elle peut être réfrigérée rapidement ; la réchauffer à cœur avant le service (OMS, Cinq clefs pour des aliments plus sûrs)."
    if 'se conserve 24 à 48 h et se réchauffe' in s:
        s = "Préparer une quantité adaptée au repas. Réfrigérer rapidement les restes dans un récipient propre et fermé, puis réchauffer à cœur avant consommation (OMS, Cinq clefs pour des aliments plus sûrs)."
    if 'se conserve quelques heures à l’ombre' in s or "se conserve quelques heures à l'ombre" in s:
        s = "Conserver la sauce préparée au réfrigérateur jusqu'au service ; l'ombre ne remplace pas la chaîne du froid (OMS, Cinq clefs pour des aliments plus sûrs)."
    if s.startswith('Option sans frigo : sauce préparée le matin'):
        s = "Sans réfrigérateur, préparer la sauce et la pâte au moment du repas. Ne pas garder une sauce cuite toute la journée à température ambiante."
    if s.startswith('Le bissap se conserve 48 h au frais.'):
        s = "Après préparation, refroidir rapidement le bissap et le conserver au réfrigérateur dans un récipient propre et fermé. Sans réfrigérateur, préparer une petite quantité pour consommation immédiate."
    if s.startswith('Au Bénin, 9 cas de diabète sur 10'):
        s = 'Le type 2 domine dans la série hospitalière de Cotonou citée ; cette observation ne mesure pas sa proportion dans toute la population béninoise.'
    if s.startswith('Enquête STEPS Bénin 2008 : 2,6 %'):
        s = "L'enquête STEPS Bénin 2008 rapporte 2,6 % de diabète dans la population étudiée, selon Kérékou-Hodé et al. (2023). Les enquêtes urbaines citées ont mesuré 4,6 % à Cotonou en 2007 et 6,7 % à Porto-Novo en 2014. Au CNHU-HKM, 150 des 157 patients de la série suivie en 2021 avaient un type 2, soit 95,5 % (Kérékou-Hodé et al., 2023). Ces populations et périodes ne sont pas directement comparables."
    if s == 'adultes vivant avec le diabète en Afrique (5,0 %)':
        s = 'adultes de 20 à 79 ans, région Afrique de la FID, 2024'
    if s == "ne savent pas qu'ils sont diabétiques":
        s = 'des adultes diabétiques non diagnostiqués, région Afrique de la FID'
    if s == 'des cas suivis au CNHU de Cotonou sont de type 2':
        s = 'des 157 patients de la série CNHU-HKM, 2021, ont un type 2'
    if 'La louche de service remplit deux bols moyens.' in s:
        s = s.replace('La louche de service remplit deux bols moyens.', "La capacité de la louche varie : la mesurer avec le bol repère avant de l'utiliser pour servir.")
    if s.startswith('Les légumineuses sont le double cadeau'):
        s = "Les légumineuses apportent des protéines et des fibres. Selon la table FAO 2010 reprise ici, 140 g de niébé bouilli apportent environ 192 kcal, 12 g de protéines et 6 g de fibres. Le soja se cuisine notamment en préparation non sucrée ; la filtration retire une partie de ses constituants avec l'okara."
    if 'protéine végétale-laitière' in s:
        s = s[:s.index('Le wagashi,')] + "Le wagashi est un fromage au lait, et non une protéine végétale. Sa composition varie selon la fabrication ; les valeurs non confirmées sont signalées par un tiret."
    if '10 à 12 g de sucre par verre de 215 ml' in s:
        s = s.replace('10 à 12 g de sucre par verre de 215 ml : deux verres = le maximum de sucres libres', 'environ 22 à 26 g de sucre par verre de 215 ml, selon leur étiquette ; deux verres peuvent approcher le repère de sucres libres')
    if "dans une étude sud-africaine" in s:
        s = s.replace('dans une étude sud-africaine', 'dans une étude menée au sud-ouest du Nigeria (doi:10.1080/16070658.2019.1652963)')
    if 'leur texture remplace l’okara' in s.lower() or "Leur texture remplace l'okara" in s:
        s = s.replace("Leur texture remplace l'okara dans les sauces maigres.", 'Leur texture aide à lier les sauces sans farine ajoutée.')
    if s.startswith('Les sucres simples, eux, arrivent d’un coup'):
        pass
    if s.startswith("Aucune étude d'index glycémique de plat béninois n'est publiée"):
        s = "Aucune valeur d'index glycémique propre à ces recettes béninoises n'est retenue ici faute de mesure vérifiable. L'absence de valeur dans le guide ne prouve pas l'absence de toute étude."
    if 'afitin = umami sans sodium' in s.lower():
        s = s.replace('sans sodium', 'sans sel ajouté').replace('SANS SODIUM','SANS SEL AJOUTÉ')
    if '80 g' in s and "au-delà, le repas double d'énergie" in s:
        s = s.replace("au-delà, le repas double d'énergie sans nourrir davantage", "en ajouter davantage augmente l'apport énergétique sans augmenter la portion de légumes ou de protéines")
    if s.startswith('Donner 15 g de sucre rapide :') or s.startswith('1. Donner 15 g de sucre rapide :'):
        s = "1. Si la personne est consciente et peut avaler sans risque, donner 15 g de glucides rapidement absorbés. Vérifier la quantité sur l'étiquette du jus ou des comprimés de glucose ; le poids des morceaux de sucre varie (CDC, 2024)."
    if 'Jamais de sucre si la personne est inconsciente' in s:
        s = "Ne rien donner par la bouche à une personne inconsciente, convulsant ou incapable d'avaler. Alerter les secours ; si elle respire normalement, la placer sur le côté. Administrer le glucagon prescrit si disponible et si une personne sait l'utiliser (CDC, 2024)."
    if 'Aucune donnée ne le montre.' in s:
        s = s.replace('Aucune donnée ne le montre.', "On ne peut pas attribuer le diabète à la consommation d'un seul aliment.")
    if s != original:
        JOURNAL.append({'avant': original, 'apres': s})
    return s


def fichier(path):
    raw = path.read_bytes(); tree = ast.parse(raw.decode()); parents = {ch:n for n in ast.walk(tree) for ch in ast.iter_child_nodes(n)}
    offsets=[0]
    for line in raw.splitlines(keepends=True):offsets.append(offsets[-1]+len(line))
    edits=[]
    for n in ast.walk(tree):
        if isinstance(n,ast.Constant) and isinstance(n.value,str) and not isinstance(parents.get(n),ast.JoinedStr):
            val=corriger(n.value)
            if val!=n.value:edits.append((offsets[n.lineno-1]+n.col_offset,offsets[n.end_lineno-1]+n.end_col_offset,json.dumps(val,ensure_ascii=False).encode()))
    for a,b,v in sorted(edits,reverse=True):raw=raw[:a]+v+raw[b:]
    ast.parse(raw.decode());path.write_bytes(raw)


if __name__=='__main__':
    for p in list((G/'04_recettes').glob('recettes_part*.py'))+[G/'08_livre'/f'{n}.py' for n in ('partie1','partie2','partie4','partie5','liminaires')]:fichier(p)
    (G/'10_revision/releve_corrections.json').write_text(json.dumps(JOURNAL,ensure_ascii=False,indent=2))
    print(len(JOURNAL),'corrections ciblées consignées')
