# Árbol familiar con papeles

Una página para armar el árbol de tu familia con documentos reales. Se abre en el celular y en el computador.

Tiene:

- **Familia.** Un abanico de antepasados y un árbol con tíos y primos.
- **Papeles.** Las páginas originales, con los nombres marcados en amarillo.
- **Historias.** La vida de cada rama, contada paso a paso con sus documentos.
- **Mapa.** El viaje de la familia, de pueblo en pueblo.
- **Preguntas.** Una entrevista por rondas. Empieza por los papás, los tíos y lo que uno recuerda.

La familia que trae el repo es inventada. Sirve para ver cómo queda.

## Verlo en dos minutos

Necesitas Python 3.9 o más nuevo. No hay que instalar nada más.

```
python3 scripts/construir.py
```

Abre `salida/index.html`. Lo que escribas ahí se guarda solo en ese navegador.

## Hacer el tuyo con Claude

Hay dos formas. Las dos llevan lo mismo.

**Como skill.** Es la forma más fácil.

1. [Descarga la skill](https://github.com/andresblancof/arbol-familiar/raw/main/arbol-familiar.zip). No abras ni descomprimas el archivo.
2. Entra a [claude.ai/plugins](https://claude.ai/plugins), toca **Add** y después **Upload plugin**.
3. Escoge el archivo que descargaste.

**Con esta carpeta.** Ábrela con Claude Code, o conéctala en la app de Claude en tu computador.

Después escribe:

> Quiero hacer el árbol de mi familia. Empieza con las preguntas fáciles.

Claude te pregunta por tus papás, tus tíos y lo que recuerdes. Con eso arma la primera versión. Luego:

1. **Siéntate con tu familia.** El plan está en [docs/plan-familia.md](docs/plan-familia.md): cuatro ratos cortos.
2. **Busca los papeles.** Crea una cuenta gratis en [FamilySearch](https://www.familysearch.org), entra tú mismo y pídele a Claude que busque rama por rama.
3. **Cuenta las historias.** Con dos o tres papeles ya sale la primera.

En [docs/frases.md](docs/frases.md) hay frases que funcionan. Cuando quieras una página con enlace, sigue [docs/publicar.md](docs/publicar.md).

## Hacerlo sin Claude

```
python3 scripts/nuevo.py "Tu nombre"
python3 scripts/construir.py familia
```

Abre `salida/index.html` y ve a **Preguntas**. Las respuestas se guardan en ese navegador.

## Las cuatro reglas

1. **Cada dato dice de dónde salió.** Hay tres niveles: lo prueba un documento, lo cuenta la familia, o es solo una pista.
2. **Un nombre igual no es la misma persona.** Tiene que coincidir algo más: los papás, el pueblo, la fecha o la pareja.
3. **Con los vivos, cuidado.** Solo el nombre y el parentesco. Nada de fechas de nacimiento, cédulas ni direcciones.
4. **Tu familia no va en el repo.** Todo lo tuyo vive en `familia/`.

## Qué hay adentro

| Archivo | Qué es |
|---|---|
| `SKILL.md` | El método completo, para Claude |
| `docs/plan-familia.md` | El plan para sentarse con la familia |
| `docs/buscar.md` y `docs/frases.md` | Dónde buscar y cómo pedirlo |
| `docs/historias.md` | Cómo escribir y depurar las historias |
| `docs/diseno.md` | Colores, letra, vistas y animación |
| `docs/datos.md` y `docs/publicar.md` | El formato de los datos y cómo publicar |
| `plantilla/` | La página y los mapas |
| `ejemplo/` | La familia inventada |
| `scripts/` | Los programas: crear, armar, marcar papeles y empaquetar |

## Créditos

- El abanico y la regla de los años se adaptaron de [Storigin](https://github.com/etienne0101/storigin), con licencia Apache 2.0. El texto está en `licencias/`.
- El estilo claro se inspira en el árbol de Tyler Beauchamp.
- Mapas: relieve ETOPO1, de la NOAA. Costas y ríos de Natural Earth y GLOBE. El detalle es mejor en Colombia.
