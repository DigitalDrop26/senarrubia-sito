"""FAQ del sito: genera faq.html e il blocco FAQ della pagina Piazzole.
Fonte: «FAQ testi (in approvazione al cliente).docx» (Downloads/02.12 - Roberta, 2/12/2026).
Si modificano SOLO i testi qui sotto, poi:  python3 genera-faq.py
Sintassi nei testi: [testo](link) = link; {{nota}} = segnaposto «da avere» (dato mancante)."""
import re, html, pathlib

QUI = pathlib.Path(__file__).parent
WA, TEL, MAIL = 'https://wa.me/393456191288', 'tel:+390783809011', 'mailto:booking@senarrubia.com'

FAQ = [
 ('prenotazione', 'Prenotazione e prezzi', 'casa-mobile', [
  ('Quando apre il campeggio S’Ena Arrubia nel 2027?', 'La stagione 2027 parte il {{data di apertura da inserire}} e prosegue fino a {{data di chiusura da inserire}}. Le date esatte di apertura e chiusura sono sempre aggiornate in [home](index.html), insieme alle [offerte](offerte.html) della stagione.'),
  ('Come posso prenotare una casa mobile o una piazzola?', 'Puoi prenotare online dal pulsante [Verifica disponibilità](@motore), scegliendo date e numero di ospiti. Se preferisci, scrivici su WhatsApp al [+39 345 6191288](%s), chiama il [+39 0783 809011](%s) o manda una email a [booking@senarrubia.com](%s).' % (WA, TEL, MAIL)),
  ('Conviene prenotare dal sito ufficiale?', 'Sì. Sul sito trovi le offerte riservate e per qualsiasi richiesta parli direttamente con noi.'),
  ('Ci sono offerte per chi prenota in anticipo o in bassa stagione?', 'Sì. Periodi e condizioni aggiornati sono nella pagina [Offerte](offerte.html).'),
  ('Che differenza c’è tra tariffa rimborsabile e non rimborsabile?', 'Con la tariffa rimborsabile puoi cancellare secondo le condizioni della tariffa scelta, che vedi prima di confermare. La non rimborsabile costa meno, ma se annulli il soggiorno non viene rimborsato.'),
  ('Le offerte si possono sommare?', 'No, le offerte non si sommano tra loro. Il sistema di prenotazione applica in automatico quella valida per le tue date.'),
  ('Cosa è compreso nel prezzo?', 'La piscina è compresa nella tariffa, come l’uso degli spazi comuni del campeggio. Cosa include ogni sistemazione lo trovi nella pagina [Sistemazioni](sistemazioni.html), alla voce «Cosa è compreso, e cosa no».'),
  ('C’è la tassa di soggiorno?', 'Come prevista dal Comune di Arborea, la tassa di soggiorno è indicata nel riepilogo della prenotazione, così sai fin da subito quanto spendi.'),
 ]),
 ('arrivo', 'Arrivo, partenza e regole', 'reception', [
  ('A che ora si arriva e si parte?', 'Nelle case mobili e nelle tende si arriva dalle 16:30 alle 20:00 e si lascia l’alloggio entro le 10:30. In piazzola puoi arrivare durante l’orario di apertura e partire entro le 12:00. Tutti i dettagli sono in [Info utili, alla sezione Arrivo e partenza](info-utili.html#arrivo).'),
  ('Posso lasciare l’alloggio più tardi?', 'Sì, se c’è disponibilità, puoi restare fino alle 18:00 con un supplemento di 30 €. Chiedilo in reception il giorno prima della partenza.'),
  ('Cosa succede se arrivo in ritardo?', 'Avvisaci su [WhatsApp](%s) o per [telefono](%s), così ci organizziamo. Se non arrivi entro le 12:00 del giorno dopo la data prenotata, la prenotazione può essere annullata.' % (WA, TEL)),
  ('Cosa serve all’arrivo?', 'Un documento d’identità valido per ogni persona, perché tutti vanno registrati. Ricevi un braccialetto da tenere per tutto il soggiorno. Per le case mobili è prevista una cauzione di 100 €, restituita alla partenza.'),
  ('Si può girare in auto nel campeggio?', 'No. L’auto entra solo per scaricare all’arrivo e caricare alla partenza, a passo d’uomo, poi resta nel parcheggio interno. Dentro il campeggio ci si muove a piedi o in bicicletta. Trovi tutto in [Info utili, alla sezione Auto e circolazione](info-utili.html#auto).'),
 ]),
 ('sistemazioni', 'Sistemazioni', 'tenda-lodge', [
  ('Le case mobili hanno l’aria condizionata?', 'Le dotazioni cambiano da casa a casa: nella scheda di ogni [sistemazione](sistemazioni.html) trovi l’elenco completo, aria condizionata compresa.'),
  ('Biancheria da letto e asciugamani sono inclusi?', 'Trovi cosa è incluso e cosa no nella pagina [Sistemazioni](sistemazioni.html), alla voce «Cosa è compreso, e cosa no». Per la piscina ricordati di portare telo e cuffia da casa.'),
  ('Le case mobili hanno una veranda?', 'Sì, tutte le case hanno una veranda esterna con cancelletto di sicurezza, comoda anche per chi viaggia con bambini piccoli o con il cane.'),
  ('Posso cambiare alloggio durante il soggiorno?', 'Sì, se c’è disponibilità. Paghi l’eventuale differenza di tariffa più 40 € per le pulizie.'),
 ]),
 ('piazzole', 'Piazzole', 'camper-roulotte', [
  ('Che misure hanno le piazzole?', 'Le piazzole sono di tre misure, S, M e L, in base all’ingombro del mezzo: dalla tenda piccola al camper oltre i 7 metri, fino alla roulotte con veranda o con l’auto accanto. Nella pagina [Piazzole](piazzole.html) trovi la misura giusta per come viaggi.'),
  ('Le piazzole hanno la corrente elettrica?', 'Sì, la maggior parte ha l’allaccio a 220 V e 6 ampere, da attivare in reception. Si collega un apparecchio per presa, con cavi che non ostruiscono i passaggi.'),
  ('Le piazzole sono all’ombra?', 'Sì, quasi tutte sono in pineta, con fondo sabbioso e l’ombra dei pini. Alcune zone sono davanti all’oasi, altre vicino alla piscina e alla spiaggia.'),
  ('Quali servizi ci sono per chi viaggia in camper o in tenda?', 'C’è il camper service, con carico dell’acqua, scarico e svuotamento del WC chimico. Nei due blocchi di servizi igienici le docce calde sono gratuite, e ci sono lavatoi per stoviglie e bucato.'),
  ('Posso scegliere la piazzola?', 'La piazzola viene assegnata da noi, e all’arrivo ti accompagniamo. Quando chiedi il preventivo indicaci date, mezzo e preferenze: teniamo conto delle tue richieste in base alla disponibilità.'),
  ('C’è un soggiorno minimo in piazzola?', 'In alcuni periodi, come Ferragosto, può essere richiesto un soggiorno minimo. Te lo indichiamo nel preventivo.'),
 ]),
 ('servizi', 'Servizi, piscina e animazione', 'piscina', [
  ('C’è un ristorante nel campeggio?', 'Sì, c’è un ristorante pizzeria con cucina del territorio di Arborea, piatti di terra e di mare e pizze. Ci sono sempre opzioni vegetariane e vegane, e la sala è climatizzata. Per più informazioni visita la pagina [Servizi, nella sezione Ristorante e pizzeria](servizi.html#ristorante).'),
  ('Si può fare la spesa senza uscire dal campeggio?', 'Sì, nel [minimarket](servizi.html#minimarket) trovi pane, frutta, carne, formaggi, prodotti base e per l’igiene. Per una spesa più grande ci sono supermercati a pochi chilometri.'),
  ('C’è il Wi-Fi?', 'Sì, il Wi-Fi è gratuito al bar e al chiosco della piscina.'),
  ('Il campeggio ha la piscina?', 'Sì, c’è una piscina semi-olimpionica all’aperto, di 25 × 10 metri, compresa nella tariffa. In estate ci sono anche lezioni di acquafitness a ritmo di musica. Orari e regole sono in [Info utili, alla sezione Piscina](info-utili.html#piscina).'),
  ('C’è l’animazione per bambini?', 'Sì, in estate c’è il mini club per i bambini dai 6 anni, con giochi e attività. La sera ci sono spettacoli e serate a tema nella zona davanti alla piscina. Per i più piccoli c’è anche il parco giochi, riservato ai bambini sotto i 12 anni. Per orari e dettagli visita la pagina [Servizi, nella sezione Animazione](servizi.html#animazione).'),
  ('Che sport si possono fare nel campeggio?', 'C’è un campo da calcetto in erba e un campo da beach volley, dove si gioca anche a beach tennis. Campi e parco giochi chiudono alle 21:30. In estate l’animazione propone anche acquafitness in piscina.'),
 ]),
 ('cane', 'Vacanza con il cane', 'area-cani', [
  ('Posso portare il cane al campeggio S’Ena Arrubia?', 'Sì, il cane è il benvenuto sia nelle case mobili sia in piazzola. Tutte le verande hanno il cancelletto di sicurezza, così può stare fuori con te in tranquillità.'),
  ('C’è una spiaggia per cani vicino al campeggio?', 'Sì, c’è una dog beach, con una doccia per cani all’uscita. In pineta, a circa 500 metri, c’è anche una dog area recintata e all’ombra.'),
  ('Dove non può entrare il cane?', 'Il cane non può entrare nei servizi igienici comuni, nell’area della piscina e al solarium. Le regole complete sono in [Info utili, alla sezione Animali](info-utili.html#animali).'),
  ('Ci sono costi o limiti per il cane?', 'Le condizioni per gli animali, compresi eventuali supplementi, sono indicate quando prenoti. Il cane deve avere il microchip e il libretto veterinario, che possono essere richiesti all’arrivo. Senza documenti l’ingresso può essere negato.'),
 ]),
 ('dintorni', 'Mare, posizione e dintorni', 'bird-watching', [
  ('Quanto dista il mare dal campeggio?', 'Il mare è a pochi passi: attraversi la pineta e sei sulla lunga spiaggia di sabbia della Marina di Arborea, proprio davanti al campeggio. Sulla spiaggia c’è anche un tratto dedicato ai cani.'),
  ('Dove si trova il campeggio S’Ena Arrubia?', 'Siamo in Strada 29 Ovest ad Arborea, in provincia di Oristano, sulla costa ovest della Sardegna. Il campeggio è in pineta, accanto all’Oasi di S’Ena Arrubia.'),
  ('Come si arriva al campeggio?', 'Si arriva facilmente in auto, moto, camper o bicicletta: imposta il navigatore su Strada 29 Ovest, Arborea. Se arrivi in nave, nella pagina [Traghetti](traghetti.html) trovi compagnie e tratte per la Sardegna.'),
  ('Cosa si può vedere vicino al campeggio?', 'A piedi, tra i sentieri nel verde, raggiungi l’Oasi di S’Ena Arrubia, con lo stagno dei fenicotteri. In poco tempo arrivi anche nel Sinis, sulla Costa Verde e a Oristano.'),
  ('Il campeggio è adatto alle famiglie con bambini?', 'Sì. Ci sono il parco giochi per i bambini sotto i 12 anni, il mini club in estate dai 6 anni, la piscina e il mare raggiungibile a piedi. Le case hanno la veranda con il cancelletto.'),
 ]),
]

PIU = '<svg class="ic" aria-hidden="true"><use href="assets/icone/sistemazione.svg#piu"/></svg>'

def testo(s):
    def link(m):
        t, h = m.group(1), m.group(2)
        if h == '@motore': return '<a data-motore href="#" target="_blank" rel="noopener">%s</a>' % t
        est = ' target="_blank" rel="noopener"' if h.startswith('https://wa.me') else ''
        return '<a href="%s"%s>%s</a>' % (h, est, t)
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, s)
    return re.sub(r'\{\{([^}]+)\}\}', r'<span class="nota-bozza">\1</span>', s)

def domande(lista, ind='        '):
    return '\n'.join('%s<details class="esteso faq"><summary>%s %s</summary><div class="esteso__testo"><p>%s</p></div></details>' % (ind, d, PIU, testo(r)) for d, r in lista)

# ------------------------------------------------------------ faq.html
indice = '\n'.join('      <a href="#%s"><img src="assets/icone/%s.svg" alt="">%s</a>' % (i, ic, t) for i, t, ic, _ in FAQ)
gruppi = '\n\n'.join('''      <section class="regola" id="%s" aria-labelledby="t-%s">
        <div class="regola__testa"><img src="assets/icone/%s.svg" alt=""><div><h2 id="t-%s">%s</h2></div></div>
        <div class="faq-lista">
%s
        </div>
      </section>''' % (i, i, ic, i, t, domande(l)) for i, t, ic, l in FAQ)

pagina = '''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Domande frequenti · S'Ena Arrubia Camping Village</title>
<meta name="description" content="Le domande frequenti sul campeggio S’Ena Arrubia: prenotazione e prezzi, arrivo e partenza, sistemazioni, piazzole, servizi, vacanza con il cane, mare e dintorni.">
<meta name="robots" content="noindex">
<!-- BOZZA V2 · GENERATA da genera-faq.py: non modificare qui, modifica i testi nello script.
     Testi «FAQ testi (in approvazione al cliente).docx», 2/12/2026: ancora da approvare. -->
<link rel="icon" href="assets/brand/pittogramma-ufficiale.svg">
<link rel="stylesheet" href="assets/css/tokens.css">
<link rel="stylesheet" href="assets/css/sito.css">
<link rel="stylesheet" href="css/v2.css">
</head>
<body class="pagina-chiara">
<div data-testata></div>

<main>
  <section class="contenitore" style="padding-top:calc(var(--testata-h) + 36px);padding-bottom:clamp(40px,5vw,64px)">
    <nav class="briciole" aria-label="Sei qui" style="color:var(--se-fg-muted)"><a href="index.html">Home</a><span aria-hidden="true">/</span><span>Domande frequenti</span></nav>
    <p class="occhiello">Domande frequenti</p>
    <h1 class="titolo-xl" data-righe style="margin-bottom:12px">Tutto quello che ci chiedete, <em>in un posto solo</em></h1>
    <p class="sotto-titolo">Non trovi la risposta? Scrivici su <a href="%(WA)s" target="_blank" rel="noopener">WhatsApp</a> o chiamaci al <a href="%(TEL)s">+39 0783 809011</a>.</p>
    <p style="margin-top:16px"><span class="nota-bozza">Testi in approvazione al cliente</span></p>
  </section>

  <div class="contenitore regole-layout" style="padding-bottom:clamp(80px,10vw,140px)">
    <nav class="indice" aria-label="Argomenti" id="indice">
%(indice)s
    </nav>

    <div>
%(gruppi)s
    </div>
  </div>
</main>

<div data-piede></div>

<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/ScrollTrigger.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/SplitText.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js"></script>
<script src="js/dati.js"></script>
<script src="js/sito.js"></script>
<script>
(function () {
  document.querySelectorAll('[data-motore]').forEach(a => { a.href = MOTORE.link(); });
  // indice: evidenzia l'argomento in vista, scorrimento morbido (come Info utili)
  const voci = [...document.querySelectorAll('#indice a')];
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) voci.forEach(a => a.classList.toggle('is-attivo', a.hash === '#' + e.target.id)); }), { rootMargin: '-30%% 0px -60%% 0px' });
  document.querySelectorAll('.regola').forEach(s => io.observe(s));
  voci.forEach(a => a.addEventListener('click', e => { if (!window.lenis) return; e.preventDefault(); lenis.scrollTo(a.hash, { offset: -110 }); history.replaceState(null, '', a.hash); }));
  document.querySelectorAll('details').forEach(d => d.addEventListener('toggle', () => window.ScrollTrigger?.refresh()));
  if (location.hash && window.lenis) setTimeout(() => lenis.scrollTo(location.hash, { offset: -110, immediate: true }), 300);
})();
</script>
</body>
</html>
''' % dict(WA=WA, TEL=TEL, indice=indice, gruppi=gruppi)
(QUI / 'faq.html').write_text(pagina)

# ------------------------------------------------------------ blocco in piazzole.html («Compare anche in: Piazzole»)
p = QUI / 'piazzole.html'; t = p.read_text()
blocco = '''  <!-- FAQ:INIZIO · generato da genera-faq.py -->
  <section class="sezione" aria-labelledby="t-faq-piaz">
    <div class="contenitore faq-blocco">
      <div>
        <p class="occhiello">Domande frequenti</p>
        <h2 class="titolo-l" id="t-faq-piaz" data-righe>Le domande <em>sulle piazzole</em></h2>
        <a class="link-freccia" href="faq.html">Tutte le domande frequenti <svg class="ic"><use href="assets/icone/sistemazione.svg#freccia"/></svg></a>
      </div>
      <div class="faq-lista">
%s
      </div>
    </div>
  </section>
  <!-- FAQ:FINE -->
''' % domande([l for i, _, _, l in FAQ if i == 'piazzole'][0])
if '<!-- FAQ:INIZIO' in t:
    t = re.sub(r'  <!-- FAQ:INIZIO.*?<!-- FAQ:FINE -->\n', lambda m: blocco, t, flags=re.S)
else:
    t = t.replace('  <section class="sezione sezione--cotto" aria-labelledby="t-prev">', blocco + '\n  <section class="sezione sezione--cotto" aria-labelledby="t-prev">', 1)
p.write_text(t)
print('faq.html + blocco piazzole:', sum(len(l) for *_, l in FAQ), 'domande')
