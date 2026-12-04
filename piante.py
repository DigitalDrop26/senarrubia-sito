"""Piante degli alloggi, ridisegnate nello stile della bozza (classi .pianta in css/v2.css).

Fonte: «Sito/00. MATERIALE DA CLIENTE/1. Planimetrie» (1/12/2026). Le coordinate sono ricalcate
sulle immagini del cliente; i numeri sui vani (data-vano) corrispondono agli ambienti della lista
«Com'è fatta» della scheda. Usato da genera-schede.py e, una tantum, per la scheda Mirto (fatta a mano).
"""


class Pianta:
    def __init__(self, w, h, titolo):
        self.w, self.h, self.titolo = w, h, titolo
        self.fondo, self.vani, self.porte, self.arredi, self.testi = [], [], [], [], []

    # ---- ambienti
    def vano(self, n, x, y, w, h, wc=False):
        c = 'vano vano--wc' if wc else 'vano'
        self.vani.append(f'<rect class="{c}" data-vano="{n}" x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}"/>')

    def vano_d(self, n, d):
        self.vani.append(f'<path class="vano" data-vano="{n}" d="{d}"/>')

    def veranda(self, n, d, coperta=True):
        c = 'veranda' if coperta else 'veranda veranda--scoperta'
        self.fondo.append(f'<path class="{c}" data-vano="{n}" d="{d}"/>')

    def porta(self, x1, y1, x2, y2):
        self.porte.append(f'<line class="porta-p" x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}"/>')

    # ---- arredi
    def r(self, x, y, w, h, rx=4):
        self.arredi.append(f'<rect class="arredo" x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}"/>')

    def c(self, cx, cy, r):
        self.arredi.append(f'<circle class="arredo" cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.0f}"/>')

    def e(self, cx, cy, rx, ry):
        self.arredi.append(f'<ellipse class="arredo" cx="{cx:.0f}" cy="{cy:.0f}" rx="{rx:.0f}" ry="{ry:.0f}"/>')

    def letto(self, x, y, w, h, testa='su', posti=1):
        """Letto con cuscini dal lato della testata."""
        self.r(x, y, w, h, 6)
        m = 6
        if testa in ('su', 'giu'):
            cw = (w - m * (posti + 1)) / posti
            cy = y + m if testa == 'su' else y + h - m - min(26, h * .2)
            for i in range(posti):
                self.r(x + m + i * (cw + m), cy, cw, min(26, h * .2), 5)
        else:
            ch = (h - m * (posti + 1)) / posti
            cx = x + m if testa == 'sx' else x + w - m - min(26, w * .2)
            for i in range(posti):
                self.r(cx, y + m + i * (ch + m), min(26, w * .2), ch, 5)

    def wc(self, cx, cy, giu=True):
        self.e(cx, cy, 13, 17)
        self.r(cx - 15, cy + (14 if giu else -26), 30, 12, 3)

    def piano_cottura(self, x, y):
        for dx in (0, 22):
            for dy in (0, 22):
                self.c(x + dx, y + dy, 7)

    # ---- testi
    def num(self, n, cx, cy, r=15):
        self.testi.append(f'<circle class="num-p" cx="{cx:.0f}" cy="{cy:.0f}" r="{r}"/><text class="num-t" x="{cx:.0f}" y="{cy + 5:.0f}">{n}</text>')

    def et(self, t, x, y, piccola=False, centro=False):
        a = ' text-anchor="middle"' if centro else ''
        self.testi.append(f'<text class="{"etichetta-s" if piccola else "etichetta"}" x="{x:.0f}" y="{y:.0f}"{a}>{t}</text>')

    def voce(self, n, x, y, t, piccola=False, r=15):
        """Numero e nome dell'ambiente affiancati: il numero è il tondo, il nome parte alla sua destra."""
        self.num(n, x, y, r)
        self.et(t, x + r + 7, y + 5, piccola)

    def misura(self, x1, x2, y, t, sopra=False):
        self.testi.append(f'<line class="linea-m" x1="{x1:.0f}" y1="{y:.0f}" x2="{x2:.0f}" y2="{y:.0f}"/>'
                          f'<line class="linea-m" x1="{x1:.0f}" y1="{y - 6:.0f}" x2="{x1:.0f}" y2="{y + 6:.0f}"/>'
                          f'<line class="linea-m" x1="{x2:.0f}" y1="{y - 6:.0f}" x2="{x2:.0f}" y2="{y + 6:.0f}"/>'
                          f'<text class="misura" x="{(x1 + x2) / 2:.0f}" y="{y - 10 if sopra else y + 20:.0f}" text-anchor="middle">{t}</text>')

    def misura_v(self, x, y1, y2, t):
        self.testi.append(f'<line class="linea-m" x1="{x:.0f}" y1="{y1:.0f}" x2="{x:.0f}" y2="{y2:.0f}"/>'
                          f'<line class="linea-m" x1="{x - 6:.0f}" y1="{y1:.0f}" x2="{x + 6:.0f}" y2="{y1:.0f}"/>'
                          f'<line class="linea-m" x1="{x - 6:.0f}" y1="{y2:.0f}" x2="{x + 6:.0f}" y2="{y2:.0f}"/>'
                          f'<text class="misura" x="{x + 12:.0f}" y="{(y1 + y2) / 2 + 4:.0f}">{t}</text>')

    def svg(self):
        defs = ('<defs><pattern id="tratteggio" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
                '<rect width="10" height="10" style="fill:var(--se-bianco)"/><line x1="0" y1="0" x2="0" y2="10" style="stroke:var(--se-sabbia)" stroke-width="4"/></pattern></defs>')
        g = lambda xs: '\n            '.join(xs)
        return (f'<svg viewBox="0 0 {self.w} {self.h}" role="img" aria-labelledby="pianta-t">\n'
                f'            <title id="pianta-t">{self.titolo}</title>\n            {defs}\n'
                f'            {g(self.fondo)}\n            {g(self.vani)}\n            {g(self.porte)}\n'
                f'            {g(self.arredi)}\n            <g class="etichette">\n            {g(self.testi)}\n            </g>\n          </svg>')


# ------------------------------------------------------------------ MIRTO (Mirto.jpeg)
def mirto():
    # casa 8,60 × 3,00 m: 20–840 × 30–316; veranda 316–413
    p = Pianta(860, 470, 'Pianta della casa mobile Mirto: camera matrimoniale, WC a parte, soggiorno con cucina, bagno con doccia, cameretta con due letti singoli, veranda in parte coperta')
    p.veranda(5, 'M20 316 H294 V413 H20 Z')
    p.veranda(5, 'M294 316 H840 V413 H294 Z', coperta=False)
    p.vano(2, 20, 30, 191, 286)
    p.vano(4, 211, 30, 75, 163, wc=True)
    p.vano_d(1, 'M211 193 H286 V30 H594 V316 H211 Z')
    p.vano(4, 594, 30, 246, 110)
    p.vano(3, 594, 140, 246, 176)
    p.porta(211, 205, 211, 262)          # matrimoniale → soggiorno
    p.porta(232, 193, 276, 193)          # WC
    p.porta(594, 96, 594, 128)           # bagno
    p.porta(594, 178, 594, 246)          # cameretta
    p.porta(449, 316, 536, 316)          # ingresso
    p.letto(44, 40, 142, 177, 'su', 2); p.r(22, 264, 85, 50)
    p.r(225, 40, 38, 43); p.wc(248, 150, giu=False)
    p.r(289, 34, 227, 58, 6); p.r(289, 92, 55, 68, 6)
    p.r(354, 135, 133, 68, 6); p.r(372, 213, 34, 20, 3); p.r(435, 213, 34, 20, 3)
    p.r(214, 273, 178, 41); p.piano_cottura(242, 283); p.r(330, 280, 50, 28)
    p.r(525, 34, 66, 54)
    p.r(607, 40, 57, 38); p.r(774, 40, 58, 58)
    p.letto(631, 155, 181, 76, 'dx'); p.letto(631, 236, 181, 76, 'dx')
    p.voce(1, 418, 292, 'Soggiorno e cucina')
    p.voce(2, 42, 244, 'Matrimoniale')
    p.num(4, 248, 112, 13); p.et('WC', 238, 184, True)
    p.voce(4, 614, 118, 'doccia e lavabo', True, 13)
    p.voce(3, 652, 234, 'Cameretta')
    p.voce(5, 42, 366, 'Veranda'); p.et('coperta', 64, 392, True); p.et('scoperta', 600, 372, True)
    p.misura(20, 840, 440, '8,60 × 3,00 M')
    return p.svg()


# ------------------------------------------------------------ SUNSET COMFORT (PDF)
def sunset_comfort():
    p = Pianta(860, 380, 'Pianta della casa mobile Sunset Comfort: camera matrimoniale, soggiorno con angolo cottura, cameretta con tre letti, bagno')
    p.vano(2, 20, 30, 227, 307)
    p.vano_d(1, 'M247 30 H576 V227 H595 V337 H247 Z')
    p.vano(3, 576, 30, 264, 197)
    p.vano(4, 595, 227, 245, 110)
    p.porta(247, 214, 247, 279); p.porta(576, 144, 576, 207); p.porta(595, 255, 595, 307); p.porta(503, 337, 554, 337)
    p.letto(62, 35, 144, 195, 'su', 2); p.r(23, 35, 31, 29); p.r(216, 35, 31, 29); p.r(26, 284, 219, 46)
    p.r(251, 33, 181, 52, 6); p.r(251, 85, 50, 83, 6); p.r(312, 96, 103, 82, 6)
    p.r(251, 281, 230, 49); p.r(319, 290, 45, 32, 6); p.piano_cottura(428, 294)
    p.arredi.append('<path class="arredo" d="M503 33 H573 V104 Z"/>')
    p.r(580, 34, 46, 47)
    p.letto(640, 34, 113, 73, 'dx'); p.letto(640, 150, 113, 72, 'dx'); p.letto(756, 34, 78, 188, 'su')
    p.r(614, 231, 62, 36, 8); p.wc(718, 248); p.r(758, 231, 77, 99, 8)
    p.voce(1, 290, 240, 'Soggiorno e cucina')
    p.voce(2, 42, 260, 'Matrimoniale')
    p.voce(3, 660, 128, 'Cameretta')
    p.voce(4, 618, 306, 'Bagno', r=13)
    return p.svg()


# ------------------------------------------------------- SUNSET COMFORT PLUS (PDF)
def sunset_comfort_plus():
    p = Pianta(860, 470, 'Pianta della casa mobile Sunset Comfort Plus: camera matrimoniale, cameretta con letto a castello, soggiorno con angolo cottura, cameretta con due letti singoli, bagno')
    p.vano(2, 20, 30, 243, 257)
    p.vano(4, 20, 287, 243, 158)
    p.vano_d(1, 'M263 30 H558 V241 H664 V445 H263 Z')
    p.vano(3, 558, 30, 282, 211)
    p.vano(5, 664, 241, 176, 204)
    p.porta(263, 189, 263, 255); p.porta(263, 360, 263, 426); p.porta(558, 152, 558, 218); p.porta(664, 255, 664, 322); p.porta(317, 445, 397, 445)
    p.letto(55, 36, 155, 208, 'su', 2); p.r(211, 36, 48, 49)
    p.letto(26, 292, 215, 88, 'sx'); p.r(137, 382, 50, 26, 3); p.r(26, 390, 49, 50)
    p.r(266, 34, 194, 55, 6); p.r(266, 89, 55, 89, 6); p.r(330, 101, 109, 88, 6); p.r(505, 36, 50, 49)
    p.r(409, 373, 65, 67); p.r(474, 386, 186, 54); p.piano_cottura(498, 398); p.r(621, 338, 39, 48); p.r(627, 346, 30, 32, 6)
    p.r(563, 36, 49, 49)
    p.letto(625, 36, 208, 88, 'dx'); p.letto(625, 151, 208, 85, 'dx')
    p.r(751, 245, 83, 96, 8); p.r(668, 362, 47, 64, 8); p.wc(790, 400)
    p.voce(1, 292, 300, 'Soggiorno e cucina')
    p.voce(2, 42, 266, 'Matrimoniale')
    p.voce(4, 60, 338, 'Cameretta')
    p.voce(3, 600, 138, 'Cameretta')
    p.voce(5, 690, 298, 'Bagno', r=13)
    return p.svg()


# ------------------------------------------------- FENICOTTERO e FENICOTTERO PLUS
def _fenicottero(nome, x0, y0, s, img, misura):
    """img = coordinate nell'immagine del cliente: le due Fenicottero hanno lo stesso schema."""
    X = lambda x: 20 + (x - x0) * s
    Y = lambda y: 30 + (y - y0) * s
    R = lambda p, x1, y1, x2, y2, rx=4: p.r(X(x1), Y(y1), X(x2) - X(x1), Y(y2) - Y(y1), rx)
    i = img
    p = Pianta(860, int(Y(i['fondo'])) + 50, f'Pianta della casa mobile {nome}: due camere con letti singoli, zona giorno con angolo cottura, WC a parte, camera matrimoniale con accesso al bagno, bagno con doccia')
    cam, gx, mx, by, wcx, wcy, fondo = i['cam'], i['gx'], i['mx'], i['by'], i['wcx'], i['wcy'], i['fondo']
    p.vano(3, X(x0), Y(y0), X(gx) - X(x0), Y(cam) - Y(y0))
    p.vano(3, X(x0), Y(cam), X(gx) - X(x0), Y(fondo) - Y(cam))
    p.vano(4, X(gx), Y(wcy), X(wcx) - X(gx), Y(fondo) - Y(wcy), wc=True)
    p.vano_d(1, f'M{X(gx):.0f} {Y(y0):.0f} H{X(mx):.0f} V{Y(fondo):.0f} H{X(wcx):.0f} V{Y(wcy):.0f} H{X(gx):.0f} Z')
    p.vano(2, X(mx), Y(y0), X(i['fine']) - X(mx), Y(by) - Y(y0))
    p.vano(4, X(mx), Y(by), X(i['fine']) - X(mx), Y(fondo) - Y(by))
    for x1, y1, x2, y2 in i['porte']:
        p.porta(X(x1), Y(y1), X(x2), Y(y2))
    for a in i['letti']:
        x1, y1, x2, y2, t, n = a
        p.letto(X(x1), Y(y1), X(x2) - X(x1), Y(y2) - Y(y1), t, n)
    for a in i['arredi']:
        R(p, *a)
    p.e(X(i['tavolo'][0]), Y(i['tavolo'][1]), i['tavolo'][2] * s, i['tavolo'][3] * s)
    p.piano_cottura(X(i['fuochi'][0]), Y(i['fuochi'][1]))
    p.wc(X((gx + wcx) / 2), Y(fondo) - 40)
    gxm, top = (X(gx) + X(mx)) / 2, Y(y0)
    p.voce(1, gxm - 60, Y(cam) + 2, 'Zona giorno')
    p.num(3, X(gx) - 22, Y(cam) - 24, 13); p.num(3, X(gx) - 22, Y(cam) + 30, 13)
    p.num(4, (X(gx) + X(wcx)) / 2, Y(wcy) + 20, 12); p.et('WC', (X(gx) + X(wcx)) / 2, Y(wcy) + 50, True, True)
    p.voce(2, X(mx) + 20, Y(by) - 20, 'Matrimoniale')
    p.voce(4, X(mx) + 20, Y(by) + 24, 'doccia e lavabo', True, 12)
    p.misura(X(x0), X(i['fine']), Y(fondo) + 22, misura)
    return p.svg()


def fenicottero():
    return _fenicottero('Fenicottero', 12, 102, 820 / 463, dict(
        fine=475, fondo=305, cam=203, gx=145, mx=352, by=232, wcx=178, wcy=240,
        porte=[(145, 172, 145, 200), (145, 207, 145, 236), (178, 268, 178, 292), (352, 198, 352, 228), (378, 232, 404, 232), (352, 240, 352, 262), (245, 305, 300, 305)],
        letti=[(15, 105, 120, 150, 'sx', 1), (15, 153, 120, 200, 'sx', 1), (15, 206, 120, 252, 'sx', 1), (15, 255, 120, 302, 'sx', 1), (375, 120, 455, 205, 'su', 2)],
        arredi=[(120, 105, 141, 135), (120, 270, 141, 300), (150, 105, 268, 130), (150, 130, 185, 168), (198, 152, 232, 172),
                (265, 105, 345, 125), (320, 125, 345, 205), (330, 268, 360, 305), (370, 272, 385, 300), (430, 265, 470, 302), (450, 233, 470, 262)],
        tavolo=(243, 262, 34, 26), fuochi=(327, 160)), '8,67 M')


def fenicottero_plus():
    return _fenicottero('Fenicottero Plus', 0, 66, 2.05, dict(
        fine=400, fondo=233, cam=150, gx=107, mx=305, by=175, wcx=137, wcy=180,
        porte=[(107, 122, 107, 146), (107, 154, 107, 178), (137, 196, 137, 216), (305, 145, 305, 170), (320, 175, 342, 175), (305, 180, 305, 198), (215, 233, 275, 233)],
        letti=[(2, 68, 88, 108, 'sx', 1), (2, 110, 88, 148, 'sx', 1), (2, 152, 88, 190, 'sx', 1), (2, 192, 88, 231, 'sx', 1), (322, 85, 398, 150, 'su', 2)],
        arredi=[(88, 68, 105, 90), (88, 205, 105, 230), (120, 68, 218, 92), (195, 92, 218, 135), (155, 115, 178, 135),
                (240, 68, 300, 90), (282, 90, 300, 145), (278, 200, 305, 233), (308, 205, 320, 231), (365, 198, 398, 232), (360, 177, 375, 196)],
        tavolo=(208, 195, 37, 20), fuochi=(286, 112)), '8,67 M')


# ------------------------------------------------------- TENDE LODGE (Safari, Oasi)
def _lodge(nome, veranda):
    # tenda 5500 × 5000 mm, 0,09 px/mm, origine (40, 30)
    k = .09
    X = lambda mm: 40 + mm * k
    Y = lambda mm: 50 + mm * k
    p = Pianta(600, 800, f'Pianta della tenda lodge {nome}: bagno con doccia, camera matrimoniale, cameretta, cucina e soggiorno, pedana davanti all’ingresso')
    if veranda == 'curva':
        p.veranda(5, f'M{X(250):.0f} {Y(5000):.0f} H{X(5500):.0f} V{Y(6500):.0f} C{X(5500):.0f} {Y(8000):.0f} {X(4200):.0f} {Y(8300):.0f} {X(3700):.0f} {Y(7900):.0f} '
                     f'C{X(3200):.0f} {Y(8300):.0f} {X(2000):.0f} {Y(8200):.0f} {X(1900):.0f} {Y(7600):.0f} C{X(900):.0f} {Y(7800):.0f} {X(250):.0f} {Y(7300):.0f} {X(250):.0f} {Y(6400):.0f} Z')
        prof = '0,60 + 2,50 M'
    else:
        p.veranda(5, f'M{X(0):.0f} {Y(5000):.0f} H{X(5500):.0f} V{Y(7500):.0f} H{X(0):.0f} Z')
        prof = '2,50 M'
    p.vano(4, X(0), Y(0), 1190 * k, 2850 * k)
    p.vano(2, X(1190), Y(0), 2060 * k, 2850 * k)
    p.vano(3, X(3560), Y(0), 1940 * k, 2850 * k)
    p.vano(1, X(0), Y(2850), 5500 * k, 2150 * k)
    p.arredi.append(f'<rect x="{X(3250):.0f}" y="{Y(190):.0f}" width="{310 * k:.0f}" height="{2660 * k:.0f}" style="fill:url(#tratteggio);stroke:var(--se-cotto);stroke-width:1.5"/>')
    p.porta(X(2060), Y(2850), X(3000), Y(2850)); p.porta(X(3700), Y(2850), X(4690), Y(2850)); p.porta(X(500), Y(2850), X(1100), Y(2850))
    p.porta(X(1125), Y(5000), X(2750), Y(5000))
    p.c(X(225), Y(310), 150 * k); p.r(X(60), Y(540), 1090 * k, 710 * k)
    p.c(X(330), Y(1625), 200 * k); p.wc(X(440), Y(2360), giu=False)
    p.letto(X(1250), Y(190), 1375 * k, 1940 * k, 'su', 2)
    p.letto(X(3625), Y(190), 750 * k, 1940 * k, 'su'); p.letto(X(4750), Y(190), 690 * k, 1940 * k, 'su')
    p.r(X(5060), Y(2940), 380 * k, 310 * k); p.r(X(25), Y(3090), 415 * k, 285 * k)
    p.r(X(190), Y(3440), 685 * k, 1435 * k); p.piano_cottura(X(330), Y(3600)); p.r(X(300), Y(4250), 470 * k, 450 * k, 6)
    p.voce(1, X(1250), Y(4100), 'Cucina e soggiorno')
    p.voce(2, X(1350), Y(2480), 'Matrimoniale')
    p.voce(3, X(3750), Y(2480), 'Cameretta')
    p.num(4, X(850), Y(1950), 13); p.et('Bagno', X(560), Y(2700), True)
    p.voce(5, X(1900), Y(6300), 'Pedana')
    p.misura(X(0), X(5500), Y(0) - 12, '5,50 M', sopra=True)
    p.misura_v(X(5500) + 16, Y(0), Y(5000), '5,00 M')
    p.misura_v(X(5500) + 16, Y(5000), Y(7500) if veranda != 'curva' else Y(8100), prof)
    return p.svg()


def tenda_safari():
    return _lodge('Safari', 'dritta')


def tenda_oasi():
    return _lodge('Oasi', 'curva')


# ------------------------------------------------------------------ GIGLIO (Giglio.jpeg)
def giglio():
    # casa 8,60 × 3,00 m come la Mirto: 20–840 × 30–316; veranda 316–412 (coperta a sinistra)
    # Le Giglio sono due case non identiche vendute come una tipologia: pianta indicativa dal disegno del cliente.
    p = Pianta(860, 470, 'Pianta della casa mobile Giglio: camera matrimoniale, soggiorno con angolo cottura, bagno, cameretta con due letti singoli, veranda in parte coperta')
    p.veranda(5, 'M20 316 H293 V412 H20 Z')
    p.veranda(5, 'M293 316 H840 V412 H293 Z', coperta=False)
    p.vano(2, 20, 30, 279, 286)
    p.vano_d(1, 'M299 30 H630 V135 H668 V316 H299 Z')
    p.vano(4, 630, 30, 114, 105)
    p.vano_d(3, 'M744 30 H840 V316 H668 V135 H744 Z')
    p.porta(299, 185, 299, 251)          # matrimoniale → soggiorno
    p.porta(632, 135, 688, 135)          # bagno
    p.porta(668, 140, 668, 200)          # cameretta
    p.porta(296, 316, 362, 316)          # ingresso
    p.letto(96, 41, 152, 181, 'su', 2); p.r(26, 273, 163, 40)
    p.r(302, 35, 222, 49, 6); p.r(302, 84, 60, 90, 6); p.r(524, 35, 43, 67)
    p.r(580, 35, 47, 46); p.r(400, 108, 92, 56, 6)
    p.r(586, 203, 79, 54); p.piano_cottura(605, 218)
    p.r(456, 257, 209, 56); p.r(490, 278, 47, 24, 3)
    p.r(636, 36, 44, 44); p.wc(718, 62, giu=False)
    p.letto(758, 41, 75, 186, 'su'); p.letto(674, 241, 159, 72, 'sx')
    p.voce(1, 330, 232, 'Soggiorno e cucina')
    p.voce(2, 42, 250, 'Matrimoniale')
    p.num(3, 700, 172, 13); p.et('Cameretta', 680, 222, True)
    p.num(4, 652, 108, 13); p.et('Bagno', 670, 113, True)
    p.voce(5, 42, 366, 'Veranda'); p.et('coperta', 64, 392, True); p.et('scoperta', 600, 372, True)
    p.misura(20, 840, 440, '8,60 × 3,00 M')
    return p.svg()


PIANTE = {
    'giglio': giglio,
    'sunset-comfort': sunset_comfort, 'sunset-comfort-plus': sunset_comfort_plus,
    'fenicottero': fenicottero, 'fenicottero-plus': fenicottero_plus,
    'tenda-safari': tenda_safari, 'tenda-oasi': tenda_oasi,
}
