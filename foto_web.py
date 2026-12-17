"""Tag <img> delle versioni WebP. I nomi dei file si leggono dal manifest.

    img_web(nome, alt, sizes, lazy=True, attributi='', fetchpriority='')
    percorso(nome, massima=False)

src è la versione più grande con larghezza reale fino a 1600 px.
Il srcset elenca solo le versioni che esistono, con la larghezza vera.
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


def img_web(nome, alt, sizes, lazy=True, attributi='', fetchpriority=''):
    voce = _voce(nome)
    att = [
        f'src="{html.escape(percorso(nome), quote=True)}"',
        'srcset="' + html.escape(', '.join(f"{_file(voce, v)} {v['w']}w" for v in voce['versioni']), quote=True) + '"',
        f'sizes="{html.escape(sizes, quote=True)}"',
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
