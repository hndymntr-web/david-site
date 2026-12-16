'use strict';
const menu = document.querySelector('.menu');
const nav = document.querySelector('#primary-nav');
function setMenu(open) {
  if (!nav || !menu) return;
  nav.classList.toggle('open', open);
  menu.setAttribute('aria-expanded', String(open));
  menu.setAttribute('aria-label', open ? 'סגירת תפריט' : 'פתיחת תפריט');
}
menu?.addEventListener('click', () => setMenu(!nav?.classList.contains('open')));
document.addEventListener('keydown', e => { if (e.key === 'Escape' && nav?.classList.contains('open')) { setMenu(false); menu?.focus(); } });
nav?.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });
document.addEventListener('click', e => { if (nav?.classList.contains('open') && !nav.contains(e.target) && !menu?.contains(e.target)) setMenu(false); });
document.querySelectorAll('.range').forEach(range => {
  const after = range.closest('article')?.querySelector('.after');
  function update() { const value = Number(range.value); if(after) after.style.clipPath = `inset(0 0 0 ${100-value}%)`; range.setAttribute('aria-valuetext', `${value}% אחרי העבודה`); }
  range.addEventListener('input', update); update();
});
const form = document.querySelector('#quote');
if (form) {
  const city = form.elements.city, street = form.elements.street, list = document.querySelector('#streetlist'), status = document.querySelector('#formstatus');
  let streetsPromise;
  async function updateStreets() {
    list.replaceChildren(); const requested = city.value.trim(); if (!requested) return;
    try {
      streetsPromise ??= fetch('streets.json').then(r => { if(!r.ok) throw Error('Street data unavailable'); return r.json(); }).catch(e => { streetsPromise = undefined; throw e; });
      const streets = await streetsPromise;
      if (city.value.trim() !== requested) return;
      const names = Object.hasOwn(streets, requested) ? streets[requested] : [];
      if (!Array.isArray(names)) return;
      list.replaceChildren(...names.filter(s => typeof s === 'string').map(s => { const o = document.createElement('option'); o.value = s; return o; }));
    } catch { /* manual street entry remains available */ }
  }
  street.addEventListener('focus', updateStreets);
  city.addEventListener('input', () => list.replaceChildren());
  city.addEventListener('change', () => { if (street.value) updateStreets(); });
  form.addEventListener('submit', e => {
    e.preventDefault(); const d = new FormData(form);
    for (const key of ['name','city','description']) { if (!String(d.get(key)||'').trim()) { status.textContent = 'נא למלא שם, עיר ותיאור.'; form.elements[key].focus(); return; } }
    const fields = [['שם','name'],['עיר','city'],['טלפון','phone'],['רחוב','street'],['תיאור','description'],['מועד','time'],['מידות','size']];
    const lines = fields.filter(([,k])=>String(d.get(k)||'').trim()).map(([label,k])=>`${label}: ${String(d.get(k)).trim()}`);
    if(d.getAll('service').length) lines.push('שירותים: '+d.getAll('service').join(', '));
    const url = new URL(form.dataset.wa); if (url.origin !== 'https://wa.me' || !/^\/\d+$/.test(url.pathname)) { status.textContent = 'כתובת הפנייה אינה תקינה. ניתן להתקשר ישירות.'; return; }
    url.searchParams.set('text','שלום דוד, אשמח להצעת מחיר\n'+lines.join('\n'));
    status.textContent = 'הבקשה מוכנה. בדקו את ההודעה בוואטסאפ לפני שליחה.';
    location.assign(url.href);
  });
  form.querySelector('button[type="submit"]').disabled = false;
}
// Local service search; no requests or stored search terms.
const side = document.querySelector('.side-menu');
const search = document.querySelector('#service-search');
const results = [...document.querySelectorAll('#service-results a')];
function filterServices(){
 const terms = (search?.value || '').trim().toLocaleLowerCase().split(/\s+/).filter(Boolean);
 let count=0;
 for(const a of results){const match=terms.every(t=>a.dataset.search.toLocaleLowerCase().includes(t)); a.hidden=!match; if(match) count++;}
 const status=document.querySelector('#search-status'); if(status) status.textContent=terms.length ? (count ? `נמצאו ${count} שירותים` : 'לא נמצאו שירותים. נסו מילה אחרת.') : '';
}
search?.addEventListener('input',filterServices);
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&side?.open){side.open=false;side.querySelector('summary').focus();}});
document.addEventListener('click',e=>{if(side?.open&&!side.contains(e.target))side.open=false;});
side?.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{side.open=false;}));
