#!/usr/bin/env python3
"""Arma la página del árbol. No necesita instalar nada.

  python3 scripts/construir.py                      arma el ejemplo en salida/
  python3 scripts/construir.py familia              arma tu árbol, para verlo en tu computador
  python3 scripts/construir.py familia --artefacto  arma la versión para publicar como artefacto de Claude:
                                                    los datos de las personas NO van dentro de la página,
                                                    quedan en salida/db/ para subirlos a la base de datos

La página queda en la carpeta salida/, en el lugar donde corras el programa.
"""
import json, re, shutil, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ARBOLES = {'yo': 'personas', 'pareja': 'personas_pareja', 'hijo': 'personas_hijo'}
ESTADOS = {'documento', 'familia', 'pista', '', None}


def lee(p, si_no):
    if not p.exists():
        return si_no
    try:
        return json.loads(p.read_text(encoding='utf-8'))
    except json.JSONDecodeError as e:
        sys.exit(f'{p.name}: hay un error de escritura en la línea {e.lineno}: {e.msg}')


def revisa(cfg, personas, docs, historias, imagenes, carpeta):
    mal, ojo = [], []
    ids = {a['id'] for a in cfg['arboles']}
    if not ids or ids - set(ARBOLES):
        mal.append('config.json: los árboles solo pueden llamarse yo, pareja o hijo')
    for arbol, gente in personas.items():
        for k, p in gente.items():
            donde = f'personas ({arbol}) {k}'
            if not re.fullmatch(r'a[pm]{0,14}', k):
                mal.append(f'{donde}: la clave debe ser una "a" seguida de "p" (papá) o "m" (mamá)')
            if len(k) > 1 and k[:-1] not in gente:
                ojo.append(f'{donde}: falta la persona de en medio, {k[:-1]}')
            if p.get('estado') not in ESTADOS:
                mal.append(f'{donde}: estado debe ser documento, familia o pista')
            if p.get('estado') == 'documento' and not p.get('fuente'):
                mal.append(f'{donde}: dice que hay un documento, pero no tiene fuente')
            nombres = {re.sub(r'\s*\(.*\)', '', x).strip() for x in (p.get('hermanos') or '').split('\n')}
            for f in p.get('fam', []):
                if f.get('n') not in nombres:
                    mal.append(f'{donde}: "{f.get("n")}" está en fam, pero no en la lista de hermanos')
    for i, im in imagenes.items():
        if not (carpeta / 'imagenes' / im['src']).exists():
            mal.append(f'imagen {i}: no existe imagenes/{im["src"]}')
    for i, d in docs.items():
        for f in ('titulo', 'fecha', 'fuente', 'texto'):
            if not d.get(f):
                mal.append(f'documento {i}: falta {f}')
        for im in d.get('imgs', []):
            if im not in imagenes:
                mal.append(f'documento {i}: no existe la imagen {im}')
    for h in historias:
        con = 0
        for n, p in enumerate(h['pa'], 1):
            donde = f'historia {h["id"]}, paso {n}'
            if p.get('e', 'p') not in 'pfsh':
                mal.append(f'{donde}: e debe ser p, f, s o h')
            if 'd' not in p:
                if not p.get('q') and not p.get('mapa'):
                    mal.append(f'{donde}: sin documento necesita un texto corto en q')
                continue
            con += 1
            if p['d'] not in docs:
                mal.append(f'{donde}: no existe el documento {p["d"]}')
                continue
            imgs = docs[p['d']].get('imgs', [])
            if p.get('p', 0) >= len(imgs):
                mal.append(f'{donde}: el documento no tiene la página {p.get("p", 0)}')
            elif p.get('m', 0) >= len(imagenes.get(imgs[p.get('p', 0)], {'m': []})['m']):
                mal.append(f'{donde}: la imagen no tiene la marca {p.get("m", 0)}')
        if h.get('d') not in docs:
            mal.append(f'historia {h["id"]}: la portada necesita un documento que exista')
        if not con:
            mal.append(f'historia {h["id"]}: no tiene ningún documento. Las historias se cuentan con papeles')
    return mal, ojo


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    artefacto = '--artefacto' in sys.argv
    carpeta = Path(args[0]).resolve() if args else RAIZ / 'ejemplo'
    if not carpeta.exists():
        sys.exit(f'No existe la carpeta {carpeta.name}. Créala con: scripts/nuevo.py "Tu nombre"')
    cfg = lee(carpeta / 'config.json', None) or sys.exit('Falta config.json')
    personas = {a: lee(carpeta / f'{c}.json', {}) for a, c in ARBOLES.items()}
    docs = lee(carpeta / 'documentos.json', {})
    historias = lee(carpeta / 'historias.json', [])
    imagenes = lee(carpeta / 'imagenes.json', {})
    mal, ojo = revisa(cfg, personas, docs, historias, imagenes, carpeta)
    for x in ojo:
        print('Ojo:', x)
    if mal:
        sys.exit('Hay que corregir esto antes de armar la página:\n- ' + '\n- '.join(mal))

    for a, gente in personas.items():
        for k, p in gente.items():
            p['path'] = k
    for i, d in docs.items():
        d['id'] = i
    db = {c: personas[a] for a, c in ARBOLES.items()} | {'documentos': docs}
    pagina = {**cfg, 'imagenes': imagenes, 'historias': historias, 'datos': {} if artefacto else db}
    texto = json.dumps(pagina, ensure_ascii=False).replace('</', '<\\/').replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')
    html = (RAIZ / 'plantilla' / 'index.html').read_text(encoding='utf-8')
    titulo = cfg['titulo'].replace('&', '&amp;').replace('<', '&lt;')
    html = html.replace('{{TITULO}}', titulo).replace('{{CONFIG}}', texto)

    salida = Path.cwd() / 'salida'
    shutil.rmtree(salida / 'db', ignore_errors=True)
    salida.mkdir(exist_ok=True)
    for viejo in salida.glob('doc-*.jpg'):
        viejo.unlink()
    (salida / 'index.html').write_text(html, encoding='utf-8')
    for m in (RAIZ / 'plantilla').glob('*.webp'):
        shutil.copy(m, salida)
    for im in imagenes.values():
        shutil.copy(carpeta / 'imagenes' / im['src'], salida)
    if artefacto:
        for c, filas in db.items():
            for i, x in filas.items():
                p = salida / 'db' / c / f'{i}.json'
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(json.dumps(x, ensure_ascii=False), encoding='utf-8')
    print(f'Listo: salida/index.html. {sum(map(len, personas.values()))} personas, {len(docs)} documentos, {len(historias)} historias.')


main()
