"""Catalogo dei testi traducibili, letto dalle pagine italiane.

Uso:  python3 lingue.py estrai

Legge le pagine elencate in lingue/config.json e aggiorna lingue/en.json e
lingue/de.json. La chiave è il testo italiano, il valore la traduzione.
I testi già tradotti restano. Quelli nuovi entrano vuoti. Quelli che non
compaiono più nelle pagine restano nel file e vengono solo segnalati.

In una frase restano solo i tag di formattazione: em, strong, b, i, u, small,
br, a. Span, svg, img e ogni altro elemento sono un confine: il testo prima e
dopo si traduce a parte. Gli elementi con data-stagione diventano {{nome}}.
"""
import html as html_lib
import json
import re
import sys
import unicodedata
from html.parser import HTMLParser
from pathlib import Path

QUI = Path(__file__).parent
CONFIG = QUI / 'lingue' / 'config.json'
FORMATTAZIONE = {'em', 'strong', 'b', 'i', 'u', 'small', 'br', 'a'}
SALTA = {'script', 'style', 'noscript'}
VUOTI = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
TELEFONO = re.compile(r'\+?\d[\d\s().-]{5,}\d$')
CORTE = {'a', 'e', 'è', 'é', 'i', 'o'}
EMAIL = re.compile(r'[^\s@]+@[^\s@]+\.[^\s@]+$')
PERCORSO = re.compile(r'(https?:|mailto:|tel:)\S+$|[\w./-]+\.(?:html|jpg|jpeg|png|webp|svg|pdf|mp4|css|js)$', re.I)


class Nodo:
    def __init__(self, tag, attrs):
        self.tag = tag
        self.attrs = attrs
        self.figli = []


class Albero(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.radice = Nodo('documento', {})
        self.pila = [self.radice]

    def handle_starttag(self, tag, attrs):
        nodo = Nodo(tag, {k: (v if v is not None else '') for k, v in attrs})
        self.pila[-1].figli.append(nodo)
        if tag not in VUOTI:
            self.pila.append(nodo)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        for i in range(len(self.pila) - 1, 0, -1):
            if self.pila[i].tag == tag:
                del self.pila[i:]
                return

    def handle_data(self, data):
        self.pila[-1].figli.append(data)


def spazio(testo):
    return re.sub(r'\s+', ' ', testo)


def semplice(testo):
    testo = re.sub(r'<[^>]+>', '', testo)
    testo = re.sub(r'\{\{[^}]+\}\}', '', testo)
    return spazio(testo).strip()


def lettera(carattere):
    return unicodedata.category(carattere).startswith('L')


def ha_parola(testo):
    """Almeno due lettere di fila. «m²» e «i» non contano; «minuti» e «Sì» sì."""
    n = 0
    for carattere in semplice(testo):
        if lettera(carattere):
            n += 1
            if n >= 2:
                return True
        else:
            n = 0
    return False


def solo_contatto(testo):
    t = semplice(testo)
    if not t:
        return True
    if EMAIL.fullmatch(t) or TELEFONO.fullmatch(t) or PERCORSO.fullmatch(t):
        return True
    return False


def tieni(testo, *, esatto=False):
    if not esatto:
        testo = spazio(testo).strip()
    if not testo or not ha_parola(testo) or solo_contatto(testo):
        return None
    return testo


def stagione(nodo):
    return nodo.attrs.get('data-stagione', '')


def ha_contenuto(nodo):
    if stagione(nodo) or nodo.tag == 'br':
        return True
    for figlio in nodo.figli:
        if isinstance(figlio, str) and spazio(figlio).strip():
            return True
        if not isinstance(figlio, str) and ha_contenuto(figlio):
            return True
    return False


def inline(nodo):
    if stagione(nodo):
        return True
    if nodo.tag not in FORMATTAZIONE:
        return False
    # Un <i> o <b> vuoto è un segnaposto grafico, non formattazione del testo.
    if nodo.tag != 'br' and not ha_contenuto(nodo):
        return False
    for figlio in nodo.figli:
        if not isinstance(figlio, str) and not inline(figlio):
            return False
    return True


def serializza(nodo):
    nome = stagione(nodo)
    if nome:
        return '{{' + nome + '}}'
    if nodo.tag == 'br':
        return '<br>'
    interno = ''.join(spazio(f) if isinstance(f, str) else serializza(f) for f in nodo.figli)
    if nodo.tag == 'a':
        href = html_lib.escape(nodo.attrs.get('href', ''), quote=True)
        return f'<a href="{href}">{interno}</a>'
    return f'<{nodo.tag}>{interno}</{nodo.tag}>'


def attributi(nodo, destinazione):
    for nome in ('alt', 'title', 'aria-label', 'placeholder'):
        valore = tieni(nodo.attrs.get(nome, ''))
        if valore:
            destinazione.append(valore)
    if nodo.tag == 'meta' and nodo.attrs.get('name') == 'description':
        valore = tieni(nodo.attrs.get('content', ''))
        if valore:
            destinazione.append(valore)
    suffisso = nodo.attrs.get('data-suffisso', '')
    if suffisso and ha_parola(suffisso):
        destinazione.append(suffisso)


def attributi_dentro(nodo, destinazione):
    attributi(nodo, destinazione)
    for figlio in nodo.figli:
        if not isinstance(figlio, str):
            attributi_dentro(figlio, destinazione)


def visita(nodo):
    if nodo.tag in SALTA:
        return []
    trovati = []
    attributi(nodo, trovati)
    buffer = []

    def chiudi():
        frase = tieni(''.join(buffer))
        buffer.clear()
        if frase:
            trovati.append(frase)

    for figlio in nodo.figli:
        if isinstance(figlio, str):
            buffer.append(spazio(figlio))
        elif inline(figlio):
            attributi_dentro(figlio, trovati)
            buffer.append(serializza(figlio))
        else:
            chiudi()
            trovati.extend(visita(figlio))
    chiudi()
    return trovati


def pagine():
    config = json.loads(CONFIG.read_text(encoding='utf-8'))
    return [(id_, voce['file']) for id_, voce in config['pagine'].items()]


def conta_parole(testo):
    n = 0
    lettere = []

    def chiudi():
        nonlocal n
        if len(lettere) >= 2 or (len(lettere) == 1 and lettere[0].casefold() in CORTE):
            n += 1
        lettere.clear()

    for carattere in semplice(testo):
        if lettera(carattere):
            lettere.append(carattere)
        elif carattere in "'’" and lettere:
            continue
        else:
            chiudi()
    chiudi()
    return n


def carica(percorso):
    if not percorso.exists():
        return {}
    dati = json.loads(percorso.read_text(encoding='utf-8'))
    if not isinstance(dati, dict):
        raise SystemExit(f'{percorso.name} non è un oggetto JSON')
    return {k: v if isinstance(v, str) else '' for k, v in dati.items()}


def scrivi(percorso, dati):
    percorso.write_text(json.dumps(dati, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def unisci(vecchio, ordine, presenti):
    nuovo = {}
    for chiave in vecchio:
        if chiave in presenti:
            nuovo[chiave] = vecchio[chiave]
    for chiave in ordine:
        if chiave not in nuovo:
            nuovo[chiave] = vecchio.get(chiave, '')
    assenti = []
    for chiave in vecchio:
        if chiave not in presenti:
            nuovo[chiave] = vecchio[chiave]
            assenti.append(chiave)
    return nuovo, assenti


def estrai():
    per_pagina = {}
    ordine = []
    visti = set()
    dove = {}
    for id_, file in pagine():
        percorso = QUI / file
        if not percorso.exists():
            raise SystemExit(f'Manca la pagina {file}')
        parser = Albero()
        parser.feed(percorso.read_text(encoding='utf-8'))
        parser.close()
        testi = visita(parser.radice)
        unici = []
        gia = set()
        for testo in testi:
            dove.setdefault(testo, set()).add(id_)
            if testo not in gia:
                gia.add(testo)
                unici.append(testo)
            if testo not in visti:
                visti.add(testo)
                ordine.append(testo)
        per_pagina[file] = unici

    presenti = set(ordine)
    assenti = []
    for lingua in ('en', 'de'):
        percorso = QUI / 'lingue' / f'{lingua}.json'
        nuovo, mancanti = unisci(carica(percorso), ordine, presenti)
        scrivi(percorso, nuovo)
        assenti = mancanti

    print('Testi per pagina')
    for file, testi in per_pagina.items():
        print(f'  {file:<36} {len(testi):4}')
    ripetuti = [(t, sorted(dove[t])) for t in ordine if len(dove[t]) > 1]
    print(f'\nRipetuti: {len(ripetuti)} (si traducono una volta sola)')
    for testo, ids in ripetuti:
        breve = testo.replace('\n', ' ')
        if len(breve) > 90:
            breve = breve[:87] + '...'
        print(f'  {len(ids):2}  {breve}')
    parole = sum(conta_parole(t) for t in ordine)
    print(f'\nParole da tradurre: {parole}')
    print(f'Testi nel catalogo: {len(ordine)}')
    if assenti:
        print(f'\nNon più nelle pagine: {len(assenti)}')
        for testo in assenti:
            print(f'  {testo}')
    else:
        print('Non più nelle pagine: 0')


def main():
    if len(sys.argv) != 2 or sys.argv[1] != 'estrai':
        print('Uso: python3 lingue.py estrai', file=sys.stderr)
        sys.exit(2)
    estrai()


if __name__ == '__main__':
    main()
