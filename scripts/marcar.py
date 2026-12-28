#!/usr/bin/env python3
"""Recorta la foto de un papel, tapa datos privados y guarda dónde está cada nombre.

  pip install pillow
  python3 scripts/marcar.py familia/marcas/bautismo-1920.json

El archivo de marcas se escribe así. Todas las cajas son [x1, y1, x2, y2] en pixeles de la foto original:

  {
    "id": "bautismo-1920",
    "foto": "../fotos/bautismo.jpg",
    "recorte": [120, 300, 980, 760],
    "tapar": [[400, 500, 560, 530]],
    "marcas": [
      {"k": "app", "t": "Tomás, el abuelo", "caja": [200, 340, 420, 372]},
      {"k": "", "t": "La fecha del bautismo", "caja": [140, 310, 520, 338]}
    ]
  }

k es la clave de la persona en el árbol. Se deja vacía si la marca no es de una persona.
Queda una copia con cajas rojas en familia/revisar/, para comprobar que las marcas caen bien.
"""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps

if len(sys.argv) != 2:
    sys.exit(__doc__)
f = Path(sys.argv[1]).resolve()
d = json.loads(f.read_text(encoding='utf-8'))
base = f.parent.parent
im = ImageOps.exif_transpose(Image.open((f.parent / d['foto']).resolve())).convert('RGB')
for c in d.get('tapar', []):
    ImageDraw.Draw(im).rectangle(c, fill=(150, 150, 150))
r = d.get('recorte') or [0, 0, *im.size]
im = im.crop(r)
W, H = im.size
marcas = []
for m in d['marcas']:
    a, b, x, y = m['caja']
    if not (r[0] <= a < x <= r[2] and r[1] <= b < y <= r[3]):
        sys.exit(f'La caja de "{m["t"]}" se sale del recorte')
    marcas.append({'k': m.get('k', ''), 't': m['t'], 'x': round((a - r[0]) / W * 100, 2), 'y': round((b - r[1]) / H * 100, 2),
                   'w': round((x - a) / W * 100, 2), 'h': round((y - b) / H * 100, 2)})
(base / 'imagenes').mkdir(exist_ok=True)
(base / 'revisar').mkdir(exist_ok=True)
e = 2 if W < 700 else 1
grande = im.resize((W * e, H * e), Image.LANCZOS) if e > 1 else im
nombre = f'doc-{d["id"]}.jpg'
grande.save(base / 'imagenes' / nombre, quality=84)
p = base / 'imagenes.json'
todas = json.loads(p.read_text(encoding='utf-8')) if p.exists() else {}
todas[d['id']] = {'src': nombre, 'w': W, 'h': H, 'm': marcas}
p.write_text(json.dumps(todas, ensure_ascii=False, indent=1), encoding='utf-8')
dib = ImageDraw.Draw(im)
for m in d['marcas']:
    a, b, x, y = m['caja']
    dib.rectangle((a - r[0], b - r[1], x - r[0], y - r[1]), outline=(255, 0, 0), width=3)
im.save(base / 'revisar' / f'{d["id"]}.png')
print(f'Listo: imagenes/{nombre} con {len(marcas)} marcas. Mira revisar/{d["id"]}.png')
