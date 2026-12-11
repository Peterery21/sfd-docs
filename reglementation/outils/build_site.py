#!/usr/bin/env python3
"""Génère site/index.html : écran de consultation du corpus réglementaire, un seul fichier, hors ligne (données intégrées).
Appelé par build_index.py ; ne pas modifier site/index.html à la main."""
import json, pathlib

GABARIT = r"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Réglementation EDIP</title>
<meta name="claude:search" content="Consultation du corpus réglementaire de la microfinance et de la comptabilité (UEMOA, CEMAC, RDC, OHADA) utilisé pour EDIP. On y cherche une règle sourcée, une décision produit, une question ouverte ou un texte, avec filtres par zone, thème, confiance et vérification. Liste de fiches avec source, lien vers le texte officiel et liens entre règles, plus un tableau de chiffres.">
<style>
:root{--p:#475569;--pd:#334155;--mut:#64748b;--bg:#f3f6f9;--card:#fff;--bd:#e9ebec;--txt:#212529;
--ok:#047857;--okb:#d1fae5;--inf:#0369a1;--infb:#e0f2fe;--wa:#b45309;--wab:#fef3c7;--da:#b91c1c;--dab:#fee2e2}
*{box-sizing:border-box}body{margin:0;font:14px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--txt)}
header{background:var(--pd);color:#fff;padding:14px 24px;display:flex;gap:24px;align-items:baseline;flex-wrap:wrap}
header h1{font-size:20px;margin:0}header .meta{opacity:.85;font-size:13px}
nav{display:flex;gap:4px;padding:0 24px;background:#fff;border-bottom:1px solid var(--bd);flex-wrap:wrap}
nav button{border:0;background:none;padding:12px 14px;font:inherit;color:var(--mut);cursor:pointer;border-bottom:3px solid transparent}
nav button[aria-selected=true]{color:var(--pd);border-bottom-color:var(--p);font-weight:600}
.wrap{display:grid;grid-template-columns:280px 1fr;gap:20px;padding:20px 24px;max-width:1500px;margin:auto}
@media(max-width:860px){.wrap{grid-template-columns:1fr}}
aside{background:var(--card);border:1px solid var(--bd);border-radius:8px;padding:16px;align-self:start;position:sticky;top:12px}
aside label{display:block;font-weight:600;font-size:12px;color:var(--mut);margin:12px 0 4px;text-transform:uppercase;letter-spacing:.03em}
aside input[type=search],aside select{width:100%;padding:8px 10px;border:1px solid #cbd5e1;border-radius:6px;font:inherit;background:#fff}
.chk{display:flex;flex-wrap:wrap;gap:6px}.chk label{display:inline-flex;align-items:center;gap:4px;font-weight:400;text-transform:none;letter-spacing:0;color:var(--txt);margin:0;font-size:13px}
.compte{color:var(--mut);margin:0 0 10px}
.carte{background:var(--card);border:1px solid var(--bd);border-radius:8px;padding:14px 16px;margin-bottom:10px}
.carte.abro{opacity:.7}.carte:target,.carte.focus{outline:2px solid var(--p)}
.tete{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-bottom:6px}
.id{font-family:ui-monospace,Menlo,monospace;font-weight:700;color:var(--pd)}
.b{display:inline-block;padding:1px 8px;border-radius:999px;font-size:12px;font-weight:600;background:#eef2f6;color:var(--pd)}
.b.ok{background:var(--okb);color:var(--ok)}.b.inf{background:var(--infb);color:var(--inf)}.b.wa{background:var(--wab);color:var(--wa)}.b.da{background:var(--dab);color:var(--da)}
.src{color:var(--mut);font-size:13px;margin-top:6px}.src a{color:var(--inf)}
.liens{margin-top:6px;font-size:13px}.liens a{color:var(--inf);cursor:pointer;margin-right:8px}
.fic{color:var(--mut);font-size:12px;font-family:ui-monospace,Menlo,monospace;margin-top:4px}
table{border-collapse:collapse;width:100%;background:#fff;border:1px solid var(--bd)}th,td{padding:8px 10px;border-bottom:1px solid var(--bd);text-align:left}
th{background:var(--bg);font-size:12px;text-transform:uppercase;color:var(--mut)}td.n{text-align:right;font-variant-numeric:tabular-nums}
button.plus{display:block;margin:12px auto;padding:8px 16px;border:1px solid var(--p);background:#fff;color:var(--pd);border-radius:6px;cursor:pointer;font:inherit}
.aide{background:var(--infb);color:var(--inf);border-radius:8px;padding:10px 14px;margin-bottom:12px;font-size:13px}
.vide{padding:30px;text-align:center;color:var(--mut)}
</style>
</head>
<body>
<header><h1>Réglementation EDIP</h1><span class="meta" id="meta"></span></header>
<nav role="tablist" aria-label="Vues">
<button role="tab" data-vue="parcourir" aria-selected="true">Parcourir</button>
<button role="tab" data-vue="nouveautes" aria-selected="false">Nouveautés</button>
<button role="tab" data-vue="suivi" aria-selected="false">À vérifier et questions ouvertes</button>
<button role="tab" data-vue="chiffres" aria-selected="false">Chiffres</button>
</nav>
<div class="wrap">
<aside aria-label="Filtres">
<label for="q">Recherche</label><input type="search" id="q" placeholder="mot, id, n° de texte, ticket…">
<label for="zone">Zone</label><select id="zone"><option value="">Toutes</option></select>
<label for="theme">Thème</label><select id="theme"><option value="">Tous</option></select>
<label>Type</label><div class="chk" id="types"></div>
<label for="conf">Confiance</label><select id="conf"><option value="">Toutes</option><option>HAUTE</option><option>MOYENNE</option><option>BASSE</option></select>
<label for="verif">Vérification</label><select id="verif"><option value="">Toutes</option><option value="✔">✔ vérifiée (2 sources)</option><option value="◐">◐ source unique</option><option value="✘">✘ infirmée</option><option value="?">? non vérifiée</option></select>
<label><input type="checkbox" id="abro"> Afficher les règles abrogées</label>
</aside>
<main id="main" aria-live="polite"></main>
</div>
<script>
const D = __DONNEES__;
const CFG = __CONFIG__;
const TYPES = {regle:'Règle',decision:'Décision produit',question:'Question ouverte',texte:'Texte',choix:'Choix (historique)',lacune:'Lacune',implementation:'Implémentation'};
const $ = s => document.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const norm = s => String(s ?? '').normalize('NFKD').replace(/[̀-ͯ]/g,'').toLowerCase();
const parId = Object.fromEntries(D.map(r => [r.id, r]));
const txt = r => r.regle || r.texte || r.titre || '';
let vue = 'parcourir', limite = 200;
const typesActifs = new Set(['regle','decision','question']);

$('#meta').textContent = `Données au ${CFG.genere} · ${D.filter(r=>r.type==='regle').length} règles · ${D.filter(r=>r.type==='decision').length} décisions · ${D.filter(r=>r.type==='question').length} questions · ${D.filter(r=>r.type==='texte').length} textes`;
[...new Set(D.map(r=>r.zone))].sort().forEach(z => $('#zone').insertAdjacentHTML('beforeend', `<option>${esc(z)}</option>`));
[...new Set(D.map(r=>r.theme))].sort().forEach(t => $('#theme').insertAdjacentHTML('beforeend', `<option value="${esc(t)}">${esc((CFG.themes[t]||{}).libelle || t)}</option>`));
Object.entries(TYPES).filter(([k])=>k!=='implementation').forEach(([k,l]) => $('#types').insertAdjacentHTML('beforeend',
  `<label><input type="checkbox" value="${k}" ${typesActifs.has(k)?'checked':''}> ${l}</label>`));

function badgeVerif(v){return v ? `<span class="b ${v==='✔'?'ok':v==='◐'?'inf':v==='✘'?'da':'wa'}" title="vérification">${esc(v)}</span>` : ''}
function badgeConf(c){return c ? `<span class="b ${c==='HAUTE'?'ok':c==='MOYENNE'?'inf':'wa'}" title="confiance">${esc(c)}</span>` : ''}
function lien(id){return parId[id] ? `<a data-id="${esc(id)}">${esc(id)}</a>` : `<span>${esc(id)}</span>`}

function carte(r){
  let h = `<div class="tete"><span class="id">${esc(r.id)}</span><span class="b">${esc(TYPES[r.type]||r.type)}</span><span class="b">${esc(r.zone)}</span>`
        + `<span class="b">${esc((CFG.themes[r.theme]||{}).libelle||r.theme)}</span>${badgeConf(r.confiance)}${badgeVerif(r.statut)}`;
  if (r.abrogee_par) h += `<span class="b da">abrogée → ${esc(r.abrogee_par)}</span>`;
  if (r.corrige_apres_verif) h += `<span class="b wa">corrigée, à re-vérifier</span>`;
  if (r.statut_decision) h += `<span class="b ${/vigueur/.test(r.statut_decision)?'ok':'wa'}">${esc(r.statut_decision)}</span>`;
  if (r.statut_question) h += `<span class="b ${/tranch/.test(r.statut_question)?'ok':'wa'}">${esc(r.statut_question)}</span>`;
  if (r.genere) h += `<span class="b" title="id généré, non citable">historique</span>`;
  h += `</div><div>${esc(txt(r))}</div>`;
  if (r.type==='texte') h += `<div class="src">${esc([r.numero, r.date_texte, r.autorite, r.statut_texte].filter(Boolean).join(' · '))}${r.lecture?` · lecture : ${esc(r.lecture)}`:''}</div>`;
  if (r.source) h += `<div class="src">Source : ${esc(r.source)}</div>`;
  if (r.url && /^https?:/.test(r.url)) h += `<div class="src"><a href="${esc(r.url)}" target="_blank" rel="noopener">Ouvrir le texte</a></div>`;
  else if (r.url) h += `<div class="src">Référence : ${esc(r.url)}</div>`;
  if (r.note_verif) h += `<div class="src">Vérification : ${esc(r.note_verif)}</div>`;
  if (r.qui_tranche) h += `<div class="src">Qui tranche : ${esc(r.qui_tranche)}</div>`;
  if (r.ticket) h += `<div class="src">Ticket : ${esc(r.ticket)}${r.date_decision?` · ${esc(r.date_decision)}`:''}</div>`;
  const ls = [];
  if (r.regles && r.regles.length) ls.push('Règles liées : ' + r.regles.map(lien).join(' '));
  if (r.remplace && r.remplace.length) ls.push('Remplace : ' + r.remplace.map(lien).join(' '));
  if (r.abrogee_par) ls.push('Remplacée par : ' + lien(r.abrogee_par));
  if (r.decisions) ls.push('Décisions : ' + r.decisions.map(lien).join(' '));
  if (r.questions) ls.push('Questions : ' + r.questions.map(lien).join(' '));
  if (r.implemente_par) ls.push('Implémenté par : ' + r.implemente_par.map(i => esc(`${i.ticket} — ${i.code}`)).join(' ; '));
  if (ls.length) h += `<div class="liens">${ls.join('<br>')}</div>`;
  h += `<div class="fic">${esc(r.fichier)}:${esc(r.ligne)}${r.date?` · modifié le ${esc(r.date)}`:''}</div>`;
  return `<article class="carte${r.abrogee_par?' abro':''}" id="e-${esc(r.id)}">${h}</article>`;
}

function filtre(liste){
  const q = norm($('#q').value).split(/\s+/).filter(Boolean), z=$('#zone').value, t=$('#theme').value, c=$('#conf').value, v=$('#verif').value, ab=$('#abro').checked;
  return liste.filter(r => (!z||r.zone===z) && (!t||r.theme===t) && (!c||r.confiance===c) && (!v||r.statut===v) && (ab||!r.abrogee_par)
    && q.every(m => norm([r.id, txt(r), r.source, r.numero, r.ticket, r.code].join(' ')).includes(m)));
}

function rendreListe(liste, intro){
  const res = filtre(liste);
  let h = intro || '';
  h += `<p class="compte">${res.length} entrée(s)</p>`;
  h += res.length ? res.slice(0, limite).map(carte).join('') : '<div class="vide">Aucune entrée pour ces filtres.</div>';
  if (res.length > limite) h += `<button class="plus" id="plus">Afficher plus (${res.length - limite} restantes)</button>`;
  $('#main').innerHTML = h;
  const b = $('#plus'); if (b) b.onclick = () => { limite += 200; rendre(); };
}

function rendre(){
  if (vue === 'parcourir') rendreListe(D.filter(r => typesActifs.has(r.type)));
  else if (vue === 'nouveautes') {
    const seuil = new Date(Date.now() - 30*864e5).toISOString().slice(0,10);
    rendreListe(D.filter(r => r.type!=='implementation' && (r.date||'') >= seuil).sort((a,b)=>b.date.localeCompare(a.date)),
      `<div class="aide">Entrées ajoutées ou modifiées depuis le ${seuil} (date git de la ligne). Les agents enrichissent le corpus pendant les implémentations (skill <code>reglementation</code>).</div>`);
  } else if (vue === 'suivi') {
    rendreListe(D.filter(r => (r.type==='question' && !/tranch/.test(r.statut_question||'')) || (r.type==='regle' && (r.statut==='?' || r.corrige_apres_verif))),
      `<div class="aide">Questions non tranchées, règles non vérifiées (?) et règles corrigées à re-vérifier.</div>`);
  } else chiffres();
}

function chiffres(){
  const zones = [...new Set(D.map(r=>r.zone))].sort(), cpt = (f) => D.filter(f).length;
  let h = '<h2>Par zone</h2><table><thead><tr><th>Zone</th><th>Règles</th><th>✔</th><th>◐</th><th>✘</th><th>?</th><th>Décisions</th><th>Questions ouvertes</th><th>Textes</th><th>Implémentations tracées</th></tr></thead><tbody>';
  for (const z of zones) h += `<tr><td>${esc(z)}</td>` + [r=>r.type==='regle', r=>r.statut==='✔', r=>r.statut==='◐', r=>r.statut==='✘', r=>r.type==='regle'&&r.statut==='?',
      r=>r.type==='decision', r=>r.type==='question'&&!/tranch/.test(r.statut_question||''), r=>r.type==='texte', r=>r.type==='implementation']
      .map(f => `<td class="n">${cpt(r => r.zone===z && f(r))}</td>`).join('') + '</tr>';
  h += '</tbody></table><h2>Règles par thème</h2><table><thead><tr><th>Thème</th>' + zones.map(z=>`<th>${esc(z)}</th>`).join('') + '</tr></thead><tbody>';
  for (const t of [...new Set(D.filter(r=>r.type==='regle').map(r=>r.theme))].sort())
    h += `<tr><td>${esc((CFG.themes[t]||{}).libelle||t)}</td>` + zones.map(z => `<td class="n">${cpt(r=>r.type==='regle'&&r.zone===z&&r.theme===t)}</td>`).join('') + '</tr>';
  $('#main').innerHTML = h + '</tbody></table>';
}

function ouvrir(id){
  const r = parId[id]; if (!r) return;
  vue = 'parcourir'; majOnglets(); typesActifs.add(r.type); document.querySelectorAll('#types input').forEach(i => i.checked = typesActifs.has(i.value));
  $('#q').value = id; $('#zone').value = ''; $('#theme').value = ''; $('#conf').value=''; $('#verif').value=''; if (r.abrogee_par) $('#abro').checked = true;
  rendre(); history.replaceState(null, '', '#' + id);
}
function majOnglets(){document.querySelectorAll('nav button').forEach(b => b.setAttribute('aria-selected', b.dataset.vue===vue))}

document.querySelectorAll('nav button').forEach(b => b.onclick = () => { vue = b.dataset.vue; limite = 200; majOnglets(); rendre(); });
['#q','#zone','#theme','#conf','#verif','#abro'].forEach(s => $(s).addEventListener('input', () => { limite = 200; rendre(); }));
$('#types').addEventListener('change', e => { e.target.checked ? typesActifs.add(e.target.value) : typesActifs.delete(e.target.value); rendre(); });
$('#main').addEventListener('click', e => { const a = e.target.closest('a[data-id]'); if (a) { e.preventDefault(); ouvrir(a.dataset.id); } });
if (location.hash.length > 1) ouvrir(decodeURIComponent(location.hash.slice(1))); else rendre();
window.addEventListener('hashchange', () => { const h = decodeURIComponent(location.hash.slice(1)); if (h && parId[h] && $('#q').value !== h) ouvrir(h); });
</script>
</body>
</html>
"""


def generer(root, rows, cfg):
    site = pathlib.Path(root) / 'site'
    site.mkdir(exist_ok=True)
    conf = dict(genere=max((r.get('date') or '' for r in rows), default=''), themes=cfg.get('themes', {}))  # déterministe : pas de date du jour
    js = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/')
    html = GABARIT.replace('__DONNEES__', js(rows)).replace('__CONFIG__', js(conf))
    (site / 'index.html').write_text(html, encoding='utf-8')
