#!/usr/bin/env python3
"""Hace arbol-familiar.skill, para instalar todo como una skill de Claude. Nunca incluye familia/."""
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
VAN = ['SKILL.md', 'NOTICE', 'plantilla', 'scripts', 'ejemplo', 'docs', 'licencias']
destino = Path.cwd() / 'arbol-familiar.skill'
with zipfile.ZipFile(destino, 'w', zipfile.ZIP_DEFLATED) as z:
    for v in VAN:
        p = RAIZ / v
        for f in ([p] if p.is_file() else sorted(p.rglob('*'))):
            if f.is_file() and '__pycache__' not in f.parts and f.name != '.DS_Store':
                z.write(f, Path('arbol-familiar') / f.relative_to(RAIZ))
print('Listo:', destino.name)
