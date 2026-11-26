# Por dentro

## Empezar

### Lo que hace falta

`pasmo` y `z80dasm` para ensamblar y desensamblar, y Python 3 para las
herramientas. No hay más dependencias.

El cartucho no se distribuye con este repositorio: hace falta tu propia copia,
con el nombre `monkey.rom` en la raíz del proyecto. Son 16384 bytes exactos
con este sha256:

    fdf62cfa6db239fcaa3614b56263dd58e8797b206663e491588c062220b16b01

Con otro volcado el listado no reensamblará. `make comprueba` lo dice en una
línea.

### Las órdenes

```sh
make          # traza, genera el listado y lo comprueba todo
make verify   # ensambla el listado y compara el sha256 con el cartucho
make sanity   # lo que el reensamblado no puede cazar
make test     # los 18 tests del listado, que no necesitan el cartucho
make web      # las imágenes y estas páginas
```

`make` encadena las cuatro primeras. Si todo va bien, la última línea que
importa es esta:

```
  ensamblado : 16384 bytes  fdf62cfa...20b16b01
  original   : 16384 bytes  fdf62cfa...20b16b01
OK: reproducible byte a byte
```

### Qué hay en cada carpeta

| | |
|---|---|
| `src/monkey.asm` | el listado comentado, generado; no se edita a mano |
| `src/monkey.notes` | las anotaciones: etiquetas, comentarios, cabeceras y rangos de datos, ancladas a direcciones |
| `src/monkey.entries` | los puntos de entrada que el trazado no puede deducir, cada uno con su justificación |
| `src/monkey.nocode` | las zonas que el trazador no debe leer como código |
| `tools/` | el trazador, el generador del listado, las comprobaciones y las herramientas de dibujo |
| `tests/` | 18 tests sobre el listado y las notas |
| `docs/` | esta web |
| `work/` | lo que `make` genera por el camino |

### Cómo se lee el listado

Cada rutina lleva su nombre en mayúsculas y un comentario que dice qué hace y
qué recibe. Los bloques de datos van etiquetados como `DATA_<uso>`, con la
anchura de su estructura, y cada uno tiene una explicación de qué es y de cómo
se sabe. Las direcciones son las reales del cartucho en la página 1:
0x4000-0x7FFF.

Si quieres cambiar algo, tócalo en `src/monkey.notes` y vuelve a hacer
`make`: el listado se regenera y las comprobaciones dicen si sigue en pie.

### Cómo se ha hecho

El trazador (`tools/z80trace.py`) sigue el flujo desde el punto de entrada de
la cabecera y desde lo que se declara en `monkey.entries`: la interrupción y
los destinos de los dos despachadores, que saltan por tabla. Lo que no es
código queda como hueco, y cada hueco se cierra buscando la instrucción que
lo lee (`tools/quien_apunta.py`, `tools/refs.py`) y comprobando el formato
que dice el código que lo consume: los dos bloques RLE se descomprimen y
cierran clavados en el byte que toca, y las listas de tiles se recorren hasta
su 0xFF.

Lo que no se puede leer se mide. `tools/graficos.py` monta la memoria de
vídeo repitiendo las copias de INIT y el resultado coincide sprite a sprite
con un volcado del emulador; el generador de ecuaciones se ha muestreado en
el emulador seiscientas veces para comprobar lo que dice el código sobre él.

### Reproducibilidad

- el ensamblado devuelve el sha256 del cartucho
- ningún rango declarado como datos sale como código en el trazado
- ningún punto de entrada cae dentro de un rango de datos
- los 16384 bytes están asignados: 8962 de código, 7422 de datos, 0 sin
  identificar

## El cartucho

### La cabecera y la máquina

Los 16384 bytes empiezan por `AB`: la BIOS los reconoce como cartucho, los
mapea en la página 1 (0x4000-0x7FFF) y, cuando acaba de arrancar la máquina,
llama al punto de entrada de la cabecera, **0x40AF**. STATEMENT, DEVICE y
TEXT van a cero. Los cinco talones de ocho bytes que siguen a la cabecera
(`pop hl / ld (0),hl / ret`) no los usa nadie: son el relleno de los ganchos
que la cabecera deja vacíos.

INIT (0x40AF) deshabilita interrupciones, escribe `jp 0x4038` en el gancho
H.KEYI (0xFD9A), pone la pila en 0xE400, carga la memoria de vídeo, borra la
RAM del juego, habilita las interrupciones y se queda en un `jr $` de dos
bytes (0x419B). A partir de ahí **todo el juego corre dentro de la
interrupción**, un paso por fotograma. 0xE005 es el candado: si un paso
tarda más de un fotograma, la interrupción siguiente toca la música, vuelca
los sprites y se va.

### La memoria de vídeo

SCREEN 2 con sprites de 16×16 (0x488C: R0=02, R1=A2, R2=0E, R3=7F, R4=07,
R5=76, R6=03, R7=E1).

| VRAM | qué hay |
|---|---|
| 0x0000 | los colores de los tiles, tres tercios iguales |
| 0x1800 | los patrones de los 64 sprites |
| 0x2000 | los patrones de los tiles, tres tercios iguales |
| 0x3800 | la tabla de nombres |
| 0x3B00 | los atributos de sprites |

Los tiles 0x00-0xB7 vienen comprimidos: los patrones en 0x5156 (0x515 bytes)
y los colores en 0x566B (84 bytes), los dos con el mismo RLE (0x6C84: 0 fin;
n < 0x80 repite n veces el byte siguiente; n ≥ 0x80 copia n & 0x7F bytes tal
cual). Descomprimidos dan 1472 bytes cada uno, exactamente 184 tiles, y los
dos bloques cierran donde empieza el siguiente. Los tiles 0xB8-0xC3 los carga
después 0x4728 desde 0x5EFF: son las piezas de las cifras grandes de la
ecuación que no cabían en el primer bloque, y comparten número con el rótulo
del título, que se dibuja en los tiles 0xB8-0xFF fila de pixels a fila de
pixels (0x4C77).

![Los tiles](../imagenes/tiles.png)

De los tiles: 0x00 vacío, 0x01-0x04 el canto de las tarjetas, 0x05-0x08 las
cuatro barras de plataforma (una por color), 0x09-0x0C la flecha roja,
0x0D-0x14 las caras del mono del panel (normal y llorando), 0x15 la flor,
0x16-0x2F el KONAMI grande, 0x30-0x5B cifras, ©, letras y guión en ASCII,
0x5C-0x5F "key" y "with" en letra pequeña, 0x60 azul, 0x61-0x7A las
tarjetas con sus cifras, 0x7B-0xB7 las cifras y signos grandes.

### Los sprites

INIT copia a 0x1800 los seis primeros sprites de 0x56BF, y luego los 22 del
mismo bloque **otra vez** a partir de 0x18C0, porque COPIA_A_VRAM deja HL como
estaba (0x40CF). Así el sprite n de la VRAM, para n de 6 a 27, es el n − 6 del
cartucho: por eso el mono está en los patrones 0x00 y 0x18, y el cangrejo en
0x30. Los mismos 22 se espejan bit a bit (0x4107) y van a 0x1CC0: el espejo
del sprite k es el patrón 0x98 + 4k. Aparte, 0x597F (500, 100, plátano y
uvas) a 0x1B80, 0x59FF (el mono andando hacia la izquierda, dibujado aparte)
a 0x1C00 y 0x5ABF (la cara grande, la manzana y la tarjeta) a 0x1F80.

![Los sprites](../imagenes/sprites.png)

Cada personaje son dos sprites superpuestos: el cuerpo de un color y los
detalles de otro (el mono azul y blanco, el cangrejo rojo y amarillo, el
profesor rojo oscuro y blanco). Y el juego cambia bloques enteros según lo
que lleve el mono: 0x6044 apunta tres juegos —normal, con la fruta en la
cabeza (0x5B3F) y con la tarjeta en alto (0x5BFF)—, y 0x5F80 carga el que
pida 0xE10E en 0x1800 y 0x1C00. Los globos (0x5E3F) pisan el 500 en 0x1B80
mientras la ecuación sube, y la cara grande de 0x5E7F pisa el mono en 0x1800
al entregar la respuesta.

La tabla de sprites vive en 0xE0B0 (24 × 4 bytes) y 0x46BA la vuelca cada
fotograma **empezando por uno distinto cada vez** (0xE1B2 baja de 23 a 0):
así el límite de cuatro sprites por línea del TMS9918 va rotando y ninguno
desaparece siempre.

### El mapa de la RAM

Todo en 0xE000-0xE3FF, borrado por INIT. Lo importante:

| | |
|---|---|
| 0xE000 | el estado del juego, índice de la tabla de 0x4226 |
| 0xE002 | opciones: bit 4 teclado, bit 5 dos jugadores, bit 6 partida en marcha, bit 7 el jugador |
| 0xE008/9 | los mandos, antes y ahora, en formato de joystick |
| 0xE010 | los tres canales de sonido, 10 bytes cada uno |
| 0xE040 | el récord; 0xE043 y 0xE046 los puntos de cada jugador (BCD, 6 cifras) |
| 0xE050 | el jugador en juego: vidas, fase, vida extra, ecuación nueva, resueltas, tiempo, fallos, símbolos; 0xE080 la copia del otro |
| 0xE0B0 | la tabla de sprites: 0-1 el mono, 2-7 los cangrejos, 8-9 el profesor, 10-17 las frutas, 18 la tarjeta |
| 0xE108 | los cuatro actores, 8 bytes cada uno, que el código lee desde su sprite como IX+0x58 |
| 0xE140 | la semilla del azar |
| 0xE142 | el resultado de la ecuación; 0xE144 la ecuación en símbolos |
| 0xE15A | las diez tarjetas de la fase (Y, X) |
| 0xE1AF | la tarjeta que lleva el mono (0xFF ninguna) |
| 0xE1B5 / 0xE1C1 | la ecuación de cada jugador; 0xE1CD/E la cifra escondida |
| 0xE1E4 / 0xE20E | las tarjetas de cada jugador: estado y cifra |
| 0xE24C | el estado de cada globo |
| 0xE260 | las ocho frutas: estado y contador |
| 0xE270, 0xE276 | las banderas de la respuesta y del profesor |

### De qué está hecho

| | bytes |
|---|---|
| código | 8.962 |
| datos | 7.422 |
| sin identificar | 0 |

De los datos: 1.472 + 84 de tiles comprimidos (0x5156, 0x566B), 2.688 de
sprites (0x56BF-0x5F5F), 504 del rótulo del título (0x4CD0), 1.044 de sonido
(0x7A71-0x7E85), 287 de relleno a 0xFF al final, y el resto tablas y listas:
las posiciones de las tarjetas por fase (0x50AE, 21 bytes por fase), las
plataformas (0x6705), las frutas (0x6806, 32 bytes por fase), las flores
(0x6B42), los guiones de ecuación (0x712B), los símbolos (0x7207), los textos
de todos los rótulos y las tablas de los dos despachadores.

Hay cinco trozos de código a los que no salta nadie, sembrados en el trazado
para que salgan como lo que son: `push iy / ret` en 0x4072, un `ld a,0F0h`
en 0x4917 que nadie usa, un pintador de plataformas por lista (0x664F,
0x6624, 0x65F8) que 0x6685 dejó sin trabajo, la entrada de RLE_A_VRAM que lee
la dirección delante de los datos (0x6C80) y nueve bytes en 0x755C que caen
en 0x7565.

## El código

Cómo está montado el programa, con las direcciones. Los nombres son los del
listado.

### La interrupción es el programa

`INTERRUPCION` (0x4038), en cada fotograma:

1. reconoce la interrupción del VDP leyendo su estado;
2. `SUENA` (0x796F), siempre;
3. `VUELCA_SPRITES` (0x46BA), siempre;
4. si 0xE005 está a cero, lo pone, habilita interrupciones y da un paso:
   `LEE_MANDOS` (0x41A7) a partir del estado 7 y `PASO_DEL_JUEGO` (0x4209);
5. recupera todo y vuelve con `reti`.

`PASO_DEL_JUEGO` cuenta el reloj (0xE003), hace parpadear el 1UP en la
partida, mira las teclas 1-5 fuera de ella (`TECLAS_1_A_5`, 0x4678) y
despacha el estado 0xE000.

### El despachador

`DESPACHA` (0x419D) es el `call` seguido de tabla: `add a,a / pop hl / call
HL_MAS_A / ld e,(hl) / inc hl / ld d,(hl) / ex de,hl / jp (hl)`. La dirección
de retorno **es** la tabla de palabras, así que nunca vuelve al `call`. Lo
usan dos sitios: 0x4223 con la tabla de 20 estados de 0x4226, y 0x602B con la
de 11 estados de actor de 0x602E.

### Los veinte estados

| | | |
|---|---|---|
| 0 | `ESTADO_0_TITULO` | pantalla apagada, sprites y nombres a cero, música 0xA1 (que es silencio) |
| 2 | `ESTADO_2_LOGO` | el KONAMI sube una fila cada dos fotogramas (0x6C42) |
| 3, 4 | espera y `ESTADO_4_TITULO` | el rótulo, fila de pixels a fila de pixels (0x4C77) |
| 5 | `ESTADO_5_MENU` | 256 fotogramas de menú |
| 6 | `ESTADO_6_DEMO_MONTA` | cortinilla, marcador y la ecuación 3 + ? = 5 |
| 1 | `ESTADO_1_GLOBOS` | los globos suben (0x713D); es el mismo estado para la demo y la partida |
| 7 | `ESTADO_7_DEMO` | la demo, con los mandos del guión de 0x4B78 |
| 18 | `ESTADO_18_OPCION` | la opción elegida parpadea 0x60 fotogramas |
| 8 | `LEVEL_SELECT` | arranca la partida la primera vez, y las teclas 1-5 |
| 9 | `ESTADO_9_PLAYER_N` | gasta la vida, y PLAYER n / LEVEL n durante 0x65 fotogramas |
| 10 | `ESTADO_10_MONTA_FASE` | tarjetas, ecuación nueva si toca, cifras barajadas, globos |
| 11 | `ESTADO_11_READY` | globos, y READY con cuenta atrás de 15 segundos o hasta un botón |
| 12 | `ESTADO_12_PARTIDA` | la partida |
| 13 | `ESTADO_13_VIDA_O_RESUELTA` | vida perdida o ecuación resuelta; GAME OVER sin vidas |
| 14, 15 | cambio de jugador y decidir | |
| 16 | `ESTADO_16_FASE_SUPERADA` | fase + 1 y de vuelta al LEVEL SELECT |
| 17, 19 | esperas | a que calle el sonido; 0x80 fotogramas |

Los estados encadenan por `SIGUIENTE_ESTADO` (0x4661): la mayoría acaba con
un `inc (hl)` sobre 0xE000. Y una trampa: `ESTADO_9_PLAYER_N` **gasta una
vida** cada vez que entra, así que quien va a él sin haber muerto (la
ecuación resuelta, 0x6E4A; la fase superada, 0x45C1) le suma una antes.

### Los actores

`MONO_Y_CANGREJOS` (0x4822) pasa los mandos a 0xE10B, repinta las tarjetas
cada ocho fotogramas, mira la colisión (0x69B0) y llama a `ACTOR_PASO`
(0x5F5F) con B = 1 (el mono) y de 2 a 4 (los cangrejos), estos entre una y
cuatro veces por fotograma según la fase.

`ACTOR_PASO` deja en IX los dos sprites del actor (0xE0B0 + 8(B−1)) y lee su
registro en IX+0x58..0x5F: sentido, fase de la animación, tipo, estado,
temporizador, carga. Antes del estado, las frutas: `ACTOR_TOCA_FRUTA`
(0x6A4F) devuelve carry, D y E si alguna está a menos de 0x16 pixels, y con
eso el actor la coge (saltando), se muere o pierde la vida (si va por el
aire). Luego los once estados de 0x602E:

| | | |
|---|---|---|
| 0 | `ACTOR_ESCONDIDO` | espera y aparece arriba en el centro |
| 1 | `ACTOR_PARADO` | disparo salta, dirección anda |
| 2 | `ACTOR_ANDA` | un pixel, la animación, el suelo y los bordes |
| 3 | `ACTOR_SALTANDO` | la tabla de 0x6423; en lo alto, la tarjeta; tocando al profesor, la entrega |
| 4 | `ACTOR_SUBE_HUECO` | trepa por un hueco de la plataforma de arriba |
| 5 | `ACTOR_SE_HUNDE` | baja despacio con la tarjeta recién cogida |
| 6 | `ACTOR_CAE_ESTADO` | cuatro pixels por fotograma hasta el suelo |
| 7 | `ACTOR_SE_DESCUELGA` | el cangrejo cruza la plataforma de arriba |
| 8 | `ACTOR_TIRA_FRUTA` | la fruta sale volando |
| 9 | `CANGREJO_MUERE` | el 500 y a esconderse |
| 10 | `ACTOR_LE_DA_LA_FRUTA` | susto y vida perdida |

Las plataformas de la fase son la única geometría: `HAY_SUELO` (0x6924)
recorre la lista de (Y, X, ancho) de 0x66F5 buscando una a Y + 0x10 que
cubra la X, y `HAY_PLATAFORMA_ARRIBA` (0x696B) hace lo mismo hacia arriba.
No hay mapa de colisiones: se consulta la tabla.

### Las tarjetas y la respuesta

`PINTA_TARJETAS` (0x4EC8) recorre las diez de 0xE15A y repinta las que llevan
el bit 7: las 3 − c filas de abajo de un bloque de 3×2 (en blanco o con la
cifra, alternando) y debajo el canto. La posición del canto sale de que
`PINTA_BLOQUE` (0x6906) devuelve D avanzado tantas filas como pintó; el
8c + Y que calcula 0x4F42 se queda en A y no lo usa nadie.

`RESPONDE` (0x7708) arranca el parpadeo, `TARJETA_COMPARA` (0x7796) decide, y
la tarjeta de la respuesta es el sprite 18 gobernado por los bits de 0xE270
(`TARJETA_PASO`, 0x7834): 4 espera a que la tarjeta se cierre, 3 cae, 1 va en
la cabeza del mono, 0 sube sola. El profesor (`PROFESOR`, 0x7473) mira los
mismos bits.

### La ecuación

`GENERA_ECUACION` (0x6F96) escribe símbolos en 0xE144 siguiendo el guión del
nivel (0x7117) con la aritmética en BCD de 0x6E6E-0x6EDB: suma, resta,
producto por sumas repetidas y la división al revés (D × E ÷ D = E).
`ELIGE_INCOGNITA` (0x7253) tapa una cifra, `MONTA_GLOBOS` (0x7297) prepara un
globo de dos sprites por símbolo, fuera de la pantalla por abajo, y
`GLOBOS_SUBEN` (0x713D) los suelta al azar de uno en uno; `GLOBO_LLEGA`
(0x71BF) pinta el símbolo en 2×2 donde llega cada uno.

`AZAR` (0x6F0D) mezcla la semilla de 0xE140 con el registro R y con una
palabra de la ROM del sistema (0x0000-0x3FFF), y remezcla con `daa`: los
nibbles salen entre 0 y 9, que es lo que la aritmética BCD necesita.

### El sonido

`SONIDO` (0x78DF) arranca el sonido A si hay partida (`SONIDO_YA`, sin
mirarlo). Del 1 al 0x10 son efectos de un canal (el C); del 0x91 al 0x9B
músicas de dos canales, y desde 0x9D de tres. La tabla de 0x7A7B da la pista
del primer canal y las palabras siguientes las de los demás, por eso los
números de música van de dos en dos. La prioridad es por número: si el canal
suena algo igual o mayor, nada, salvo el 2, que siempre entra. `SUENA`
(0x796F) es el reproductor: por canal, un contador de nota, la pista, octava,
volumen y una envolvente de tres pasos abajo al arrancar la nota y dos al
acabar. Los efectos son parejas volumen/periodo; la música, notas de un
nibble con la duración en el otro sobre la tabla de periodos de 0x7A71.

### Lo que se pinta

`VPOKE` (0x4082) y `RELLENA_VRAM` (0x48AA) son la base; `PINTA_LISTA_TILES`
(0x48E9) recorre listas de dirección + tiles con 0xFE para cambiar de sitio y
0xFF de fin, y con eso están escritos todos los rótulos. `PINTA_BLOQUE`
(0x6906) pinta B×C tiles en pixels, `PINTA_RECUADRO` (0x66BB) rellena
rectángulos, `PIXELS_A_VRAM` (0x6605) convierte (Y, X) en dirección de
nombres. `RLE_A_VRAM` (0x6C84) descomprime los tiles, `ESPEJA_SPRITES`
(0x4107) da la vuelta a 22 sprites bit a bit, y `TITULO_UNA_FILA` (0x4C77)
pinta el rótulo del título una fila de pixels cada ocho fotogramas.

## Código compartido con otros cartuchos de Konami

Este desensamblado se ha comparado, instrucción por instrucción, con
todos los demás de Konami de la serie. Cuenta un bloque cuando las
mismas instrucciones, al menos seis desde una etiqueta hasta su `ret`
o su salto sin condición, están en los dos cartuchos; las direcciones
no se miran, porque cambian de un cartucho a otro. De los otros 57,
**31** tienen al menos un bloque en común con este; estos son los
que más comparten:

| Cartucho | Bloques | Instrucciones | Por ejemplo (aquí = allí) |
|---|---:|---:|---|
| [Athletic Land](https://antxiko.github.io/AthleticLand-disassembly/es/) | 17 | 255 | `SUENA_PASO` (0x798B) |
| [Cabbage Patch Kids](https://antxiko.github.io/CabbagePatchKids-disassembly/es/) | 10 | 115 | `PINTA_BYTES_BCD` (0x4A4F) = `PINTA_BCD` |
| [Antarctic Adventure](https://antxiko.github.io/AntarcticAdventure-disassembly/es/) | 9 | 184 | `MUSICA_EVENTO` (0x7A10) = `VOLUMEN_MIRA_FD` |
| [Super Cobra](https://antxiko.github.io/SuperCobra-disassembly/es/) | 9 | 136 | `MUSICA_EVENTO` (0x7A10) |
| [Konami’s Billiards](https://antxiko.github.io/KonamisBilliards-disassembly/es/) | 6 | 105 | `SUENA_PASO` (0x798B) = `paso_de_un_canal` |
| [Circus Charlie](https://antxiko.github.io/CircusCharlie-disassembly/es/) | 6 | 49 | `PINTA_TILES_SEGUIDOS` (0x6C71) = `pinta_franja_correlativa` |
| [Magical Tree](https://antxiko.github.io/MagicalTree-disassembly/es/) | 5 | 53 | `PINTA_BYTES_BCD` (0x4A4F) = `imprime_bcd` |

La matriz entera, los 58 cartuchos entre sí, está en
[Las rutinas](https://antxiko.github.io/MSX-disassembly-database/es/LAS-RUTINAS.html) de la base de datos de la
serie, con el método y el programa que la mide.
