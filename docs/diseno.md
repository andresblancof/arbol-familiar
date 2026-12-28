# La parte gráfica y la animación

La página está en `plantilla/index.html`. Es un solo archivo, sin librerías. Esto es lo que hay que cuidar si se cambia.

## La idea

Papel claro, tinta oscura y mucho aire. Lo que más se ve son los documentos y los nombres. Los controles flotan en las esquinas.

## Colores

| Uso | Color |
|---|---|
| Fondo | `#F8F8F3` |
| Tinta | `#20231F` |
| Texto secundario | `#686D64` |
| Rama del papá del papá | arena, `#DDD3C3` |
| Rama de la mamá del papá | verde claro |
| Rama del papá de la mamá | azul, `#C5D6E4` |
| Rama de la mamá de la mamá | rosado |
| Resaltado en los papeles | amarillo, `#F3D34F` con transparencia |

Cada abuelo tiene un color. Sus antepasados, sus viajes y sus historias lo heredan, así que uno sabe siempre de qué rama viene algo.

## Letra

- **Newsreader** para nombres, títulos y años.
- **Inter** para botones y texto de apoyo.

Los títulos van en tamaño grande y peso normal. No uses negrita para dar importancia: usa el tamaño.

## Las vistas

- **Abanico.** La persona en el centro y una generación por anillo. Los tíos salen al borde, más claros.
- **Árbol.** De izquierda a derecha, con tíos, primos y sus hijos. Las ramas se abren al tocarlas.
- **Papeles.** Fondo oscuro, para que el papel resalte. Los nombres se marcan y se conectan con la persona.
- **Historias.** El papel fijo y el texto que baja.
- **Mapa.** Un viaje por el tiempo, del pueblo de cada persona al de su hijo.
- **Preguntas.** Una sola pregunta por pantalla.

## Movimiento

El movimiento explica algo. No es decoración.

| Dónde | Qué pasa | Para qué |
|---|---|---|
| Al abrir | Los anillos aparecen del centro hacia afuera | Mostrar que se va hacia atrás en el tiempo |
| Entre abanico, árbol y mapa | Cada persona viaja a su nuevo sitio | No perder de vista a nadie |
| En las historias | El papel se mueve y se acerca al renglón | Mostrar la prueba |
| En el mapa | La línea se dibuja al avanzar los años | Contar el viaje |

- Dura entre 0,2 y 0,9 segundos. Los botones, 0,16.
- Arranca rápido y frena suave: `cubic-bezier(.23,1,.32,1)`.
- Si el equipo pide menos movimiento, casi todo pasa de inmediato. Hay que mantener eso.

## Al cambiar algo

- Un dato con estado `pista` siempre se ve distinto: borde punteado o color más claro.
- Los botones miden por lo menos 44 pixeles de alto.
- Todo se puede usar con teclado.
- Pruébalo a 390 pixeles de ancho, como un celular.
- Si pides otro estilo, cambia primero los colores que están en `:root`. Conserva las cuatro ramas distintas.
