#!/usr/bin/env python3
"""Crea una familia vacía, lista para empezar con las preguntas.

  python3 scripts/nuevo.py "Camila"
  python3 scripts/nuevo.py "Camila" --anio 1992
  python3 scripts/nuevo.py "Andrea" --pareja "Luis" --hijo "Sara"

Deja todo en familia/. Si ya existe, no la toca.
Con --hijo, el árbol principal queda como el papá y la pareja como la mamá.
"""
import argparse, json, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
q = argparse.ArgumentParser(description='Crea una familia vacía')
q.add_argument('nombre', help='de quién es el árbol')
q.add_argument('--anio', type=int, default=1990, help='año aproximado de nacimiento, solo para dibujar')
q.add_argument('--pareja')
q.add_argument('--hijo')
q.add_argument('--carpeta', default='familia')
a = q.parse_args()
if a.hijo and not a.pareja:
    sys.exit('Para el árbol de un hijo hacen falta los dos papás: agrega --pareja')
d = Path(a.carpeta).resolve()
if d.exists():
    sys.exit(f'La carpeta {d.name} ya existe. No la cambié.')
base = json.loads((RAIZ / 'ejemplo' / 'config.json').read_text(encoding='utf-8'))
arboles = [{'id': 'yo', 'nombre': a.nombre, 'anio': a.anio}]
if a.pareja:
    arboles.append({'id': 'pareja', 'nombre': a.pareja, 'anio': a.anio})
if a.hijo:
    arboles.append({'id': 'hijo', 'nombre': a.hijo, 'anio': a.anio + 30})
base |= {'titulo': f'Árbol de {a.nombre}', 'arboles': arboles,
         'grupos': [['pa', 'Por el lado de papá', ''], ['ma', 'Por el lado de mamá', '']]}
for x in ('imagenes', 'marcas', 'fotos'):
    (d / x).mkdir(parents=True)
for n, v in {'config': base, 'personas': {}, 'documentos': {}, 'imagenes': {}, 'historias': []}.items():
    (d / f'{n}.json').write_text(json.dumps(v, ensure_ascii=False, indent=1), encoding='utf-8')
print(f'Listo: {d.name}/ está vacía. Ahora corre: scripts/construir.py {a.carpeta}')
