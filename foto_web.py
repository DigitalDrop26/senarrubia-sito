"""Tag <img> delle versioni WebP. I nomi dei file si leggono dal manifest.

    img_web(nome, alt, sizes, lazy=True, attributi='', fetchpriority='', srcset=True)
    sizes_cover(nome, tipo, orfana=False)
    percorso(nome, massima=False)

Le foto grandi (apertura, pannello, mosaico grande, servizi-g, dove,
piazzole, dove-cane) non hanno srcset: src è il file più grande.
Con object-fit: cover il browser, se scegliesse in base alla larghezza
del riquadro, scaricherebbe un file troppo stretto e lo ingrandirebbe.

Negli altri riquadri sizes è la larghezza della foto già riempita,
non quella del riquadro: max(larghezza, altezza × rapporto della foto).

percorso(..., massima=True) è il file più grande: lo usano le lightbox.

lazy e fetchpriority sono indipendenti.
- lazy=True: loading="lazy", senza priorità.
- lazy=False: la foto è già visibile, nessun loading="lazy".
- fetchpriority='high' si aggiunge solo quando viene passato.
  Sulle schede vale solo per la foto grande del mosaico.
  Le quattro foto piccole del mosaico sono visibili ma senza priorità.
  Nella home tutte le foto restano lazy e nessuna ha priorità:
  la prima cosa visibile è il video.
"""

import html
import json
from pathlib import Path

QUI = Path(__file__).parent
MANIFEST = json.loads((QUI / 'assets' / 'foto' / 'web' / 'manifest.json').read_text(encoding='utf-8'))


def _voce(nome):
    try:
        return MANIFEST[nome]
    except KeyError:
        raise KeyError(f'foto assente dal manifest: {nome}') from None


def _scegli(voce, massima):
    versioni = voce['versioni']
    if massima:
        return versioni[-1]
    entro = [v for v in versioni if v['w'] <= 1600]
    return entro[-1] if entro else versioni[0]


def _file(voce, versione):
    return f"{voce['base']}/{versione['file']}"


def percorso(nome, massima=False):
    voce = _voce(nome)
    return _file(voce, _scegli(voce, massima))


# Larghezza utile del contenitore (max 1320, gutter compreso).
_C = 'calc(min(var(--se-container), 100vw) - 2 * var(--se-gutter))'

# Foto a tutta apertura: niente srcset, si carica il file più grande.
GRANDI = {'apertura', 'pannello', 'mosaico_grande', 'servizi', 'dove', 'piazzole', 'dovecane'}


def _max(a, b):
    return f'max({a}, {b})'


def _rapporto(nome):
    voce = _voce(nome)
    return f'{voce["w"] / voce["h"]:.4f}'


def sizes_cover(nome, tipo, orfana=False):
    """sizes = larghezza della foto dopo object-fit: cover, non del riquadro."""
    if tipo in GRANDI:
        raise ValueError(f'{tipo} non usa sizes: src è il file più grande')
    R = _rapporto(nome)
    C = _C
    if tipo == 'mosaico_piccola':
        W = f'calc(({C} - 16px) / 4)'
        H = 'calc((min(72svh, 680px) - 8px) / 2)'
        telefono = _max('88vw', f'calc(66vw * {R})')
        desktop = _max(W, f'calc({H} * {R})')
        return f'(max-width: 760px) {telefono}, {desktop}'
    if tipo == 'servizi2':
        cella = f'calc(({C} - clamp(32px, 6vw, 96px)) * 1.05 / 2.05)'
        lato = f'calc({cella} * 0.46 - 16px)'
        lato_m = f'calc({C} * 0.46 - 16px)'
        return f'(max-width: 900px) {_max(lato_m, f"calc({lato_m} * {R})")}, {_max(lato, f"calc({lato} * {R})")}'
    if tipo in ('galleria', 'galleria3'):
        colonne = 3 if tipo == 'galleria3' else 4
        spazi = (colonne - 1) * 12
        W = f'calc(({C} - {spazi}px) / {colonne})'
        desktop = _max(W, f'calc({W} * {R})')
        if orfana:
            telefono = _max(C, f'calc({C} / 2 * {R})')
        else:
            W2 = f'calc(({C} - 12px) / 2)'
            telefono = _max(W2, f'calc({W2} * {R})')
        return f'(max-width: 900px) {telefono}, {desktop}'
    if tipo == 'porta':
        W = f'calc(({C} - 28px) / 3)'
        desktop = _max(W, f'calc({W} * 0.625 * {R})')
        telefono = _max(C, f'calc({C} * 0.625 * {R})')
        return f'(max-width: 900px) {telefono}, {desktop}'
    if tipo in ('forza', 'forza_larga'):
        stretta = f'calc(({C} - 28px) / 3)'
        larga = f'calc({stretta} * 2 + 14px)'
        base = larga if tipo == 'forza_larga' else stretta
        desktop = _max(base, f'calc(420px * {R})')
        if tipo == 'forza_larga':
            media = _max(C, f'calc(340px * {R})')
        else:
            mezza = f'calc(({C} - 14px) / 2)'
            media = _max(mezza, f'calc(340px * {R})')
        telefono = _max(C, f'calc(340px * {R})')
        return f'(max-width: 600px) {telefono}, (max-width: 900px) {media}, {desktop}'
    if tipo == 'spazio':
        W4 = f'calc(({C} - 48px) / 4)'
        W2 = f'calc(({C} - 16px) / 2)'
        desktop = _max(W4, f'calc({W4} * 0.75 * {R})')
        media = _max(W2, f'calc({W2} * 0.75 * {R})')
        telefono = _max(C, f'calc({C} * 0.75 * {R})')
        return f'(max-width: 560px) {telefono}, (max-width: 900px) {media}, {desktop}'
    if tipo == 'ambiente':
        desktop = _max('200px', f'calc(150px * {R})')
        Wp = f'calc({C} - 28px)'
        telefono = _max(Wp, f'calc({Wp} * 0.5625 * {R})')
        return f'(max-width: 640px) {telefono}, {desktop}'
    if tipo == 'posizione':
        # Il riquadro ha le stesse proporzioni della mappa: cover non allarga.
        gap = 'clamp(40px, 6vw, 96px)'
        sinistra = f'calc({C} - 380px - {gap})'
        larga = f'calc(({sinistra} - 24px) * 1.4 / 2.4)'
        return f'(max-width: 860px) {C}, (max-width: 1000px) {sinistra}, {larga}'
    if tipo == 'card':
        # Sul computer la card arriva a 448×560 e lo scorrimento la scala a 1,2.
        telefono_w = 'min(78vw, 380px)'
        telefono = _max(telefono_w, f'calc({telefono_w} * 1.25 * {R})')
        desktop = f'calc(1.2 * {_max("448px", f"calc(560px * {R})")})'
        return f'(max-width: 899px) {telefono}, {desktop}'
    if tipo == 'card-altre':
        gap = 'clamp(16px, 2vw, 28px)'
        W = f'calc(({C} - 2 * {gap}) / 3)'
        desktop = _max(W, f'calc({W} * 1.25 * {R})')
        Wp = f'calc({C} * 0.78)'
        telefono = _max(Wp, f'calc({Wp} * 1.25 * {R})')
        return f'(max-width: 900px) {telefono}, {desktop}'
    raise ValueError(f'riquadro senza sizes: {tipo}')


def img_web(nome, alt, sizes, lazy=True, attributi='', fetchpriority='', srcset=True):
    voce = _voce(nome)
    if srcset:
        att = [
            f'src="{html.escape(percorso(nome), quote=True)}"',
            'srcset="' + html.escape(', '.join(f"{_file(voce, v)} {v['w']}w" for v in voce['versioni']), quote=True) + '"',
            f'sizes="{html.escape(sizes, quote=True)}"',
        ]
    else:
        att = [f'src="{html.escape(percorso(nome, massima=True), quote=True)}"']
    att += [
        f'width="{voce["w"]}"',
        f'height="{voce["h"]}"',
        f'alt="{html.escape(alt, quote=True)}"',
    ]
    if fetchpriority:
        att.append(f'fetchpriority="{html.escape(fetchpriority, quote=True)}"')
    if lazy:
        att.append('loading="lazy"')
    att.append('decoding="async"')
    extra = attributi.strip()
    if extra:
        att.append(extra)
    return '<img ' + ' '.join(att) + '>'
