# Lo que el cartucho dibuja

Cada una de estas imágenes es una rutina del cartucho repetida fuera de él: los tiles se cargan como los carga la ROM y luego se llama a lo que los pinta, con sus mismos punteros y sus mismas direcciones de vídeo. Debajo de cada pie está la dirección de la rutina que la dibuja.

![0x4C77 — el título, pintado fila de pixels a fila de pixels en los tiles 0xB8-0xFF desde el dibujo de 0x4CD0, con las tres bandas de color de 0x4C5F; el KONAMI de 0x6C42 y el menú de 0x6B99](../imagenes/titulo.png)

*0x4C77 — el título, pintado fila de pixels a fila de pixels en los tiles 0xB8-0xFF desde el dibujo de 0x4CD0, con las tres bandas de color de 0x4C5F; el KONAMI de 0x6C42 y el menú de 0x6B99*

![0x7595 — el LEVEL SELECT: PLAYER n, y las cinco líneas de 0x75D0, cada una con su tecla. Sale al empezar y tras cada fase superada](../imagenes/level_select.png)

*0x7595 — el LEVEL SELECT: PLAYER n, y las cinco líneas de 0x75D0, cada una con su tecla. Sale al empezar y tras cada fase superada*

![0x49B4 — la fase 1: las plataformas de 0x6705, las diez tarjetas de 0x50AE metidas (solo el canto), las frutas de 0x6806, las flores de 0x6B42 y el panel; arriba, la ecuación de la demo en los símbolos de 0x7207](../imagenes/fase_1.png)

*0x49B4 — la fase 1: las plataformas de 0x6705, las diez tarjetas de 0x50AE metidas (solo el canto), las frutas de 0x6806, las flores de 0x6B42 y el panel; arriba, la ecuación de la demo en los símbolos de 0x7207*

![0x6685 — la fase 3, con la barra verde: el tile de plataforma es 0x05 + (fase / 2) & 3, cuatro colores que se turnan](../imagenes/fase_3.png)

*0x6685 — la fase 3, con la barra verde: el tile de plataforma es 0x05 + (fase / 2) & 3, cuatro colores que se turnan*

![0x6685 — la fase 6, azul. Las ocho fases se indexan con (fase − 1) & 7 y se repiten; lo que cambia después es la velocidad de los cangrejos](../imagenes/fase_6.png)

*0x6685 — la fase 6, azul. Las ocho fases se indexan con (fase − 1) & 7 y se repiten; lo que cambia después es la velocidad de los cangrejos*

![0x6685 — la fase 8, amarilla, la última distinta](../imagenes/fase_8.png)

*0x6685 — la fase 8, amarilla, la última distinta*

![0x5040 — los diez bloques de 3x2 de las tarjetas con su cifra, y debajo una metida (solo el canto de 0x5082), una abierta con el canto debajo, y una a medio bajar](../imagenes/tarjetas.png)

*0x5040 — los diez bloques de 3x2 de las tarjetas con su cifra, y debajo una metida (solo el canto de 0x5082), una abierta con el canto debajo, y una a medio bajar*

![0x7207 — los diecinueve símbolos de la ecuación en bloques de 2x2: las cifras, más, menos, por, dividir, igual, un hueco, los paréntesis y el interrogante](../imagenes/simbolos.png)

*0x7207 — los diecinueve símbolos de la ecuación en bloques de 2x2: las cifras, más, menos, por, dividir, igual, un hueco, los paréntesis y el interrogante*

![0x5156 — los tiles descomprimidos por RLE en el primer tercio, más los doce de 0x5EFF en 0xB8-0xC3](../imagenes/tiles.png)

*0x5156 — los tiles descomprimidos por RLE en el primer tercio, más los doce de 0x5EFF en 0xB8-0xC3*

![0x40C3 — los 64 sprites tal como los deja INIT: los 22 de 0x56BF dos veces, sus espejos desde el 38, el mono hacia la izquierda en 32-37 y la cara, la manzana y la tarjeta en 60-63](../imagenes/sprites.png)

*0x40C3 — los 64 sprites tal como los deja INIT: los 22 de 0x56BF dos veces, sus espejos desde el 38, el mono hacia la izquierda en 32-37 y la cara, la manzana y la tarjeta en 60-63*
