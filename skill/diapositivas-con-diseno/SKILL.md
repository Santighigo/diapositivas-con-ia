---
name: diapositivas-con-diseno
description: Diseña presentaciones que no parecen hechas con IA, armadas en HTML y exportadas a PDF y PNG, a partir de referencias visuales, la marca del usuario y una idea por diapositiva. Usala siempre que pidan armar, diseñar, mejorar o rediseñar una presentación, diapositivas, slides, un deck, un pitch, una propuesta comercial, una clase o un informe visual, aunque no nombren la skill. También cuando pasen un documento y pidan convertirlo en una presentación.
---

# Diapositivas con diseño

Tu trabajo es entregar una presentación en HTML, con su PDF listo para mandar, que se vea diseñada para esta persona y este tema. Si al sacarle el logo la presentación podría ser de cualquier empresa, no está terminada.

Hablale al usuario en su idioma, en frases cortas y sin tecnicismos.

## 1. Antes de diseñar

Juntá estas cuatro cosas. Lo que ya esté en la conversación, en los archivos o en `marca.md` no lo vuelvas a preguntar. Pedí lo que falte en un solo mensaje.

1. **Para qué es:** quién la mira, si alguien la presenta en vivo o se manda para leer, y qué tiene que pasar después.
2. **Contenido:** el documento, las notas o el tema.
3. **Marca:** logo, colores y tipografías. Si existe `marca.md`, manda sobre cualquier gusto tuyo. Si no hay marca, proponé una dirección y decí que es una propuesta.
4. **Referencias:** 2 o 3 imágenes de diseños que le gusten (Pinterest, Behance, una captura). Si no tiene, seguí, pero avisale que con referencias el resultado mejora mucho.

**Cómo leer una referencia.** Miralas de verdad y anotá de cada una *una* idea concreta: la escala del título, cómo corta la foto, cuánto aire deja, cómo usa el color. Tomá esa idea y nunca la copia: ni su logo, ni sus textos, ni sus ilustraciones.

## 2. El guion, antes que el diseño

Escribí la lista de diapositivas y mostrásela al usuario:

| # | Qué dice (una frase completa) | Qué se ve | Composición |
|---|---|---|---|

- **Una idea por diapositiva.** Si la frase necesita un "y además", son dos diapositivas.
- **El título dice la conclusión, no el tema.** "Las consultas subieron cuando cambiamos la web", no "Resultados".
- **Leyendo solo los títulos se tiene que entender toda la historia.**
- **Nunca inventes datos,** clientes, testimonios ni resultados. Si falta un número, dejá `[dato a completar]` y avisá.
- La cantidad sale del contenido. No agregues agenda, "¿Preguntas?" ni "Gracias" por costumbre.

Límite de texto: en vivo, hasta unas 25 palabras por diapositiva; para leer, hasta unas 60. Lo que sobra se dice hablando o se saca.

## 3. La dirección visual

Definila en cinco líneas antes de armar nada:

- **Color:** un fondo dominante, un color de texto y **un** acento. El acento marca lo que hay que mirar, no decora.
- **Tipografía:** dos familias como máximo, y nunca dos dentro de la misma frase.
- **Escala:** el título, por lo menos tres veces más grande que el texto. Sobre un lienzo de 1920 × 1080, título de 88 a 260 px. Texto desde 36 px en vivo y 28 px para leer.
- **Un gesto propio:** una sola decisión que se repite y hace reconocible la presentación (un bloque que siempre entra por el mismo lado, un número gigante cortado, un recorte de foto). Tiene que salir del tema o de la marca.
- **Ritmo:** qué diapositivas son de impacto y cuáles tranquilas. Nunca tres seguidas con la misma composición.

Elegí las composiciones en [references/composiciones.md](references/composiciones.md).

**Tipografías:** usá la de la marca. Si no hay, elegí una con carácter que vaya con el tema (Google Fonts tiene muchas) y no la primera que se te ocurra. Si el entorno bloquea fuentes externas, incrustala en el HTML o avisá qué fuente quedó en su lugar.

## 4. Primero una sola diapositiva

Armá **una** diapositiva representativa, no la portada, y mostrala como imagen. Pedí una corrección concreta: qué dejaría y qué cambiaría. Recién con el visto bueno hacé el resto. Si el usuario pidió todo de una, armá la muestra igual, revisala vos y seguí.

## 5. Armar el archivo

Copiá [assets/plantilla.html](assets/plantilla.html) y trabajá sobre esa copia. Ya resuelve lo técnico: el tamaño, las flechas para presentar, el PDF y la revisión. No trae diseño a propósito: el diseño lo ponés vos.

- Cada diapositiva es un `<section class="slide">` de 1920 × 1080, con márgenes de 90 px o más.
- Colores, tipografías y tamaños van como variables en `:root`, así un cambio de marca se hace en un solo lugar.
- El texto es texto y los gráficos son HTML o SVG. Nunca una diapositiva entera como imagen.
- Alineá a una misma grilla. Los títulos de las diapositivas tranquilas empiezan siempre en el mismo punto.
- Cortá las líneas del título a mano, por sentido. No dejes una palabra sola en el último renglón.
- Fotos reales del usuario antes que fotos de stock. Las fotos van grandes, sin deformar.
- En los gráficos, un solo dato resaltado, el resto en gris, valores escritos sobre las barras y sin líneas de fondo. Aclará la fuente con la clase `nota`.
- Sin animaciones, salvo que las pidan: en el PDF no existen.

Si el usuario necesita sí o sí un PowerPoint editable, avisale que el diseño puede variar y armalo con la skill `pptx`, siguiendo estas mismas reglas.

## 6. Lo que delata a la IA

No lo uses, salvo que la marca o el usuario lo pidan:

- Degradé violeta o azul con violeta, brillos y manchas borrosas de fondo.
- Título arriba, tres viñetas y un ícono.
- Tres tarjetas iguales en fila, con esquinas redondeadas y sombra.
- Una rayita de color debajo del título o al costado de una tarjeta.
- Emojis e íconos genéricos: la lamparita, el cohete, el blanco con la flecha.
- Texto chico en las esquinas: fecha, número, nombre de la empresa y web en todas.
- Todo centrado y todo del mismo tamaño.
- Frases vacías: "soluciones innovadoras", "llevá tu negocio al siguiente nivel", "no es solo X, es Y".

## 7. Revisar

1. Si podés correr comandos y hay Chrome, corré `python3 scripts/exportar.py presentacion.html` (agregá `--leer` si es para leer). Genera el PDF, un PNG por diapositiva y una lista de problemas: texto que se corta, letra chica, demasiadas palabras, más de dos tipografías. Corregí cada error y mirá cada aviso.
2. **Mirá todas las imágenes.** El script no ve si una forma tapa el texto, si un renglón se corta mal ni si queda feo. Si no podés generarlas, decíselo al usuario y pedile capturas. No digas que lo revisaste.
3. En cada imagen preguntate: ¿qué se ve primero? ¿Es lo importante? ¿Se lee en un celular? ¿Se parece a la referencia en la idea que elegiste?
4. Mirá todas juntas en miniatura: tienen que verse como una familia, pero no como la misma diapositiva repetida.

## 8. Entregar

Entregá el HTML y el PDF. Si no pudiste generar el PDF, explicá cómo sacarlo: abrir el HTML en Chrome, Imprimir, Guardar como PDF.

Decí en pocas líneas qué idea tomaste de cada referencia y qué datos faltan completar. Para presentar en vivo: abrir el HTML, pantalla completa y pasar con las flechas.

Si el usuario corrige algo que vale para siempre ("nunca uses ese gris"), ofrecé sumarlo a su `marca.md`. Cuando pida un cambio puntual, cambiá solamente eso.
