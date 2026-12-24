{
const WA = '84983648362';
const $ = (s, r = document) => r.querySelector(s);

/* header: solid on scroll, mobile menu */
const nav = $('#nav'), bur = $('#burger');
const onScroll = () => nav && nav.classList.toggle('solid', scrollY > 40 || nav.classList.contains('open'));
addEventListener('scroll', onScroll, { passive: true }); onScroll();
bur && bur.addEventListener('click', () => {
  const o = nav.classList.toggle('open'); bur.setAttribute('aria-expanded', o); onScroll();
});
$('#links') && $('#links').addEventListener('click', e => {
  if (e.target.tagName === 'A') { nav.classList.remove('open'); bur.setAttribute('aria-expanded', 'false'); onScroll(); }
});

/* label table cells for the stacked phone layout */
for (const c of document.querySelectorAll('.stack td')) {
  let i = 0, p = c; while (p = p.previousElementSibling) i++;
  c.dataset.l = c.closest('table').rows[0].cells[i]?.textContent || '';
}

/* WhatsApp forms: every field with data-k becomes one line of the message */
for (const f of document.querySelectorAll('form[data-wa]')) {
  const send = $('.js-send', f);
  const fmtV = n => n.toLocaleString('en-US') + '₫';
  const estimate = () => {
    if (!f.hasAttribute('data-est')) return '';
    const o = $('.js-opt', f).selectedOptions[0];
    const n = Math.max(1, Math.min(5, parseInt($('.js-people', f).value, 10) || 1));
    const pp = +(n >= 3 ? o.dataset.p3 : o.dataset.p2);
    const out = $('.js-est', f), note = $('.js-est-note', f);
    if (!pp) { out.textContent = 'I will confirm'; note.textContent = 'Mixed groups are priced per person — tell me who rides and who sits.'; return 'to confirm (mixed group)'; }
    const usd = pp * n + (+o.dataset.group || 0);
    let vnd = n === 1 ? 1000000 : 0;
    const extras = [];
    if (n === 1) extras.push('solo supplement');
    for (const s of f.querySelectorAll('select[data-k]')) { const v = +(s.selectedOptions[0].dataset.vnd || 0); if (v) { vnd += v * n; extras.push(s.selectedOptions[0].value.toLowerCase()); } }
    out.textContent = '$' + usd.toLocaleString('en-US') + (vnd ? ' + ' + fmtV(vnd) : '');
    note.textContent = `$${pp} × ${n} ${n > 1 ? 'people' : 'person'}` + (+o.dataset.group ? ' + $250 SUV' : '') + (extras.length ? ' · incl. ' + extras.join(', ') : '');
    return out.textContent;
  };
  const build = () => {
    const est = estimate();
    const lines = [f.dataset.wa];
    for (const el of f.querySelectorAll('[data-k]')) {
      let v = '';
      if (el.matches('.seg')) v = $('input:checked', el)?.value || '';
      else if (el.type === 'month' && el.value) { const [y, m] = el.value.split('-'); v = new Date(+y, +m - 1, 1).toLocaleString('en-GB', { month: 'long', year: 'numeric' }); }
      else v = (el.value || '').trim();
      if (v) lines.push(`${el.dataset.k}: ${v}`);
    }
    if (est) lines.push(`Estimated total: ${est}`);
    send.href = `https://wa.me/${WA}?text=` + encodeURIComponent(lines.join('\n'));
  };
  f.addEventListener('input', build); f.addEventListener('change', build);
  f.addEventListener('submit', e => { e.preventDefault(); build(); send.click(); });
  build();
}

/* hero video: lighter file on small screens, none when reduced motion is asked for */
const v = $('#heroVid');
if (v && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  v.src = innerWidth < 900 ? v.dataset.small : v.dataset.large;
  v.play?.().catch(() => {});
}
}
