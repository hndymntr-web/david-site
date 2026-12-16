'use strict';
(() => {
 const toggle=document.getElementById('a11y-toggle'), panel=document.getElementById('a11y-panel');
 if(!toggle||!panel)return;
 const keys=['large','contrast','links','motion']; const storage='david-a11y-v1'; let settings={};
 try { const saved=JSON.parse(localStorage.getItem(storage)||'{}'); for(const k of keys)settings[k]=saved?.[k]===true; } catch {}
 const controls=[...panel.querySelectorAll('[data-a11y]')];
 function apply(){for(const k of keys)document.documentElement.classList.toggle('a11y-'+k,!!settings[k]); for(const b of controls)b.setAttribute('aria-pressed',String(!!settings[b.dataset.a11y]));}
 function save(){try{localStorage.setItem(storage,JSON.stringify(settings));}catch{}}
 function open(on){panel.hidden=!on;toggle.setAttribute('aria-expanded',String(on));if(!on)toggle.focus();}
 toggle.addEventListener('click',()=>open(panel.hidden));
 for(const b of controls)b.addEventListener('click',()=>{settings[b.dataset.a11y]=!settings[b.dataset.a11y];apply();save();});
 panel.querySelector('#a11y-reset').addEventListener('click',()=>{settings={};try{localStorage.removeItem(storage);}catch{}apply();});
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!panel.hidden){open(false);}});apply();
})();
