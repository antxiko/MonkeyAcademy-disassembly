#!/usr/bin/env python3
"""EL CONTENIDO de la web de este juego: lo unico que es de este juego.

jekyll.py y make_web.py son la maquinaria y no llevan dentro el nombre de
ningun juego: lo leen de aqui.
"""

NOMBRE = 'Monkey Academy'
EDITOR = ''
ANIO = 1984
REPOSITORIO = 'https://github.com/antxiko/MonkeyAcademy-disassembly'

CODIGO = 8962
DATOS = 7422
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'
FASES = 8
NIVELES = 5

PIE_LEGAL = {'es': '<em>Monkey Academy</em> lo publico Konami en 1984 para MSX; su numero de catalogo es RC-702. El cartucho firma tres veces, y las tres en tiles corrientes: el <b>KONAMI</b> que sube al arrancar, el <b>©Konami 1984</b> bajo el titulo y el del pie del marcador. No hay creditos ni iniciales en ninguna parte del binario. Todos los derechos sobre el juego siguen siendo de sus titulares. Este trabajo es de preservacion, estudio y documentacion.', 'en': '<em>Monkey Academy</em> was published by Konami in 1984 for the MSX; its catalogue number is RC-702. The cartridge signs itself three times, all in plain tiles: the <b>KONAMI</b> that rises at boot, the <b>©Konami 1984</b> under the title and the one at the foot of the scoreboard. There are no credits and no initials anywhere in the binary. All rights in the game remain with their holders. This is preservation, study and documentation work.'}

PORTADA = {
    'es': dict(
        titulo='Monkey Academy (1984) — desensamblado comentado',
        claim='Un cartucho de 16 KB de 1984, desmontado byte a byte. El juego entero corre dentro de la interrupción, los cinco niveles son cinco guiones de tres a cinco bytes, la cifra que se tapa depende de la que se ve, y las frutas se tiran unos a otros.',
        ficha=['Konami · <b>1984</b>', 'Cartucho <b>RC-702</b>, 16 KB', 'MSX1 · <b>página 1</b>', 'Volcado <b>fdf62cfa…</b>'],
        h_num='El juego en cifras',
        cifras=[('100 %', 'del binario explicado'), ('8', 'fases distintas, que se repiten'), ('5', 'niveles: cinco guiones'), ('8.962', 'bytes de código'), ('7.422', 'bytes de datos'), ('0', 'bytes sin identificar')],
        pie_leg='Esto es trabajo de documentación y preservación sobre un juego de 1984: el código y los gráficos siguen siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.',
        aviso='<b>Aquí no hay ni una captura de pantalla.</b> Todas las imágenes están dibujadas repitiendo lo que hace el cartucho: se reconstruye la memoria de vídeo con sus mismas copias y luego se repiten las llamadas que pintan cada cosa. Lo demás —el listado y las cifras— sale del binario y se reproduce con <code>make</code>.',
    ),
    'en': dict(
        titulo='Monkey Academy (1984) — a commented disassembly',
        claim='A 16 KB cartridge from 1984, taken apart byte by byte. The whole game runs inside the interrupt, the five levels are five scripts of three to five bytes, the digit that gets hidden depends on the one you can see, and the fruit gets thrown back and forth.',
        ficha=['Konami · <b>1984</b>', 'An <b>RC-702</b> 16 KB cartridge', 'MSX1 · <b>page 1</b>', 'Dump <b>fdf62cfa…</b>'],
        h_num='The game in numbers',
        cifras=[('100%', 'of the binary explained'), ('8', 'distinct stages, repeating'), ('5', 'levels: five scripts'), ('8,962', 'bytes of code'), ('7,422', 'bytes of data'), ('0', 'bytes unidentified')],
        pie_leg='This is documentation and preservation work on a 1984 game: the code and artwork still belong to their authors and to Konami, and the cartridge image is not distributed.',
        aviso='<b>There is not one screenshot here.</b> Every picture is drawn by repeating what the cartridge does: video memory is rebuilt with its own copies and then the calls that paint each thing are replayed. Everything else —the listing and the numbers— comes from the binary and is reproducible with <code>make</code>.',
    ),
}

PAGINAS = [
    [('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega'),
     ('THE-PICTURES.html', 'LAS-IMAGENES.html', 'What the cartridge draws', 'Lo que el cartucho dibuja',
      'every picture drawn from the ROM, with its caption',
      'todas las im&aacute;genes dibujadas desde la ROM, con su pie'),
     ('THE-MUSIC.html', 'LA-MUSICA.html', 'The music', 'La m&#250;sica',
      'the tunes, from its own sound engine',
      'las m&uacute;sicas, de su propio motor de sonido')],
    [('CURIOSITIES.html', 'CURIOSIDADES.html', 'Curiosities', 'Curiosidades',
      'what turned up when taking it apart, and what is still open',
      'lo que apareci&oacute; al desmontarlo y lo que queda abierto')],
    [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro',
      'getting started, the cartridge and the code',
      'empezar, el cartucho y el c&oacute;digo')],
]

VIEJAS = {
    'FINDINGS.html': 'CURIOSITIES.html',
    'HALLAZGOS.html': 'CURIOSIDADES.html',
    'GETTING-STARTED.html': 'UNDER-THE-HOOD.html',
    'EMPEZAR.html': 'POR-DENTRO.html',
    'OPEN-QUESTIONS.html': 'CURIOSITIES.html',
    'PREGUNTAS-ABIERTAS.html': 'CURIOSIDADES.html',
    'THE-CARTRIDGE.html': 'UNDER-THE-HOOD.html',
    'EL-CARTUCHO.html': 'POR-DENTRO.html',
    'THE-CODE.html': 'UNDER-THE-HOOD.html',
    'EL-CODIGO.html': 'POR-DENTRO.html',
}

LOGOTIPO = 'logo.png'

# Los pies de las imagenes de la galeria: (imagen, pie en castellano, pie en ingles)
GALERIA = [('titulo.png',
  '0x4C77 — el título, pintado fila de pixels a fila de pixels en los tiles 0xB8-0xFF desde el '
  'dibujo de 0x4CD0, con las tres bandas de color de 0x4C5F; el KONAMI de 0x6C42 y el menú de '
  '0x6B99',
  '0x4C77 — the title, painted one pixel row at a time into tiles 0xB8-0xFF from the drawing at '
  '0x4CD0, with the three colour bands of 0x4C5F; the KONAMI of 0x6C42 and the menu of 0x6B99'),
 ('level_select.png',
  '0x7595 — el LEVEL SELECT: PLAYER n, y las cinco líneas de 0x75D0, cada una con su tecla. Sale '
  'al empezar y tras cada fase superada',
  '0x7595 — LEVEL SELECT: PLAYER n and the five lines of 0x75D0, each with its key. It comes up at '
  'the start and after every stage cleared'),
 ('fase_1.png',
  '0x49B4 — la fase 1: las plataformas de 0x6705, las diez tarjetas de 0x50AE metidas (solo el '
  'canto), las frutas de 0x6806, las flores de 0x6B42 y el panel; arriba, la ecuación de la demo '
  'en los símbolos de 0x7207',
  '0x49B4 — stage 1: the platforms of 0x6705, the ten cards of 0x50AE tucked in (edge only), the '
  "fruit of 0x6806, the flowers of 0x6B42 and the panel; on top, the demo's equation in the "
  'symbols of 0x7207'),
 ('fase_3.png',
  '0x6685 — la fase 3, con la barra verde: el tile de plataforma es 0x05 + (fase / 2) & 3, cuatro '
  'colores que se turnan',
  '0x6685 — stage 3, with the green bar: the platform tile is 0x05 + (stage / 2) & 3, four colours '
  'taking turns'),
 ('fase_6.png',
  '0x6685 — la fase 6, azul. Las ocho fases se indexan con (fase − 1) & 7 y se repiten; lo que '
  'cambia después es la velocidad de los cangrejos',
  '0x6685 — stage 6, blue. The eight stages are indexed by (stage − 1) & 7 and repeat; what '
  "changes afterwards is the crabs' speed"),
 ('fase_8.png',
  '0x6685 — la fase 8, amarilla, la última distinta',
  '0x6685 — stage 8, yellow, the last distinct one'),
 ('tarjetas.png',
  '0x5040 — los diez bloques de 3x2 de las tarjetas con su cifra, y debajo una metida (solo el '
  'canto de 0x5082), una abierta con el canto debajo, y una a medio bajar',
  '0x5040 — the ten 3x2 card blocks with their digit, and below one tucked in (only the edge of '
  '0x5082), one open with the edge under it, and one half way down'),
 ('simbolos.png',
  '0x7207 — los diecinueve símbolos de la ecuación en bloques de 2x2: las cifras, más, menos, por, '
  'dividir, igual, un hueco, los paréntesis y el interrogante',
  '0x7207 — the nineteen equation symbols in 2x2 blocks: the digits, plus, minus, times, divide, '
  'equals, a blank, the brackets and the question mark'),
 ('tiles.png',
  '0x5156 — los tiles descomprimidos por RLE en el primer tercio, más los doce de 0x5EFF en '
  '0xB8-0xC3',
  '0x5156 — the tiles decompressed by RLE in the first third, plus the twelve of 0x5EFF at '
  '0xB8-0xC3'),
 ('sprites.png',
  '0x40C3 — los 64 sprites tal como los deja INIT: los 22 de 0x56BF dos veces, sus espejos desde '
  'el 38, el mono hacia la izquierda en 32-37 y la cara, la manzana y la tarjeta en 60-63',
  '0x40C3 — the 64 sprites as INIT leaves them: the 22 of 0x56BF twice, their mirrors from 38, the '
  'monkey facing left at 32-37 and the face, the apple and the card at 60-63')]
