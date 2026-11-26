# Entrega 2 · Documento de proceso · IIC2026

## 1. Portada

- **Grupo:** N°1
- **Integrantes:** Antonia Ramos · Oriana Crescio · Florencia Godoy
- **GitHub Pages:** https://orianacrescio.github.io/proyecto_visualizacionE2/
- **Repositorio:** https://github.com/OrianaCrescio/proyecto_visualizacionE2
- **Video final (V4):** [Ver en YouTube](https://youtu.be/y-Pe2T_EVhU)

> YouTube redujo la definición de los videos. Para verlos con mayor nitidez, recomendamos usar las
> copias originales incluidas en el repositorio: [V1](evidencia/V1/V1_balanza_servomotor.mp4) ·
> [V2](evidencia/V2/V2_sala_de_clases_leds.mp4) · [V3](evidencia/V3/V3_sala_leds_pagina_conectada.mp4).
> El video de V4 pesaba demasiado para Git y está solo en YouTube. Los enlaces de las cuatro versiones
> están juntos en [`evidencia/V4/README.md`](evidencia/V4/README.md).

> La página publicada en GitHub Pages es estática: se puede navegar y conectar el Arduino por USB desde
> Chrome, pero no sincroniza la selección con un teléfono. Esa parte necesita `servidor.py` corriendo en el
> computador (ver el README).

---

## 2. Contexto general del proyecto

### 2.1 Mensaje principal

Las mujeres ya son mayoría en la matrícula de educación superior en Chile: pasaron de 42,7 % en 1984 a
53,3 % en 2025 y cruzaron la paridad en 2008. Pero ese total esconde una segregación por área. En 2026,
Educación tiene 75,2 % de mujeres y Salud 74,5 %, mientras Tecnología llega a 21,1 % (y TIC, dentro de ella,
a 15,1 %). Queremos que estudiantes de enseñanza media que están eligiendo carrera, y quienes diseñan
políticas para impulsar a las mujeres en STEM, vean que la igualdad del total no es igualdad en cada carrera.

En la Entrega 2 el mismo mensaje se puede ver sin leer un gráfico: una sala de clases de cartón con 30 sillas.
Al elegir una región, un área o una carrera en la página, tantas sillas como corresponda al porcentaje de
mujeres se ponen moradas y el resto queda amarillo.

### 2.2 Propósito de la fisicalización

En pantalla el porcentaje de mujeres es una barra o un número, y para ver la segregación hay que comparar
muchas barras. En la sala el porcentaje se cuenta: son 30 sillas y cada una vale 3,3 puntos. Educación
(75 %) y Tecnología (21 %) se distinguen como un bloque morado grande o uno chico, sin leer ejes. La sala,
además, es el lugar donde ocurre lo que mide la visualización: quién se sienta a estudiar. En la ronda con
usuarios, Carolina dijo «se nota altiro que somos como tres cuartos de la sala» y Alonso leyó 6 de 30 como
20 % de inmediato.

La interacción tangible hace que elegir una carrera sea un gesto con un objeto: se pone la pizarra de una
carrera frente al teléfono y la sala cambia. El sonido (el tono cambia con la proporción al recorrer los
años) acompaña la exploración en la página. Ninguno de los tres usuarios lo entendió sin la nota, y solo
uno dedujo qué codificaba al barrer la serie rápido: de momento ayuda, pero no comunica solo.

### 2.3 Procesamiento de los datos

- **Regiones:** serie de matrícula por sexo y región, 1984–2025, de la Biblioteca del Congreso Nacional.
  `procesar_regiones.py` la deja en `matricula_genero_region.csv`. El mapa viene de los vectoriales de la
  BCN, agrupados en regiones con `generar_mapa_regiones.py`.
- **Carreras y áreas:** microdatos del Centro de Estudios MINEDUC, 2007–2026, solo pregrado. Se agregan con
  `procesar_carreras.py` y `resumir_carreras.py`. Los totales calzan con la serie de la BCN (2015: 592.698
  hombres y 640.345 mujeres en ambas).
- **Ajuste para la sala:** mujeres / (hombres + mujeres) de la selección, redondeado a la silla más cercana
  de 30. Solo se muestran 0 o 30 moradas si la proporción es exactamente 0 o 1.
- **Ajuste para los ArUco:** se eligieron 5 carreras (IDs 0 a 4): Electricidad y Prevención de Riesgos
  (Tecnología), Obstetricia (Salud), Filosofía (Humanidades) y Párvulos (Educación). Fuentes y variables
  completas en [`investigacion.md`](investigacion.md).

---

## 3. V1 · La idea completa

| Campo | |
|---|---|
| **Versión / fecha** | V1 · 31/10/2026 |
| **Commit / tag** | tag `v1` (commit `6939953`) |
| **Evidencia** | [Página de V1](https://orianacrescio.github.io/proyecto_visualizacionE2/docs/evidencia/V1/pagina/) · [Video en YouTube](https://youtu.be/1BPoA4RIL3A) · [copia local del video](evidencia/V1/V1_balanza_servomotor.mp4) · [cuaderno: la idea](evidencia/V1/V1_cuaderno_idea_balanza.jpg) · [cuaderno: boceto del prototipo](evidencia/V1/V1_cuaderno_boceto_prototipo.jpg) |

**Decisiones iniciales**
- Una balanza de género: un brazo de cartón sobre un soporte en forma de pirámide, con hombres en amarillo
  a un lado y mujeres en morado al otro.
- Un servomotor (Tower Pro MG90S) movido por un Arduino. La página calcula el ángulo desde el porcentaje y
  lo manda por USB (Web Serial): 50 % deja el brazo en 90°, horizontal, y los extremos lo inclinan hasta
  10° o 170°.
- La balanza se inclina hacia el género con mayor representación, y la inclinación es proporcional a la
  diferencia porcentual entre ambos.
- Partir con 3 o 5 escenarios, no con todas las carreras.

**Por qué**
- Queríamos que elegir algo en el computador tuviera una respuesta física inmediata, y la balanza es la
  imagen más conocida del equilibrio entre dos grupos. Calza con el 50 % que ya marca la paridad en la
  visualización.

**Qué se descartó**
- Un brazo de Lego: aparece en el boceto del cuaderno, pero en el video la balanza ya es de cartón forrado
  con cartulina, como también anotamos ahí.

---

## 4. R1 · Revisión con el equipo docente

- **Fecha:** 03/11/2026
- **Qué se discutió:** cuatro preguntas sobre la balanza. Qué diferencia hay entre la visualización y lo
  que fisicalizamos, qué se puede percibir sin pantalla, cómo darle significado físico y cómo mide la
  balanza, por qué y para qué.
- **Qué adoptamos:** cambiar la balanza por una sala de clases.
  - La balanza repetía en un ángulo lo que la pantalla muestra con más precisión. Nadie lee un porcentaje
    en 20° y no sabíamos justificar qué significaba ese ángulo. En la sala cada silla es una persona y se
    cuenta.
  - Lo que se percibe sin pantalla es una cantidad: cuántas de 30 sillas están moradas.
  - El significado viene del lugar: la sala es donde ocurre lo que mide la visualización, y los colores
    son los de la página.
- **Cómo se ve en V2:** la balanza desaparece y aparece la sala con sillas y LED.

---

## 5. V2 · Primera iteración de diseño

| Campo | |
|---|---|
| **Versión / fecha** | V2 · 12/11/2026 |
| **Commit / tag** | tag `v2` (commit `d7638f2`, el del video; la conexión a la maqueta es `b7ac553`) |
| **Evidencia** | [Página de V2](https://orianacrescio.github.io/proyecto_visualizacionE2/docs/evidencia/V2/pagina/) · [Video en YouTube](https://youtu.be/et2raLcfQew) · [copia local del video](evidencia/V2/V2_sala_de_clases_leds.mp4) |

**Qué cambió respecto a V1**
- La balanza y el servomotor se reemplazan por una sala de cartón con 30 sillas. Cada silla es un cubo de
  3 × 3 cm con dos LED blancos tapados por celofán, uno amarillo (hombres) y uno morado (mujeres).
- Un Arduino Leonardo con chips 74HC595 prende los LED. La página manda por USB cuántas sillas deben quedar
  moradas, y el resto se queda en amarillo.
- `arduino.js` ahora habla con `SalaLEDs.ino` en vez del servo (el sketch de la balanza sigue en
  `arduino/Infovis/`).
- Una silla usa una sola resistencia de 330 Ω para sus dos LED, que van en polaridad opuesta: según el
  nivel de la salida del chip prende uno u otro.

**Por qué**
- Es la respuesta a R1. Con sillas, el porcentaje se puede contar y no hay que interpretar un ángulo.
- Dos colores por silla mantienen la lectura de la página (amarillo hombres, morado mujeres), así no hay que
  aprender otra leyenda.
- Cada silla vale 3,3 puntos porcentuales. Alcanza para distinguir áreas que están a 20 o más puntos de
  distancia, que es la diferencia que queremos mostrar.

**Qué se descartó**
- Sillas que suben o bajan: eran 30 actuadores, mucho más caro y difícil de armar.
- Una tira de LED direccionables (WS2812B), que simplificaba el cableado pero no tenía el efecto del
  celofán sobre la silla. Seguimos con la opción de 60 LED.
- Escanear carreras con un QR en la pizarra de la maqueta, que era parte de la idea original. Queda para
  después.

---

## 6. R2 · Revisión entre pares

- **Fecha / grupo:** 12/11/2026, Grupo 10. Nosotras revisamos al mismo grupo.
- **Qué nos dijeron:**
  - Entendieron el mensaje (proporción de mujeres por carrera y año) y leyeron la maqueta como una sala
    donde las luces cambian con lo que muestra la página.
  - Lo que funciona: el contraste de la página (achurados, colores) y las luces intercambiables, «clave
    para mostrar rápidamente las distribuciones».
  - Propusieron (1) un menú seleccionable en el celular, como tótem informativo, y (2) botones físicos con
    momentos históricos de los avances de las mujeres en educación superior.
- **Adoptamos** el 1: el teléfono pasó a elegir la selección (V3). **Descartamos** el 2 en la maqueta; en R3
  el equipo docente nos dijo que no hacía falta.
- **Cómo se ve:** el teléfono controla la sala desde V3. En V4 lo usa como lector de códigos (sección 9).
- **Feedback que dimos al Grupo 10:** sección 11.

---

## 7. V3 · Segunda iteración de diseño

| Campo | |
|---|---|
| **Versión / fecha** | V3 · 17/11/2026 |
| **Commit / tag** | tag `v3` (commit `8e280dc`, el de la evidencia; el control desde el teléfono es `0d0790f` y el cableado `381870f`) |
| **Evidencia** | [Página de V3](https://orianacrescio.github.io/proyecto_visualizacionE2/docs/evidencia/V3/pagina/) · [Video en YouTube](https://youtu.be/eLr4qQB3CxE) · [copia local del video](evidencia/V3/V3_sala_leds_pagina_conectada.mp4) |

**Qué cambió respecto a V2**
- Se puede elegir región, área o carrera desde un teléfono: la página muestra un QR, el teléfono abre la
  misma página en la red local y `servidor.py` sincroniza la selección entre los dispositivos.
- La página suma selectores de región, área y carrera, que se usan desde el teléfono o desde el computador.
- El cableado se reorganizó: 4 protoboards, cada una con un chip 74HC595, en cadena desde tres pines del
  Arduino Leonardo. Cada silla tiene su salida; el mapa real está en `arduino/SalaLEDs/README_conexiones.md`.
- Cuando no hay nada seleccionado, una silla morada recorre la sala. Así no se confunde el estado de espera
  con un dato.
- La página funciona también sin servidor (por ejemplo en GitHub Pages): oculta el QR y avisa que está en
  modo sin servidor.

**Por qué**
- El teléfono como menú sale de R2 (cambio 1). Además, quien mira la sala puede elegir sin acercarse al
  computador, y la sala queda como lo principal de la mesa.
- Con los chips en cadena, 30 sillas y 60 LED salen de solo tres pines del Arduino, y la cantidad de pines
  no crece con el número de sillas.
- La animación de espera responde a que una sala con sillas moradas al azar se leía como un porcentaje.

**Qué se descartó**
- Los botones físicos de hitos históricos (cambio 2 de R2), por ahora.
- Escanear un QR por carrera en la maqueta: el teléfono controla la selección, pero la interacción desde la
  propia maqueta queda para V4 (pizarra con código ArUco, sección 9).

---

## 8. R3 · Revisión final con el equipo docente

- **Fecha:** 17/11/2026
- **Qué se discutió:**
  - Les gustó el avance. Les contamos la idea de una pizarra con la carrera y un código ArUco en la maqueta,
    para no depender tanto del computador. Les pareció buena.
  - Preguntaron por qué morado y amarillo, y dijeron que no se entendía: sugirieron una leyenda y poner en
    algún lugar la pregunta que explica qué se ve.
  - Hablamos de mostrar el porcentaje junto a cada cambio de luces. Quedó en evaluación.
  - Sobre los hitos históricos del Grupo 10 dijeron que no hacían falta en la maqueta: ya hay mucha
    información y marearía. Quizás sí en la visualización del computador.
- **Qué decidimos para V4:** que el Play de la línea de tiempo cambie los LED, cerrar la sala con una
  pizarra con el nombre de la carrera y un código ArUco, y agregar la leyenda morado/amarillo.
- **Qué descartamos:** los hitos históricos en la maqueta.
- **Cómo se ve en V4:** sección 9.

---

## 9. V4 · La versión final

| Campo | |
|---|---|
| **Versión / fecha** | V4 · 24/11/2026 |
| **Commit / tag** | tag `v4` (commit `5e6dbda`, lector ArUco y conexión con el teléfono; la copia navegable de la página es `9d366b5`) |
| **Evidencia** | [Página de V4](https://orianacrescio.github.io/proyecto_visualizacionE2/docs/evidencia/V4/pagina/) · [Video en YouTube](https://youtu.be/y-Pe2T_EVhU) · [enlaces de todas las versiones](evidencia/V4/README.md) (sin copia local del video: pesaba demasiado para Git) |

**Qué cambió respecto a V3**
- El Play de la línea de tiempo cambia los LED año a año con la región, el área o la carrera elegida.
- La sala se cierra con una pizarra. Un lado lleva el nombre de la carrera y, por detrás, un código ArUco.
- La maqueta lleva una leyenda: morado mujeres, amarillo hombres.
- Lector ArUco en el teléfono (`pagina/lector.html`, con el detector en `servidor.py`): al enfocar el código
  de una pizarra, la carrera se elige en la página y las luces se actualizan sin hacer clic. Hay 5 carreras
  (IDs 0 a 4).
- El QR de la página ahora abre ese lector, no el menú de selección. Sin servidor, la página oculta el QR y
  avisa.

**Por qué**
- Play: en la ronda con usuarios los tres esperaban que las luces siguieran al año (U1 05:00, U2 06:00, U3
  04:15). Sin eso la sala era una foto fija, y el mensaje incluye el tiempo (1984–2025 y 2007–2026).
- Leyenda: nadie sabía qué era cada color. U1 pensó en asistencia, U2 en asientos libres y ocupados. Es la
  misma duda que tuvo el equipo docente en R3. Mantuvimos los colores porque son los de la página desde V2.
- Pizarra: sin ella la sala no decía qué mostraba (U1 05:30, U2 07:30, U3 06:00).
- ArUco: U3 preguntó cómo cambiar algo desde la maqueta sin mirar una pantalla (03:30). Con el código detrás
  del nombre, lo que se lee en la pizarra es lo que la cámara elige.
- Restricción técnica: el navegador solo da acceso a la cámara con HTTPS, por eso el servidor local usa
  certificados de `mkcert` (ver README).

**Qué se descartó**
- ArUco para elegir el año, como dijimos en R3. En V4 el código identifica la carrera y el año se mueve
  desde la página.
- Hitos históricos en la maqueta (R3).
- Elegir región o área con ArUco: solo hay 5 carreras. Regiones y áreas se siguen eligiendo en pantalla.

**Balance del recorrido**
- Qué mejoró desde V1: pasamos de una balanza cuyo ángulo nadie podía leer a una sala donde el porcentaje
  se cuenta, sigue el tiempo con el Play, dice qué muestra y se maneja con un objeto.
- Qué no cambiamos: el sonido sigue solo en la página y los tres usuarios necesitaron la nota para
  entenderlo. Tampoco tocamos la silla morada que recorre la sala en espera (`SalaLEDs.ino` es el de V3), y
  U1 la leyó como una barra de carga.
- Límites: V4 no se probó con usuarios (la única ronda fue sobre V3), el año no se elige con la mano y el
  teléfono necesita `servidor.py` en la misma red Wi‑Fi.

---

## 10. Evaluación con usuarios

| Ronda | Fecha | Versión | Participantes | Registro |
|---|---|---|---|---|
| 1 | 17 al 19/11/2026 | V3 | U1 Pablo Huidobro, U2 Carolina Pérez, U3 Alonso García | [ronda_1.md](evaluacion_usuarios/ronda_1.md) |

**Ronda 1 (V3).** Thinking aloud de unos 10 minutos con la sala y la página, sin explicar nada. Hallazgos:
- **Color:** sin leyenda en la maqueta confundieron el morado y el amarillo con asistencia o con asientos
  libres y ocupados (U1 01:00 a 02:30, U2 00:45 a 03:40). Dedujeron el género recién al mirar la web o al
  filtrar un área muy feminizada.
- **Contexto:** la sala abierta y sin título depende de la pantalla para saber qué carrera o año muestra (U1
  05:30, U2 07:30, U3 06:00).
- **Interacción:** al apretar Play el año avanza en pantalla pero los LED quedan quietos (U1 05:00, U2 05:20,
  U3 04:15). U3 buscó un control físico en la maqueta (03:30) y U1 no se atrevió a tocar las sillas (04:30).
- **Sonido:** lo tomaron por adorno o efecto de la interfaz hasta leer la nota (U1 04:00, U2 06:45). U3 notó
  el cambio proporcional de tono solo al barrer la serie rápido (05:00).
- **Lo que funcionó:** leer la proporción en bloque sobre las 30 sillas («tres cuartos de la sala», U2; 6/30 =
  20 %, U3) y la sincronización inmediata entre el teléfono, vía QR, y los LED (U3 02:00 a 02:40).

**Efecto (V3 → V4):** la leyenda y la pizarra con el nombre de la carrera vienen de R3 y de la confusión de
colores y la falta de contexto de U1 a U3. El Play conectado a los LED responde a que la expectativa se
rompía al animar la línea de tiempo. El código ArUco en la pizarra responde a la búsqueda de un control
físico en la maqueta. No incorporamos un rediseño del sonido ni cambiamos la animación de espera;
el detalle está en `ronda_1.md`.

---|---|---|---|---|
| 1 | 17 al 20/11/2026 | V3 | 3: Pablo Huidobro (universitario, otra carrera), Carolina Pérez (carrera humanista), Alonso García (ingeniería) | [ronda_1.md](evaluacion_usuarios/ronda_1.md) |

**Ronda 1 (V3).** Thinking aloud de unos 10 minutos con la sala y la página, sin explicar nada. Hallazgos:
- **Color:** nadie lo entendió sin leyenda. «¿Morado es… más gente?» (U1, 02:30), «¿El amarillo son puestos
  vacíos y el morado ocupados?» (U2, 00:45).
- **Contexto:** U1 pensó que era la asistencia (01:00). U2: «Si miro solo la maqueta no tengo idea de qué
  carrera ni qué año está mostrando» (07:30).
- **Interacción:** los tres esperaban que el Play moviera las luces. U1 no se atrevió a tocar las sillas
  («parece frágil», 04:30) y U3 buscó cómo cambiar el año desde la maqueta (03:30).
- **Sonido:** ninguno lo entendió sin la nota de la página. U3 dedujo que el tono sube con más mujeres
  recién al barrer los años rápido (05:00).
- **Lo que funcionó:** la sala se leyó como sala de clases en segundos y la cantidad se estimó bien: «tres
  cuartos de la sala» (U2, 04:30), 6 de 30 igual a 20 % (U3, 02:40).

**Efecto (V3 → V4):** la leyenda, la pizarra con el nombre y el Play conectado a los LED vienen de esta
ronda y de R3, que lo pidió antes. El código ArUco viene de U3 y de R3. No incorporamos un rediseño del
sonido ni cambiamos la animación de espera: priorizamos la legibilidad de la sala y la interacción con el
tiempo. El detalle está en `ronda_1.md`.

---

## 11. Feedback al otro grupo (R2)

**El proyecto evaluado:** Grupo 10. Su prototipo mide el salto de una persona con el celular sujeto a una
tobillera y compara la altura y la velocidad con las que saltaría en otros planetas. Lo probamos el
12/11/2026: se entra escaneando un QR con el teléfono, se conecta el sensor, se elige «saltar» y el
resultado aparece en el computador.

**El feedback que dimos:**
- Conservar la interacción del salto: vivirlo en el cuerpo y ver los saltos propios hace el mensaje más
  memorable, y entrega el dato de una persona concreta en vez de un promedio.
- Cambiar el botón «saltar»: hay que apretarlo y el análisis empieza a los 3 segundos, así que se aprieta
  muy rápido, mirando el aparato del tobillo, y se cometen errores simples. Propusimos detectar el salto
  automáticamente.
- Se pierde poder ver la altura en el celular y comparar con otros planetas sin pasar al computador, y no
  se pueden ver todos los planetas a la vez con nuestro salto como referencia.

**Lo que nos llevamos para nuestro proyecto:**
- Error reconocido: su botón «saltar» obligaba a mirar el aparato y fallaba la sincronización. En el nuestro
  pasaba algo parecido: depender solo del computador desconectaba a la persona de la maqueta.
- Idea adaptada: el teléfono, con QR, como interfaz portátil junto al objeto físico. El Grupo 10 nos lo
  propuso en R2 y lo implementamos en V3.
- Decisión confirmada: que el objeto sea una unidad fácil de dimensionar (30 sillas, una por estudiante)
  hace que la brecha se entienda sin leer un gráfico.

---

## 12. Comentarios finales

Empezamos con una balanza cuyo ángulo nadie podía leer y terminamos en una sala de 30 sillas que se cuenta.
Esa fisicalización deja ver de un golpe de vista la segregación por área, con Educación y Salud llenas de
morado y Tecnología y TIC casi vacías de él, algo que el promedio nacional de 53,3 % esconde.

La parte digital está en GitHub Pages y el código en el repositorio, con tags `v1` a `v4`. La página
publicada es estática: la sincronización con el teléfono y el lector ArUco necesitan `servidor.py` en el
computador (ver README). Los videos de las cuatro versiones están en YouTube y V1 a V3 tienen además copia
local.
