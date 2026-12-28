# Tener la página con un enlace

## En tu computador

`python3 scripts/construir.py familia` y abre `salida/index.html`. Los datos van dentro de la página. Si le mandas ese archivo a alguien, le mandas todo.

## Como artefacto privado de Claude

Pídele a Claude:

> Publica mi árbol como un artefacto privado, siguiendo docs/publicar.md.

Los pasos para Claude:

1. Corre `python3 scripts/construir.py familia --artefacto`. En esta versión la página no lleva los datos de las personas. Las historias y las marcas de los papeles sí van adentro.
2. Lee la guía del servidor de artefactos y la descripción de sus capacidades antes de publicar.
3. Publica `salida/index.html`, los `.webp` y los `.jpg`, todos en la raíz.
4. Declara las capacidades `db`, `downloads` y `dictation`. La página usa las colecciones `personas`, `personas_pareja`, `personas_hijo`, `documentos` y `relatos`.
5. Sube cada archivo de `salida/db/<colección>/<id>.json` como un documento con esa misma ruta.
6. Abre la página y revisa que carguen el árbol, un papel y una historia.

El artefacto empieza privado. Antes de compartirlo, piensa quién va a ver los nombres de tus parientes vivos.

Las respuestas del cuestionario quedan en la base de datos, no en `familia/`. Antes de cambiar una persona, Claude debe leer la versión que está guardada allá, para no borrar lo que alguien respondió.

## No uses GitHub Pages con tu familia

Una página de GitHub Pages la puede ver cualquiera. Para el ejemplo inventado está bien. Para tu familia, no.
