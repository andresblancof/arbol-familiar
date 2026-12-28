# Cómo se guardan los datos

Todo va en archivos JSON dentro de `familia/`.

## config.json

| Campo | Qué es |
|---|---|
| `titulo` | El título de la página |
| `arboles` | Uno, dos o tres árboles |
| `grupos` | Las secciones de las historias: `[clave, título, subtítulo]` |
| `lugares` | Los pueblos del mapa |
| `rotulos` | Nombres de mares o montañas en el mapa |
| `centro` | El pueblo que se ve siempre, aunque el mapa esté lejos |

Cada árbol tiene `id`, `nombre` y `anio` (año aproximado de nacimiento, para dibujar). `mujer` en `true` cambia textos como "su hija". `responden` es la lista de quienes contestan las preguntas. Si no está, son la persona, Papá, Mamá y Otro familiar. Los `id` posibles son:

- `yo`: tu árbol. Usa `personas.json`.
- `pareja`: el de tu pareja. Usa `personas_pareja.json`.
- `hijo`: el de un hijo de los dos. Usa `personas_hijo.json`, que solo lleva la clave `a`. La página junta los otros dos: `yo` queda como el papá y `pareja` como la mamá.

Cada lugar tiene una clave en minúsculas y sin tildes. La página la busca dentro de `naceLugar`.

```json
"honda": {"nombre": "Honda", "lon": -74.742, "lat": 5.204}
```

Agrega `"aprox": true` si el punto no es exacto, y `"lejos": true` si está en otro continente.

## personas.json

La clave dice quién es: `a` es el centro, `p` es papá y `m` es mamá. `app` es el papá del papá.

```json
"app": {
  "nombres": "Julián", "apellido1": "Marín", "apellido2": "Acosta",
  "naceAnio": "1921", "naceLugar": "Mompox",
  "vive": "no", "muereAnio": "1994", "muereLugar": "Honda",
  "bodaAnio": "", "bodaLugar": "",
  "estado": "documento", "fuente": "Bautismo de 1921, parroquia…", "duda": false,
  "hermanos": "Teresa Marín Acosta (1918)\nLuis Marín Acosta",
  "recuerdo": "Un párrafo.\n\nOtro párrafo.",
  "fam": []
}
```

- `bodaAnio` y `bodaLugar` son la boda **de los papás** de esa persona.
- `hermanos` lleva un nombre por línea.
- `primos` es el texto libre que escribe la familia en el cuestionario: los hijos de esos hermanos. Claude lo ordena después dentro de `fam`.
- `ns_nombre`, `ns_nace` y parecidos en `true` quieren decir que respondieron "no sé".
- `estado` es `documento`, `familia` o `pista`.

`fam` guarda la pareja y los hijos de cada hermano. El nombre en `n` debe ser igual al de la lista, sin el paréntesis.

```json
"fam": [{
  "n": "Teresa Marín Acosta",
  "nota": "Vivió en Honda.",
  "f": "La fuente",
  "h": [
    {"con": "Hernán Prieto", "b": "1945"},
    {"n": "Diego Prieto Marín", "h": [{"con": "Ana Ruiz"}, {"n": "Un nieto"}]}
  ]
}]
```

Si alguien tuvo hijos con dos parejas, pon en cada hijo `"m": "nombre de esa pareja"`. Con `"suave": true` una persona se ve más clara en el árbol.

## documentos.json

```json
"bautismo-1921": {
  "titulo": "El bautismo de Julián", "fecha": "14 de marzo de 1921", "lugar": "Mompox",
  "texto": "Qué dice el papel.", "fuente": "Parroquia, libro y página",
  "ark": "", "liga": "",
  "personas": ["app"], "imgs": ["bautismo-1921"], "orden": 1
}
```

`ark` es el código de FamilySearch, como aparece después de `3:1:` en la dirección. `liga` es una dirección completa, si el papel está en otro sitio.

## imagenes.json

Lo escribe `scripts/marcar.py`. No hace falta tocarlo.

## historias.json

Es una lista. Cada historia tiene `id`, `a` (el árbol), `g` (el grupo), `t` (título), `r` (años), `s` (resumen), `d` y `m` (documento y marca de la portada), `pa` (los pasos), `fin` (texto final, en HTML) y `pre` (la pregunta para la familia).

Cada paso lleva:

| Campo | Qué es |
|---|---|
| `y` | El año o el momento |
| `t` y `x` | El título y el texto |
| `d`, `p`, `m` | El documento, la página y la marca. Se cuenta desde 0 |
| `e` | `p` papel, `f` lo cuenta la familia, `s` pista, `h` libro de historia |
| `q` | Un texto corto, si no hay documento |
| `mapa` | Dos lugares, para dibujar un viaje: `["sevilla", "mompox"]` |
| `l` | Un enlace |

Los textos de las historias aceptan HTML. Escribe solo lo que tú o Claude hayan redactado, no pegues código de otras páginas.
