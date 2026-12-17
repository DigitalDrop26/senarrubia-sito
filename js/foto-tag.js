/* Tag delle foto WebP. Legge window.FOTO_WEB (js/foto-web.js, caricato prima).
   Le foto grandi non passano di qui: nel HTML hanno solo src, il file più grande.
   fotoSizes è la larghezza della foto dopo object-fit: cover.
   Le card della home, sul computer, sono scalate a 1,2 durante lo scorrimento.
   lazy e fetchpriority sono indipendenti. fetchpriority si passa solo per la foto
   grande del mosaico e per le aperture. Nella home tutte le foto restano lazy,
   senza priorità: in apertura si vede il video. Le foto piccole del mosaico
   sono visibili e quindi senza lazy, ma senza priorità.
   fotoPercorso(nome, true) è il file più grande, per la lightbox. */
window.fotoPercorso = function (nome, massima) {
  const voce = window.FOTO_WEB && window.FOTO_WEB[nome];
  if (!voce) throw new Error('foto assente dal manifest: ' + nome);
  const versioni = voce.versioni;
  const scelta = massima ? versioni[versioni.length - 1] : (versioni.filter(v => v.w <= 1600).pop() || versioni[0]);
  return voce.base + '/' + scelta.file;
};
window.fotoSizes = function (nome, tipo) {
  const voce = window.FOTO_WEB && window.FOTO_WEB[nome];
  if (!voce) throw new Error('foto assente dal manifest: ' + nome);
  const R = (voce.w / voce.h).toFixed(4);
  const C = 'calc(min(var(--se-container), 100vw) - 2 * var(--se-gutter))';
  const max = (a, b) => `max(${a}, ${b})`;
  if (tipo === 'card') {
    const w = 'min(78vw, 380px)';
    return `(max-width: 899px) ${max(w, `calc(${w} * 1.25 * ${R})`)}, calc(1.2 * ${max('448px', `calc(560px * ${R})`)})`;
  }
  if (tipo === 'card-altre') {
    const gap = 'clamp(16px, 2vw, 28px)';
    const W = `calc((${C} - 2 * ${gap}) / 3)`;
    const Wp = `calc(${C} * 0.78)`;
    return `(max-width: 900px) ${max(Wp, `calc(${Wp} * 1.25 * ${R})`)}, ${max(W, `calc(${W} * 1.25 * ${R})`)}`;
  }
  throw new Error('riquadro sconosciuto: ' + tipo);
};
window.fotoWeb = function (nome, alt, sizes, opzioni) {
  const o = opzioni || {};
  const voce = window.FOTO_WEB && window.FOTO_WEB[nome];
  if (!voce) throw new Error('foto assente dal manifest: ' + nome);
  const esc = t => String(t).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');
  const att = [];
  if (o.srcset === false) {
    att.push(`src="${esc(window.fotoPercorso(nome, true))}"`);
  } else {
    const srcset = voce.versioni.map(v => `${voce.base}/${v.file} ${v.w}w`).join(', ');
    att.push(
      `src="${esc(window.fotoPercorso(nome))}"`,
      `srcset="${esc(srcset)}"`,
      `sizes="${esc(sizes)}"`,
    );
  }
  att.push(`width="${voce.w}"`, `height="${voce.h}"`, `alt="${esc(alt)}"`);
  if (o.fetchpriority) att.push(`fetchpriority="${esc(o.fetchpriority)}"`);
  if (o.lazy !== false) att.push('loading="lazy"');
  att.push('decoding="async"');
  if (o.classe) att.push(`class="${esc(o.classe)}"`);
  if (o.stile) att.push(`style="${esc(o.stile)}"`);
  if (o.attributi) att.push(String(o.attributi).trim());
  return '<img ' + att.join(' ') + '>';
};
