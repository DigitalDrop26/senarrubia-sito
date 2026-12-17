/* Alloggi di S'Ena Arrubia.
   V2: aggiunti bagno, stagione, compreso/escluso, piazzole, zone, offerte.
   Dati presi dalle schede del sito attuale (senarrubia.com/sistemazioni/…, novembre 2026).
   Il filtro e le schede leggono solo da qui: per aggiungere o correggere un alloggio si tocca questo file. */

window.ALLOGGI = [
  {
    id: 'mirto', motore: 71, bagno: 'Bagno con doccia e lavabo, WC in un ambiente a parte', nome: 'Casa mobile Mirto', tipo: 'casa', pagina: 'casa-mobile-mirto',
    foto: 'camping-village-sena-arrubia-casa-mirto-esterno-01', alt: 'Casa Mirto: esterno in pineta',
    foto2: 'camping-village-sena-arrubia-casa-mirto-cucina-01', alt2: 'Casa Mirto: cucina e zona pranzo',
    persone: 5, mq: 26, camere: 2,
    letti: 'Matrimoniale, 2 singoli e divano letto',
    frase: 'Soggiorno con divano letto, due camere e WC in un ambiente separato dal bagno.',
    tratti: { clima: true, wcSeparato: true, verandaCoperta: false, castello: false, divanoLetto: true, freezer: false },
    veranda: 'In legno, parzialmente coperta',
    frigo: 'grande con freezer altezza 140 cm',
  },
  {
    // Giglio (4/12/2026, testo del cliente): due case non identiche vendute come una tipologia. Manca l'ID sul motore.
    id: 'giglio', motore: null, zona: 300, bagno: 'Bagno con WC, doccia e lavabo', nome: 'Casa mobile Giglio', tipo: 'casa', pagina: 'casa-mobile-giglio',
    foto: 'camping-village-sena-arrubia-casa-giglio-esterno-01', alt: 'Casa Giglio: esterno con veranda in pineta',
    foto2: 'camping-village-sena-arrubia-casa-giglio-zona-giorno-01', alt2: 'Casa Giglio: zona giorno con cucina',
    persone: 4, mq: 26, camere: 2,
    letti: 'Matrimoniale e 2 singoli',
    frase: 'Camera matrimoniale, cameretta con due letti singoli e veranda in parte coperta.',
    tratti: { clima: true, wcSeparato: false, verandaCoperta: false, castello: false, divanoLetto: false, freezer: false },
    veranda: 'Semicoperta',
    frigo: 'grande con freezer altezza 140 cm',
  },
  {
    id: 'sunset-comfort', motore: 50, bagno: 'Bagno privato con WC, doccia e lavabo', nome: 'Casa mobile Sunset Comfort', tipo: 'casa', pagina: 'casa-mobile-sunset-comfort',
    foto: 'camping-village-sena-arrubia-sunset-comfort-esterno-01', alt: 'Sunset Comfort: esterno con veranda',
    foto2: 'camping-village-sena-arrubia-sunset-comfort-zona-giorno-01', alt2: 'Sunset Comfort: zona giorno',
    persone: 5, mq: 24, camere: 2,
    letti: 'Matrimoniale, 2 singoli e letto a soppalco',
    frase: 'Camera matrimoniale e cameretta con due letti singoli e un letto a soppalco.',
    tratti: { clima: true, wcSeparato: false, verandaCoperta: true, castello: false, divanoLetto: false, freezer: false },
    veranda: 'Coperta',
    frigo: 'medio con ghiacciaia altezza 80 cm',
  },
  {
    id: 'sunset-comfort-plus', motore: 56, bagno: 'Bagno privato con WC, doccia e lavabo', nome: 'Casa mobile Sunset Comfort Plus', tipo: 'casa', pagina: 'casa-mobile-sunset-comfort-plus',
    foto: 'camping-village-sena-arrubia-sunset-comfort-plus-esterno-01', alt: 'Sunset Comfort Plus: esterno sotto il pino',
    foto2: 'camping-village-sena-arrubia-sunset-comfort-plus-cucina-01', alt2: 'Sunset Comfort Plus: cucina',
    persone: 6, mq: 30, camere: 3,
    letti: 'Matrimoniale, 2 singoli e letto a castello',
    frase: 'Tre camere e una veranda coperta di 18 m².',
    tratti: { clima: true, wcSeparato: false, verandaCoperta: true, castello: true, divanoLetto: false, freezer: false },
    veranda: 'Coperta, 18 m²',
    frigo: 'grande con freezer altezza 140 cm',
  },
  {
    id: 'fenicottero', motore: 91, bagno: 'Bagno diviso in due: doccia e lavabo da una parte, WC dall’altra', nome: 'Casa mobile Fenicottero', tipo: 'casa', pagina: 'casa-mobile-fenicottero',
    foto: 'camping-village-sena-arrubia-casa-fenicottero-esterno-01', alt: 'Casa Fenicottero: casa mobile con veranda in pineta',
    foto2: 'camping-village-sena-arrubia-casa-fenicottero-zona-giorno-01', alt2: 'Casa Fenicottero: zona giorno',
    persone: 6, mq: 34, camere: 3,
    letti: 'Matrimoniale e 4 singoli',
    frase: 'Zona giorno di 15 m², tre camere e bagno diviso in due ambienti.',
    tratti: { clima: true, wcSeparato: true, verandaCoperta: true, castello: false, divanoLetto: false, freezer: true },
    veranda: 'In legno, coperta',
    frigo: 'grande con freezer altezza 140 cm',
    inTariffa: [['tv', 'TV', ''], ['wifi', 'Wi-Fi', '']],
  },
  {
    id: 'fenicottero-plus', motore: 94, bagno: 'Bagno diviso in due: doccia e lavabo da una parte, WC dall’altra', nome: 'Casa mobile Fenicottero Plus', tipo: 'casa', pagina: 'casa-mobile-fenicottero-plus',
    foto: 'camping-village-sena-arrubia-casa-fenicottero-plus-esterno-02', alt: 'Fenicottero Plus: esterno con veranda coperta',
    foto2: 'camping-village-sena-arrubia-casa-fenicottero-plus-zona-giorno-02', alt2: 'Fenicottero Plus: zona giorno luminosa',
    persone: 6, mq: 36.4, camere: 3,
    letti: 'Matrimoniale e 4 singoli',
    frase: 'La più grande: zona giorno di 17,5 m², tre camere e bagno diviso in due ambienti.',
    tratti: { clima: true, wcSeparato: true, verandaCoperta: true, castello: false, divanoLetto: false, freezer: true },
    veranda: 'In legno, coperta',
    frigo: 'grande con freezer altezza 140 cm',
    inTariffa: [['tv', 'TV', ''], ['wifi', 'Wi-Fi', '']],
  },
  {
    id: 'tenda-safari', motore: 105, bagno: 'Bagno privato con doccia, WC e lavabo', nome: 'Tenda Lodge Safari', tipo: 'tenda', pagina: 'tenda-lodge-safari',
    foto: 'camping-village-sena-arrubia-tenda-safari-esterno-01', alt: 'Tenda Safari: esterno tra i pini',
    foto2: 'camping-village-sena-arrubia-tenda-safari-veranda-02', alt2: 'Tenda Safari: ingresso e veranda in legno',
    persone: 5, mq: 27, camere: 2,
    letti: 'Matrimoniale, singolo e letto a castello',
    frase: 'I comfort di una casa per chi ama la vita all’aria aperta. Ingresso con chiusura a zip.',
    tratti: { clima: false, wcSeparato: false, verandaCoperta: false, castello: true, divanoLetto: false, freezer: false },
    veranda: 'Spazio esterno con tavolo e sedie',
    frigo: 'grande con freezer altezza 140 cm',
  },
  {
    id: 'tenda-oasi', motore: 5, bagno: 'Bagno privato con doccia, WC e lavabo', nome: 'Tenda Lodge Oasi', tipo: 'tenda', pagina: 'tenda-lodge-oasi',
    foto: 'camping-village-sena-arrubia-tenda-oasi-esterno-01', alt: 'Tenda Oasi: veranda con bicicletta sotto il pino',
    foto2: 'camping-village-sena-arrubia-tenda-oasi-cucina-01', alt2: 'Tenda Oasi: cucina e zona pranzo',
    persone: 5, mq: 27, camere: 2,
    letti: 'Matrimoniale, singolo e letto a castello',
    frase: 'L’atmosfera del campeggio, chiusa a chiave, con ombrellone, tavolo e sedie fuori.',
    tratti: { clima: false, wcSeparato: false, verandaCoperta: false, castello: true, divanoLetto: false, freezer: false },
    veranda: 'Spazio esterno con ombrellone, tavolo e sedie',
    frigo: 'grande con freezer altezza 140 cm',
  },
];

/* Motore di prenotazione MyGuestCare (Mycomp): non si cambia, ci si collega con un link.
   Parametri verificati sul motore il 9/11/2026 (vedi documentazione/integrazione-myguestcare/).
   prodotto = ID dell'alloggio sul motore (campo `motore` in ALLOGGI): diventa
   productsel e mette quell'alloggio per primo nei risultati (verificato il 13/11/2026). */
window.MOTORE = {
  url: 'https://booking.senarrubia.com/.eshop',
  cliente: 'senaarrubia',
  preventivo: 'https://www.senarrubia.com/richiesta-disponibilita/',
  link({ arrivo, partenza, adulti = 2, bambini = 0, eta = [], prodotto } = {}) {
    const lingue = { it: 1, en: 2, fr: 3, de: 4, es: 5 };
    const p = new URLSearchParams({
      idcliente: this.cliente, idvendor: '1', orderBy: '2', fast: '1', invcart: '1',
      lang: String(lingue[(document.documentElement.lang || 'it').slice(0, 2)] || 1),
    });
    if (arrivo && partenza) {
      const it = v => v.split('-').reverse().join('/');
      p.set('arrivo', it(arrivo)); p.set('partenza', it(partenza)); p.set('stanze', '1');
      p.set('adulti1', adulti); p.set('bambini1', bambini);
      eta.forEach((a, j) => p.set('etabambino1' + (j + 1), a));
    }
    // productsel conta solo nella pagina risultati: servono act/alltratt/noFilterUnit come nel form del sito attuale
    if (prodotto) { p.set('act', 'result-strutture'); p.set('alltratt', '1'); p.set('noFilterUnit', '1'); p.set('productsel', prodotto); }
    return this.url + '?' + p.toString().replace(/%2F/g, '/');
  },
};

/* ---------------------------------------------------------------- V2
   Tutto quello che il cliente aggiorna ogni stagione sta qui sotto.
   daConfermare resta nei dati, ma non disegna più note né bordi. */

// Stagione: date ricavate dalle offerte 2026 (14/05 – 04/10). Da confermare per il 2027.
window.STAGIONE = { anno: 2027, apertura: '2027-05-13', chiusura: '2027-10-03', daConfermare: true };

// Cosa è compreso e cosa no, uguale per tutti gli alloggi (dalle schede del sito attuale e dal regolamento).
window.COMPRESO = [
  ['energia', 'Acqua, luce e gas', 'Tutti i consumi'],
  ['stoviglie', 'Angolo cottura e stoviglie', ''],
  ['coperta', 'Cuscini e coperte', 'Per tutti i posti letto'],
  ['scopa', 'Kit pulizie', 'Scopa, paletta, secchio e mocio'],
  ['img:piscina', 'Piscina e lettini', 'Fino a esaurimento'],
  ['img:parcheggio', 'Un posto auto o moto', 'Nel parcheggio interno'],
  ['img:area-spettacoli', 'Animazione diurna e serale', 'Luglio e agosto'],
  ['img:area-cani', 'Dog Area e doccia per cani', ''],
];
window.ESCLUSO = [
  ['biancheria', 'Biancheria da letto e da bagno', 'Su richiesta: set matrimoniale € 20, singolo € 10'],
  ['no', 'Teli mare e cuffia piscina', ''],
  ['no', 'Carta igienica', ''],
  ['stoviglie', 'Pulizia dell’angolo cottura', 'Se lasciato sporco, € 30'],
  ['orologio', 'Late check-out fino alle 18', '€ 30, se disponibile'],
  ['euro', 'Cauzione di € 100', 'Resa alla partenza, dopo il controllo'],
];

// Condizioni di prenotazione (dal Regolamento di soggiorno, cap. 2).
window.CONDIZIONI = [
  ['Arrivo', 'L’alloggio è pronto dalle 16:30 alle 20:00.'],
  ['Partenza', 'Entro le 10:30. Dopo, si paga anche il giorno di partenza.'],
  ['Pagamento', 'Il saldo si paga all’arrivo, al check-in.'],
  ['Cauzione', '€ 100 in contanti o carta. Si restituisce alla partenza.'],
  ['Mancato arrivo', 'Se non arrivi entro le 12:00 del giorno dopo e non avvisi, la prenotazione può essere annullata.'],
  ['Cambio alloggio', 'Se possibile: si paga l’eventuale differenza di tariffa più € 40 di pulizie.'],
  ['Documenti', 'Ogni ospite si registra con un documento e riceve un braccialetto da tenere per tutto il soggiorno.'],
  ['Foto', 'Le foto sono rappresentative: l’alloggio assegnato può differire nei dettagli.'],
];

// Piazzole S / M / L. Misure e prezzi da avere dalla struttura.
window.PIAZZOLE = [
  { id: 's', sigla: 'S', nome: 'Small', per: 'Tende canadesi e igloo, piccoli van', mezzi: ['tenda'], misure: 'tenda da 2 posti, fino a 4 metri', zone: [100, 300, 400] },
  { id: 'm', sigla: 'M', nome: 'Medium', per: 'Tende familiari, roulotte e camper fino a 8 m', mezzi: ['tenda-grande', 'roulotte', 'camper'], misure: 'da 4 a 8 metri', zone: [100, 300, 400] },
  { id: 'l', sigla: 'L', nome: 'Large', per: 'Camper o roulotte oltre gli 8 metri', mezzi: ['camper-grande', 'roulotte'], misure: 'dagli 8 metri', zone: [300, 400] },
];

// Zone della mappa A3 (colori della legenda). Distanze da misurare: per ora vuote.
window.ZONE = [
  { n: 100, nome: 'Zona 100', dove: 'Con i fenicotteri, al centro del campeggio', vicino: ['Oasi e bird watching', 'Reception', 'Ristorante e bar', 'Servizi igienici', 'Barbecue'], ospita: 'Piazzole, case mobili e tende lodge', distanze: { spiaggia: 350, piscina: 250, servizi: 50 } },
  { n: 200, nome: 'Zona 200', dove: 'Al centro del campeggio, all’ombra della pineta.', vicino: ['Lavanderia', 'Servizi igienici', 'Dog Area', 'Barbecue'], ospita: 'Case mobili e tende lodge', distanze: { spiaggia: null, piscina: null, servizi: null } },
  { n: 300, nome: 'Zona 300', dove: 'Verso il mare, la più vicina a piscina e spiaggia.', vicino: ['Piscina', 'Spiaggia', 'Area giochi bambini', 'Barbecue'], ospita: 'Piazzole, case mobili e tende lodge', distanze: { spiaggia: 180, piscina: 100, servizi: 50 } },
  { n: 400, nome: 'Zona 400', dove: 'Vicino al parcheggio interno e all’ingresso laterale.', vicino: ['Parcheggio', 'Isola ecologica', 'Camper service', 'Servizi igienici'], ospita: 'Piazzole per camper e tende', distanze: { spiaggia: 300, piscina: 150, servizi: 50 } },
];

// Offerte: testi e date del sito attuale (stagione 2026). Si aggiornano qui.
window.OFFERTE = [
  { id: 'bassa', titolo: 'Fino al 30% in bassa stagione', grande: '-30%', sotto: '7 notti · -25% con 4 notti',
    periodi: [['05-13', '06-25'], ['09-05', '10-03']], rimborsabile: true, entro: null,
    testo: 'Fino al -30% su soggiorni di almeno 7 notti, fino al -25% su soggiorni di almeno 4 notti. Per tutti gli alloggi.' },
  { id: 'notte', titolo: 'Una notte la offriamo noi', grande: '7=6', sotto: 'Su prenotazioni Standard',
    periodi: [['06-26', '07-30'], ['08-28', '09-04']], rimborsabile: true, entro: null,
    testo: 'Prenota almeno 7 notti: una te la regaliamo. Per tutti gli alloggi.' },
  { id: 'anticipo', titolo: 'Prenota prima', grande: '-20%', sotto: 'Minimo 7 notti',
    periodi: [['06-26', '09-04']], rimborsabile: false, entro: '28 febbraio',
    testo: 'Soggiorni di almeno 7 notti tra il 26 giugno e il 4 settembre, prenotati entro il 28 febbraio.' },
  { id: 'agosto', titolo: 'Agosto flessibile, -10%', grande: '-10%', sotto: 'Minimo 7 notti',
    periodi: [['07-31', '08-27']], rimborsabile: true, entro: '28 febbraio',
    testo: 'Soggiorni di almeno 7 notti tra il 31 luglio e il 27 agosto, con la libertà di cambiare idea.' },
];

// Documenti scaricabili. Quelli senza url vanno chiesti alla struttura.
// data-radice è "" in italiano e "../" in en/ e de/: i PDF restano gli stessi file.
// Il blocco tiene «radice» fuori dall’ambito globale: le pagine la dichiarano a loro volta.
{
  const radice = document.documentElement.getAttribute('data-radice') || '';
  window.DOCUMENTI = [
    { id: 'regolamento', nome: 'Regolamento di soggiorno', url: radice + 'assets/documenti/regolamento-di-soggiorno-2027.pdf', peso: 'PDF · 6 pagine' },
    { id: 'mappa', nome: 'Mappa del campeggio', url: radice + 'assets/documenti/mappa-2027.pdf', peso: 'PDF · A3' },
    { id: 'pet', nome: 'Regolamento Dog Beach', url: radice + 'assets/documenti/regolamento-dog-beach.pdf', peso: 'PDF · 1 pagina' },
    { id: 'piscina', nome: 'Regolamento piscina', url: radice + 'assets/documenti/regolamento-piscina.pdf', peso: 'PDF · 1 pagina' },
    { id: 'barbecue', nome: 'Regolamento barbecue', url: radice + 'assets/documenti/regolamento-barbecue.pdf', peso: 'PDF · 1 pagina' },
    { id: 'rifiuti', nome: 'Istruzioni raccolta differenziata', url: radice + 'assets/documenti/istruzioni-raccolta-differenziata.pdf', peso: 'PDF' },
  ];
}
