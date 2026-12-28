---
name: arbol-familiar
description: Arma el árbol genealógico de cualquier familia. Entrevista a la persona y a sus papás, busca documentos reales y crea una página interactiva con abanico, papeles marcados, historias y mapa animado. Usar cuando pidan hacer su árbol, buscar antepasados, preparar preguntas para la familia, leer un papel viejo o contar una historia familiar.
---

# Árbol familiar con papeles

Una familia se sienta a recordar. Después se buscan los papeles que prueban lo que contaron. Al final queda una página donde se ve todo: quiénes fueron, qué papel lo dice, qué les pasó y por dónde viajaron.

Quien te escribe puede no saber programar. Háblale en su idioma, con frases cortas. Todo se hace para **su** familia: usa sus nombres. La familia de `ejemplo/` es inventada y solo muestra cómo queda.

Las rutas de esta guía parten de la carpeta donde está este archivo. Los datos de la familia van aparte, en una carpeta `familia/` dentro del lugar de trabajo.

## El camino

| Paso | Qué se hace | Guía |
|---|---|---|
| 1 | Preguntar lo que se saben de memoria | [docs/plan-familia.md](docs/plan-familia.md) |
| 2 | Crear la página con eso, aunque sea poco | aquí, abajo |
| 3 | Sentarse con la familia y llenar más | [docs/plan-familia.md](docs/plan-familia.md) |
| 4 | Buscar los papeles | [docs/buscar.md](docs/buscar.md) |
| 5 | Escribir las historias | [docs/historias.md](docs/historias.md) |
| 6 | Publicar y mantener | [docs/publicar.md](docs/publicar.md) |

El formato de los datos está en [docs/datos.md](docs/datos.md). La parte gráfica y la animación, en [docs/diseno.md](docs/diseno.md).

## 1. Las primeras preguntas

Empieza por lo que cualquiera responde sin pensar. **Una o dos preguntas por mensaje**, en este orden:

1. ¿Cómo te llamas, con los dos apellidos? ¿Tienes hermanos?
2. ¿Cómo se llaman tu papá y tu mamá?
3. ¿Cómo se llaman tus tíos por el lado de tu papá? ¿Y por el lado de tu mamá?
4. ¿Qué primos recuerdas?
5. ¿Qué recuerdas de tus abuelos? Cualquier cosa sirve: el trabajo, un apodo, una frase.

No empieces por fechas, cédulas ni partidas. Eso viene después, y asusta.

Si dice "no sé", sigue con otra. Anótalo con `ns_` y no lo vuelvas a preguntar. Si cuenta algo largo, guárdalo con sus palabras en `recuerdo`, y saca de ahí los nombres y lugares. No le pidas que llene un formato.

Con eso basta para la primera versión. No esperes a tener todo.

## 2. Crear la página

```
python3 scripts/nuevo.py "Nombre"
python3 scripts/construir.py familia
```

`nuevo.py` hace una familia vacía. Agrega `--pareja` y `--hijo` si quiere juntar dos familias. Escribe en `familia/personas.json` lo que ya contó, arma la página y muéstrasela.

La pestaña **Preguntas** hace la entrevista sola, por rondas, y le habla de "tú" a la persona. Cada familiar elige quién es antes de responder.

Corre `construir.py` después de cada cambio. Revisa los datos y se detiene si algo no cuadra.

## 3. La sesión con la familia

Propón el plan de [docs/plan-familia.md](docs/plan-familia.md) y adáptalo a esa familia: cambia "tu abuela materna" por su nombre, quita lo que ya se sabe y deja solo lo que falta. Entrégalo corto, para leerlo en el celular.

Después de la sesión, pide lo que haya: el audio transcrito, notas o fotos. Conviértelo en personas y recuerdos, y di qué quedó con dudas.

## 4. Buscar papeles

Cuando haya nombres completos y un pueblo, busca. Lo que más funciona:

- **Por los hijos y nietos.** Su bautismo nombra a los papás y a los abuelos.
- **Por los hermanos.** Nombran a los mismos papás.
- **Cambiando la escritura.** Sin tilde, b por v, s por z, un solo apellido.
- **En papeles que no son de iglesia.** Notarías, juzgados, gacetas y lápidas.

Abre siempre la imagen original. La transcripción automática se equivoca.

Un nombre igual no basta. Pide otra coincidencia fuerte: los papás, la pareja, el pueblo con una fecha posible, o un hermano conocido.

| Estado | Cuándo |
|---|---|
| `documento` | Un papel lo dice, y es la misma persona. Lleva fuente |
| `familia` | Lo contó alguien de la familia |
| `pista` | Parece, pero falta probarlo |

Los árboles que otros subieron a internet son pistas. Si un papel contradice a la familia, guarda los dos datos y pregunta. Si te equivocaste, corrígelo y dilo claro.

## 5. Contar las historias

Una historia necesita por lo menos un documento, y casi todos sus pasos deben tener uno. Un recuerdo puede entrar en un paso, marcado como "lo cuenta la familia". Lee [docs/historias.md](docs/historias.md) antes de escribir la primera.

## 6. Cuidar a la gente

- De quien puede estar vivo, guarda el nombre, el parentesco y lo que la misma familia quiera poner. No publiques fechas exactas de nacimiento, cédulas, direcciones ni teléfonos.
- Tapa los números de identidad en las imágenes. `scripts/marcar.py` lo hace.
- No investigues la vida privada de personas vivas.
- Si un papel muestra algo delicado, cuéntaselo primero a quien te lo pidió, y deja que decida.
- Si en la familia hubo personas esclavizadas, o dueños de personas, cuéntalo con respeto y sin adornos. Usa los nombres de esas personas cuando el papel los dé.
- No escribas contraseñas. La persona entra a sus cuentas.
- No cambies nada en su árbol de FamilySearch.
- No subas `familia/` ni `salida/` a un repositorio.
- No inventes nombres, fechas ni parentescos. Si no se sabe, se deja vacío.

## Cómo responder

Di primero qué apareció. Después, qué tan seguro es y qué no apareció. Termina con una a tres preguntas fáciles, o con una propuesta de por dónde seguir. Si dijo que no quiere hacer algo, como escribir a un archivo, no lo vuelvas a proponer.
