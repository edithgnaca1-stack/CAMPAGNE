"""Révision des seules chaînes éditoriales ; préserve code, chemins et valeurs numériques."""
import ast
import json
import re
from pathlib import Path

GUIDE = Path(__file__).resolve().parents[1]


def nettoyer(texte):
    if not isinstance(texte, str):
        return texte
    if texte.strip() == '—':
        return texte
    # Ces classifications sont retirées, sans enlever les attributions ou références.
    texte = re.sub(r'\s*\(?niveau [ABC](?: déclaré)?\)?\s*:\s*[^.]*\.', '', texte, flags=re.I)
    texte = re.sub(r'\s*\(niveau [ABC](?: déclaré)?\)', '', texte, flags=re.I)
    texte = re.sub(r'\s*[·,;:]?\s*NIVEAU [ABC]\b', '', texte, flags=re.I)
    texte = texte.replace('Niveau A/B/C', '').replace('niveaux A/B/C', '')
    # Incises d'abord, puis explications courtes et phrases longues.
    texte = re.sub(r'\s+—\s+([^—]+)\s+—\s+', r', \1, ', texte)
    if ' — ' in texte:
        texte = texte.replace(' — ', ': ' if len(texte) < 100 and '.' not in texte else ', ')
    texte = texte.replace(' – ', ' à ') if not re.search(r'déc\.|févr\.|mars|mai|juin|août|sept\.|nov\.', texte, re.I) else texte
    texte = texte.replace('se manage', 'se prend en charge').replace('manager le diabète', 'prendre en charge le diabète')
    texte = texte.replace('Ce que je retiens', 'À retenir').replace('CE QUE JE RETIENS', 'À RETENIR')
    texte = texte.replace('caisson', 'cuisson').replace('feuilles de legumes', 'légumes-feuilles')
    texte = texte.replace('pas un ordonnance', 'pas une ordonnance')
    texte = re.sub(r'\s+([,.])', r'\1', texte)
    return texte.strip()


def transformer(path):
    raw = path.read_bytes()
    tree = ast.parse(raw.decode())
    parents = {child: node for node in ast.walk(tree) for child in ast.iter_child_nodes(node)}
    lignes = raw.splitlines(keepends=True)
    offsets = [0]
    for line in lignes:
        offsets.append(offsets[-1] + len(line))
    edits = []
    for n in ast.walk(tree):
        if not isinstance(n, ast.Constant) or not isinstance(n.value, str):
            continue
        ancestor = parents.get(n)
        # Les fragments d'une f-string ne peuvent pas être remplacés séparément.
        if isinstance(ancestor, ast.JoinedStr):
            continue
        txt = nettoyer(n.value)
        if txt != n.value:
            start = offsets[n.lineno - 1] + n.col_offset
            end = offsets[n.end_lineno - 1] + n.end_col_offset
            edits.append((start, end, json.dumps(txt, ensure_ascii=False).encode()))
    for a, b, txt in sorted(edits, reverse=True):
        raw = raw[:a] + txt + raw[b:]
    ast.parse(raw.decode())
    path.write_bytes(raw)
    return len(edits)


if __name__ == '__main__':
    fichiers = list((GUIDE/'04_recettes').glob('recettes_part*.py'))
    fichiers += [GUIDE/'08_livre'/f'{nom}.py' for nom in ('partie1','partie2','partie4','partie5','liminaires')]
    for p in fichiers:
        print(p.relative_to(GUIDE), transformer(p))
