"""Converte i <img> JPG delle pagine scritte a mano nei tag WebP.

Una volta sola, sulle pagine del blocco C. I nomi escono dal manifest, via img_web.
Non tocca le icone, il poster del video, né i tag dentro <script>.
"""

import re
from collections import Counter
from pathlib import Path

from foto_web import GRANDI, img_web, sizes_cover

QUI = Path(__file__).parent
PAGINE = [
    'index.html',
    'alloggi.html',
    'piazzole.html',
    'servizi.html',
    'pet.html',
    'offerte.html',
    'lavora-con-noi.html',
    'casa-mobile-mirto.html',
]

SIZES = {
    'apertura': '100vw',
    'pannello': '100vw',
    'mosaico_grande': '(max-width: 760px) 88vw, 600px',
    'mosaico_piccola': '(max-width: 760px) 88vw, 300px',
    'servizi': '(max-width: 900px) 90vw, 640px',
    'servizi2': '(max-width: 900px) 42vw, 300px',
    'galleria': '(max-width: 900px) 50vw, 300px',
    'galleria3': '(max-width: 900px) 50vw, 400px',
    'porta': '(max-width: 900px) 100vw, 420px',
    'forza_larga': '(max-width: 900px) 100vw, 800px',
    'forza': '(max-width: 600px) 100vw, (max-width: 900px) 50vw, 420px',
    'dove': '(max-width: 860px) 100vw, 620px',
    'piazzole': '(max-width: 860px) 100vw, 640px',
    'spazio': '(max-width: 560px) 100vw, (max-width: 900px) 50vw, 300px',
    'dovecane': '(max-width: 900px) 100vw, 520px',
    'ambiente': '(max-width: 640px) 100vw, 200px',
    'posizione': '(max-width: 860px) 100vw, 440px',
}

VOID = {
    'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link',
    'meta', 'source', 'track', 'wbr',
}
TAG = re.compile(r'<(/?)([a-zA-Z][\w:-]*)([^>]*)>')
IMG = re.compile(r'<img\b[^>]*>', re.I)
ATTR = re.compile(r'([:\w-]+)\s*=\s*"([^"]*)"')
NOTI = {'src', 'alt', 'loading', 'fetchpriority', 'width', 'height', 'srcset', 'sizes', 'decoding'}


def _script_spans(text):
    return [m.span() for m in re.finditer(r'<script\b[^>]*>.*?</script>', text, re.I | re.S)]


def _dentro(pos, spans):
    return any(a <= pos < b for a, b in spans)


def _stack(text, pos):
    stack = []
    salto = 0
    for m in TAG.finditer(text, 0, pos):
        if m.start() < salto:
            continue
        chiusura, nome, rest = m.group(1), m.group(2).lower(), m.group(3)
        if nome == 'script' and not chiusura:
            fine = text.lower().find('</script>', m.end())
            salto = fine if fine != -1 else len(text)
            continue
        if text.rfind('<!--', 0, m.start()) > text.rfind('-->', 0, m.start()):
            continue
        if chiusura:
            for i in range(len(stack) - 1, -1, -1):
                if stack[i][0] == nome:
                    del stack[i:]
                    break
            continue
        if rest.rstrip().endswith('/') or nome in VOID:
            continue
        classi = re.search(r'class\s*=\s*"([^"]*)"', rest)
        stack.append((nome, classi.group(1).split() if classi else [], m.start()))
    return stack


def _tipo(stack, text, pos):
    for nome, classi, inizio in reversed(stack):
        if 'apertura__img' in classi:
            return 'apertura'
        if 'pannello__img' in classi:
            return 'pannello'
        if 'servizi-g__foto-2' in classi:
            return 'servizi2'
        if 'servizi-g__foto' in classi:
            return 'servizi'
        if 'galleria-cani__foto' in classi:
            if any('galleria-cani--3' in c for _, c, _ in stack):
                return 'galleria3'
            return 'galleria'
        if 'porta__img' in classi:
            return 'porta'
        if 'forza__voce--larga' in classi:
            return 'forza_larga'
        if 'forza__voce' in classi:
            return 'forza'
        if 'dove__foto' in classi:
            return 'dove'
        if 'piazzole__foto' in classi:
            return 'piazzole'
        if 'spazio-cane__foto' in classi:
            return 'spazio'
        if 'dove-cane__foto' in classi:
            return 'dovecane'
        if 'ambiente__foto' in classi:
            return 'ambiente'
        if 'posizione__mappa' in classi:
            return 'posizione'
        if 'mosaico' in classi:
            prima = '<img' in text[inizio:pos].lower()
            return 'mosaico_piccola' if prima else 'mosaico_grande'
    return None


_WEB = re.compile(r'^(?:assets/foto/web|img/web)/(.+)-(?:800|1600|2400)\.webp$')


def _nome(src):
    if src in ('img/mappa.jpg',):
        return 'mappa'
    web = _WEB.match(src)
    if web:
        return web.group(1)
    prefisso = 'assets/foto/'
    if src.startswith(prefisso) and src.endswith('.jpg') and '${' not in src:
        return src[len(prefisso):-4]
    return None


def _orfane(text):
    """Ultima foto di una galleria dispari: sul telefono occupa tutta la riga."""
    orfane = set()
    for m in re.finditer(r'<div\b[^>]*class="[^"]*\bgalleria-cani\b[^"]*"', text):
        if 'galleria-cani__foto' in m.group(0):
            continue
        profondita = 0
        foto = []
        for t in TAG.finditer(text, m.start()):
            chiusura, nome, rest = t.group(1), t.group(2).lower(), t.group(3)
            if nome == 'img' and not chiusura:
                foto.append(t.start())
            if chiusura:
                profondita -= 1
                if profondita == 0:
                    break
            elif not (rest.rstrip().endswith('/') or nome in VOID):
                profondita += 1
        if len(foto) % 2 == 1 and foto:
            orfane.add(foto[-1])
    return orfane


def _extra(attrs):
    pezzi = []
    for chiave, valore in attrs:
        if chiave in NOTI:
            continue
        if chiave not in ('style', 'class'):
            raise ValueError(f'attributo non previsto: {chiave}="{valore}"')
        pezzi.append(f'{chiave}="{valore}"')
    return ' '.join(pezzi)


def _carica(pagina, tipo, servizi_visti):
    if pagina == 'index.html':
        return True, ''
    if tipo == 'apertura':
        return False, 'high'
    if tipo == 'mosaico_grande':
        return False, 'high'
    if tipo == 'mosaico_piccola':
        return False, ''
    if tipo == 'servizi' and pagina == 'pet.html' and servizi_visti == 0:
        return False, 'high'
    return True, ''


def converti(text, pagina):
    spans = _script_spans(text)
    orfane = _orfane(text)
    pezzi = []
    ultimo = 0
    conti = Counter()
    servizi_visti = 0
    for m in IMG.finditer(text):
        if _dentro(m.start(), spans):
            continue
        tag = m.group(0)
        attrs = ATTR.findall(tag)
        diz = dict(attrs)
        nome = _nome(diz.get('src', ''))
        if nome is None:
            continue
        tipo = _tipo(_stack(text, m.start()), text, m.start())
        if tipo not in SIZES:
            intorno = text[max(0, m.start() - 180):m.start()].replace('\n', ' ')
            raise ValueError(f'{pagina}: riquadro sconosciuto per {nome}\n…{intorno}')
        lazy, priorita = _carica(pagina, tipo, servizi_visti)
        if tipo == 'servizi':
            servizi_visti += 1
        if tipo in GRANDI:
            nuovo = img_web(nome, diz.get('alt', ''), '', lazy=lazy, fetchpriority=priorita, attributi=_extra(attrs), srcset=False)
        else:
            nuovo = img_web(nome, diz.get('alt', ''), sizes_cover(nome, tipo, m.start() in orfane), lazy=lazy, fetchpriority=priorita, attributi=_extra(attrs))
        pezzi.append(text[ultimo:m.start()])
        pezzi.append(nuovo)
        ultimo = m.end()
        conti[tipo] += 1
    pezzi.append(text[ultimo:])
    nuovo_testo = ''.join(pezzi)
    rimasti = [
        m.group(0) for m in re.finditer(r'assets/foto/[^"\']+\.jpg|img/mappa\.jpg', nuovo_testo)
        if not _dentro(m.start(), _script_spans(nuovo_testo))
    ]
    if rimasti:
        raise ValueError(f'{pagina}: JPG rimasti fuori dagli script: {rimasti}')
    return nuovo_testo, conti


def main():
    fatti = []
    for pagina in PAGINE:
        path = QUI / pagina
        nuovo, conti = converti(path.read_text(encoding='utf-8'), pagina)
        fatti.append((path, nuovo, conti))
    for path, nuovo, conti in fatti:
        path.write_text(nuovo, encoding='utf-8')
        dettaglio = ', '.join(f'{k} {n}' for k, n in conti.items())
        print(f'{path.name}: {sum(conti.values())} — {dettaglio}')


if __name__ == '__main__':
    main()
