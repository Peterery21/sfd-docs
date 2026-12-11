#!/usr/bin/env python3
"""Indexe le corpus réglementaire (règles, décisions produit, questions ouvertes, textes, traçabilité règle → code),
fusionne verification/*-verification.md, contrôle le format (FORMAT.md) et génère index.json, la table de chiffres
d'INDEX.md et site/index.html.

Usage: python3 outils/build_index.py [--apply] [--check] [--figer-dette] [--artifact-publie]
  --apply  réécrit la colonne vérification des règles d'après verification/*.md
  --check  contrôle seulement (n'écrit rien) ; code retour 1 s'il y a des erreurs
  --figer-dette  (une fois, mainteneur) écrit outils/dette-format.txt avec les ids en erreur actuels
  --artifact-publie  note que site/index.html actuel est celui publié sur l'artifact (_config.yml › artifact)
Si site/index.html diffère de la dernière version publiée, la sortie porte « ARTIFACT À REPUBLIER … » :
l'agent republie (skill reglementation §2.7 ; un hook PostToolUse le lui rappelle), puis lance --artifact-publie.
Sans --check : contrôle, puis écrit les fichiers générés (code retour 1 s'il y a des erreurs, fichiers écrits quand même)."""
import re, json, sys, pathlib, collections, subprocess, datetime, hashlib
import yaml

root = pathlib.Path(__file__).resolve().parent.parent
apply, check_only = '--apply' in sys.argv, '--check' in sys.argv
cfg = yaml.safe_load((root / '_config.yml').read_text(encoding='utf-8'))
ZONES = cfg['zones']
THEMES = cfg['themes']
CORRIGES = set(cfg.get('corriges_apres_verif') or [])
DETTE_F = root / 'outils' / 'dette-format.txt'  # défauts de format antérieurs au 2026-12-10 : alertes, pas erreurs
DETTE = {l.split()[0] for l in DETTE_F.read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')} if DETTE_F.exists() else set()
figer = '--figer-dette' in sys.argv
PREFIXES = {z['prefixe']: d for d, z in ZONES.items()}
ARTIFACT = cfg.get('artifact') or {}
ETAT_ART = pathlib.Path.home() / '.cache' / 'edip' / f"reglementation-artifact-{ARTIFACT.get('slug', 'aucun')}.sha256"
SITE = root / 'site' / 'index.html'
empreinte = lambda: hashlib.sha256(SITE.read_bytes()).hexdigest() if SITE.exists() else ''
if '--artifact-publie' in sys.argv:
    ETAT_ART.parent.mkdir(parents=True, exist_ok=True)
    ETAT_ART.write_text(empreinte(), encoding='utf-8')
    print(f"artifact {ARTIFACT.get('slug')} : version publiée notée ({empreinte()[:12]})")
    sys.exit(0)
erreurs, alertes = [], []

verd = {}
for vf in (root / 'verification').glob('*-verification.md'):
    for line in vf.read_text(encoding='utf-8').splitlines():
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) >= 2 and re.match(r'^[A-Z]+-[A-Z0-9]+-\d+', c[0]):
            m = re.search(r'[✔◐✘?]', c[1])
            if m: verd[c[0]] = (m.group(0), c[2] if len(c) > 2 else '')


def cellules(line):
    return [x.strip() for x in line.strip().strip('|').split('|')]


def dates_lignes(f):
    """Date (AAAA-MM-JJ) de dernière modification de chaque ligne, par git blame ; lignes non commitées = aujourd'hui."""
    auj = datetime.date.today().isoformat()
    try:
        out = subprocess.run(['git', 'blame', '--line-porcelain', '--', f.name], cwd=f.parent, capture_output=True, text=True, check=True).stdout
    except Exception:
        return {}
    res, n, t = {}, None, None
    for l in out.splitlines():
        m = re.match(r'^[0-9a-f]{40} \d+ (\d+)', l)
        if m: n = int(m.group(1)); continue
        if l.startswith('author-time '): t = datetime.date.fromtimestamp(int(l.split()[1])).isoformat()
        if l.startswith('author ') and 'Not Committed Yet' in l: t = auj
        if l.startswith('\t') and n is not None: res[n] = t; n = None
    return res


def ids_cites(txt):
    return re.findall(r'\b(?:DEC-|Q-)?[A-Z]+-[A-Z0-9]+-\d+\b', txt or '')


def mots_citations(txt):
    return [len(q.split()) for q in re.findall(r'«([^»]*)»', txt or '')]


rows, vus = [], {}
idre = re.compile(r'^\|\s*((?:DEC-|Q-)?[A-Z]+-[A-Z0-9]+-\d+)\s*\|')
for d in sorted(p.name for p in root.iterdir() if p.is_dir() and not p.name.startswith(('.', '_'))):
    if d in ('verification', 'outils', 'site', 'regles-vers-produit', 'refonte-2026-10'):
        continue
    if d not in ZONES:
        if any(idre.match(l) for f in (root / d).glob('*.md') for l in f.read_text(encoding='utf-8').splitlines()):
            erreurs.append(f'{d}/ : dossier avec des ids mais absent de _config.yml (zones)')
        continue
    zc = ZONES[d]; zone, pref = zc['zone'], zc['prefixe']
    for f in sorted((root / d).glob('*.md')):
        rel = f'{d}/{f.name}'
        theme_f = 'regles-vers-produit' if f.stem.startswith('regles-vers-produit') else f.stem
        if f.stem not in THEMES and not f.stem.startswith('regles-vers-produit'):
            alertes.append(f'{rel} : thème « {f.stem} » absent de _config.yml (themes)')
        lines = f.read_text(encoding='utf-8').splitlines()
        dl = dates_lignes(f)
        changed, section, entete, n_txt, code_theme = False, '', None, 0, None
        n_chx = n_lac = 0
        # Clés de source locales (S1, S2…) : tableau de sources du fichier, 1re cellule = clé, URL http dans la ligne
        sources_loc = {}
        for l in lines:
            mk = re.match(r'^\|\s*([A-Z]\d{1,2})\s*\|.*?(https?://[^\s)>\]|]+)', l)
            if mk: sources_loc.setdefault(mk.group(1), mk.group(2))
        url_prec = ''
        for i, line in enumerate(lines):
            if line.startswith('## '):
                section, entete, url_prec = line[3:].strip().lower(), None, ''; continue
            if not line.startswith('|'):
                entete, url_prec = None, ''
                if line.lstrip().startswith(('- ', '* ')) and section.startswith(('choix de produit', 'lacunes')):
                    txt = line.lstrip()[2:].strip()
                    code_theme = code_theme or THEMES.get(f.stem, {}).get('code', 'GEN')
                    base = dict(zone=zone, theme=theme_f, fichier=rel, ligne=i + 1, date=dl.get(i + 1, ''), texte=txt)
                    if section.startswith('choix de produit'):
                        n_chx += 1; rows.append(dict(base, id=f'CHX-{pref}-{code_theme}-{n_chx:02d}', type='choix'))
                    elif section.startswith('lacunes'):
                        n_lac += 1; rows.append(dict(base, id=f'LAC-{pref}-{code_theme}-{n_lac:02d}', type='lacune'))
                continue
            c = cellules(line)
            if re.match(r'^:?-{3,}:?$', c[0]):
                continue
            if entete is None and not idre.match(line):
                entete = [x.lower() for x in c]; continue
            date = dl.get(i + 1, '')
            m = idre.match(line)
            # Traçabilité règle → code
            if section.startswith('implémentation dans edip') and not m:
                if len(c) >= 3:
                    rows.append(dict(id=f'IMP-{pref}-{len(rows)}', type='implementation', zone=zone, theme=theme_f, fichier=rel, ligne=i + 1,
                                     regles=ids_cites(c[0]), ticket=c[1], code=c[2], date=c[3] if len(c) > 3 else date, note=c[4] if len(c) > 4 else ''))
                    if not ids_cites(c[0]): erreurs.append(f'{rel}:{i+1} : ligne d\'implémentation sans id de règle')
                continue
            # Textes des README historiques (format libre)
            if not m and f.stem == 'README' and entete and re.match(r'(texte|titre|instruction)', entete[0]):
                n_txt += 1
                col = lambda motif: next((c[k] for k, h in enumerate(entete) if k < len(c) and re.search(motif, h)), '')
                rows.append(dict(id=f'TXT-{pref}-L{n_txt:02d}', type='texte', zone=zone, theme='textes', fichier=rel, ligne=i + 1, date=date,
                                 titre=c[0], numero=col(r'num'), date_texte=col(r'^date'), autorite=col(r'autorit'), statut_texte=col(r'statut|version'),
                                 url=next((x for x in re.findall(r'https?://\S+', line)), ''), lecture=col(r'lu|lecture'), genere=True))
                continue
            if not m:
                continue
            rid = m.group(1)
            parts = rid.split('-')
            if parts[0] not in PREFIXES and parts[0] not in ('DEC', 'Q', 'TXT'):
                if re.fullmatch(r'[A-Z]+-[A-Z]{2,4}-\d{3}', rid):
                    erreurs.append(f'{rel}:{i+1} : id {rid} : préfixe {parts[0]} inconnu (_config.yml)')
                continue  # autre code (ex. état DIMF-2011-1) : pas une règle
            zpart = parts[1] if parts[0] in ('DEC', 'Q', 'TXT') else parts[0]
            if zpart != pref:
                erreurs.append(f'{rel}:{i+1} : id {rid} hors préfixe de zone {pref}')
            if rid in vus:
                erreurs.append(f'{rel}:{i+1} : id {rid} en double (déjà {vus[rid]})')
            vus[rid] = f'{rel}:{i+1}'
            base = dict(id=rid, zone=zone, fichier=rel, ligne=i + 1, date=date)
            if parts[0] == 'DEC':
                if len(c) < 6: erreurs.append(f'{rel}:{i+1} : décision {rid} : 6 colonnes attendues'); continue
                rows.append(dict(base, type='decision', theme=theme_f, texte=c[1], regles=ids_cites(c[2]), ticket=c[3], date_decision=c[4], statut_decision=c[5]))
                continue
            if parts[0] == 'Q':
                if len(c) < 6: erreurs.append(f'{rel}:{i+1} : question {rid} : 6 colonnes attendues'); continue
                rows.append(dict(base, type='question', theme=theme_f, texte=c[1], regles=ids_cites(c[2]), qui_tranche=c[3], statut_question=c[4], date_question=c[5]))
                continue
            if parts[0] == 'TXT':
                if len(c) < 8: erreurs.append(f'{rel}:{i+1} : texte {rid} : 8 colonnes attendues'); continue
                if not c[6].startswith('http'): erreurs.append(f'{rel}:{i+1} : texte {rid} sans URL http')
                rows.append(dict(base, type='texte', theme='textes', titre=c[1], numero=c[2], date_texte=c[3], autorite=c[4], statut_texte=c[5], url=c[6], lecture=c[7]))
                continue
            if len(c) < 6:
                continue
            code_theme = code_theme or parts[1]
            v = verd.get(rid, ('?', ''))[0]
            if apply and c[-1] != v:
                c[-1] = v; lines[i] = '| ' + ' | '.join(c) + ' |'; changed = True
            url = next((h for x in c[2:] for h in re.findall(r'https?://[^\s)>\]]+', x)), c[3])
            # Renvois : « idem » = URL de la règle précédente du tableau ; « idem <id> » = URL de cette règle ; S1, S2… = tableau de sources du fichier
            url_ref = ''
            if not url.startswith('http'):
                mi = re.match(r'^idem\b\s*((?:DEC-|Q-)?[A-Z]+-[A-Z0-9]+-\d+)?', url, re.I)
                cles = re.findall(r'\b([A-Z]\d{1,2})\b', url)
                if mi and mi.group(1):
                    url = next((r['url'] for r in rows if r['id'] == mi.group(1) and r.get('url', '').startswith('http')), url)
                    url_ref = '' if url.startswith('http') else mi.group(1)
                elif mi and url_prec: url = url_prec
                elif cles and all(k in sources_loc for k in cles): url = sources_loc[cles[0]]
            conf = re.search(r'HAUTE|MOYENNE|BASSE', ' '.join(c[3:]))
            if not c[2] or c[2] in ('—', '-', '?'): erreurs.append(f'{rel}:{i+1} : règle {rid} sans source')
            if not url_ref and not (url.startswith('http') or re.match(r'^\[[^\]]+\]', url)): erreurs.append(f'{rel}:{i+1} : règle {rid} sans URL (http ou [CLE] du README)')
            if not conf: erreurs.append(f'{rel}:{i+1} : règle {rid} : confiance HAUTE/MOYENNE/BASSE absente')
            url_prec = url if url.startswith('http') else url_prec
            if any(n > 15 for n in mots_citations(c[1])): alertes.append(f'{rel}:{i+1} : règle {rid} : citation de plus de 15 mots')
            rows.append(dict(base, type='regle', theme=theme_f, regle=c[1], source=c[2], url=url,
                             url_ref=url_ref, confiance=conf[0] if conf else '', statut=v, note_verif=verd.get(rid, ('', ''))[1][:300], corrige_apres_verif=rid in CORRIGES,
                             remplace=re.findall(r'\[remplace ([A-Z]+-[A-Z0-9]+-\d+)\]', c[1]), abrogee_par=(re.findall(r'\[abrogée par ([A-Z]+-[A-Z0-9]+-\d+)\]', c[1]) or [''])[0]))
        if changed and not check_only: f.write_text('\n'.join(lines) + '\n', encoding='utf-8')

# Renvois « idem <id> » : URL de la règle visée (renvoi en chaîne admis)
_urls = {r['id']: r for r in rows if r['type'] == 'regle'}
for _ in range(3):
    for r in rows:
        if r.get('url_ref') and r['url_ref'] in _urls and _urls[r['url_ref']]['url'].startswith('http') and not _urls[r['url_ref']].get('url_ref'):
            r['url'] = _urls[r['url_ref']]['url']; r['url_ref'] = ''
for r in rows:
    if r.get('url_ref'):
        erreurs.append(f"{r['fichier']}:{r['ligne']} : règle {r['id']} sans URL (renvoi idem {r['url_ref']} non résolu)")
    r.pop('url_ref', None)

# Liens : références vers des ids connus, implémentations rattachées, abrogations réciproques
def _id_err(e):
    m = re.search(r'(?:règle|id|texte|décision|question) ((?:DEC-|Q-)?[A-Z]+-[A-Z0-9]+-\d+)', e)
    return m.group(1) if m else None
if figer:
    DETTE_F.write_text('# Ids en défaut de format au ' + datetime.date.today().isoformat() + ' (générés par --figer-dette). Corriger puis retirer la ligne.\n'
                       + ''.join(sorted({f'{_id_err(e)}\t{e}\n' for e in erreurs if _id_err(e)})), encoding='utf-8')
    DETTE = {_id_err(e) for e in erreurs if _id_err(e)}
dette = [e for e in erreurs if _id_err(e) in DETTE]
erreurs = [e for e in erreurs if _id_err(e) not in DETTE]

par_id = {r['id']: r for r in rows if r['type'] in ('regle', 'decision', 'question', 'texte')}
for r in rows:
    for ref in r.get('regles', []) + r.get('remplace', []) + ([r['abrogee_par']] if r.get('abrogee_par') else []):
        if ref not in par_id: erreurs.append(f"{r['fichier']}:{r['ligne']} : {r['id']} cite {ref}, id inconnu")
for r in rows:
    if r['type'] == 'implementation':
        for ref in r['regles']:
            if ref in par_id: par_id[ref].setdefault('implemente_par', []).append(dict(ticket=r['ticket'], code=r['code'], date=r['date']))
    if r['type'] == 'decision':
        for ref in r['regles']:
            if ref in par_id: par_id[ref].setdefault('decisions', []).append(r['id'])
    if r['type'] == 'question':
        for ref in r['regles']:
            if ref in par_id: par_id[ref].setdefault('questions', []).append(r['id'])
    if r['type'] == 'regle':
        for ref in r['remplace']:
            if ref in par_id and par_id[ref].get('abrogee_par') != r['id']:
                alertes.append(f"{r['id']} remplace {ref}, mais {ref} n'a pas « [abrogée par {r['id']}] »")

if not check_only:
    (root / 'index.json').write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding='utf-8')
    # Table de chiffres d'INDEX.md (entre marqueurs)
    st = collections.defaultdict(collections.Counter)
    for r in rows:
        st[r['zone']][r['type']] += 1
        if r['type'] == 'regle': st[r['zone']][r['confiance']] += 1; st[r['zone']]['v' + r['statut']] += 1
        if r['type'] == 'question' and r['statut_question'].startswith('ouverte'): st[r['zone']]['q_ouv'] += 1
    lignes = ['| Zone / norme produit | Dossier | Règles sourcées | HAUTE / MOY. / BASSE | Vérification ✔ / ◐ / ✘ / ? | Décisions produit | Questions ouvertes | Implémentations tracées | Statut |',
              '|---|---|---|---|---|---|---|---|---|']
    tot = collections.Counter()
    for d, z in ZONES.items():
        s = st[z['zone']]; tot.update(s)
        lignes.append(f"| {z['zone']} — `{z['norme']}` | [{d}/]({d}/README.md) | {s['regle']} | {s['HAUTE']} / {s['MOYENNE']} / {s['BASSE']} | "
                      f"{s['v✔']} / {s['v◐']} / {s['v✘']} / {s['v?']} | {s['decision']} | {s['q_ouv']} | {s['implementation']} | {z['statut']} |")
    lignes.append(f"| **Total** | | **{tot['regle']}** | {tot['HAUTE']} / {tot['MOYENNE']} / {tot['BASSE']} | **{tot['v✔']} / {tot['v◐']} / {tot['v✘']} / {tot['v?']}** | {tot['decision']} | {tot['q_ouv']} | {tot['implementation']} | |")
    bloc = '<!-- stats:debut — généré par outils/build_index.py, ne pas modifier à la main -->\n' + '\n'.join(lignes) + '\n<!-- stats:fin -->'
    idx = (root / 'INDEX.md').read_text(encoding='utf-8')
    if '<!-- stats:debut' in idx:
        idx = re.sub(r'<!-- stats:debut.*?<!-- stats:fin -->', lambda _: bloc, idx, flags=re.S)
    else:
        idx = re.sub(r'^\| Zone / norme produit.*?^\| \*\*Total\*\*[^\n]*$', lambda _: bloc, idx, count=1, flags=re.S | re.M)
    (root / 'INDEX.md').write_text(idx, encoding='utf-8')
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(root / 'outils'))
    import build_site
    build_site.generer(root, rows, cfg)

cpt = collections.Counter(r['type'] for r in rows)
print(f"{cpt['regle']} règles, {cpt['decision']} décisions, {cpt['question']} questions, {cpt['texte']} textes, "
      f"{cpt['implementation']} implémentations, {cpt['choix']} choix, {cpt['lacune']} lacunes ; verdicts reçus : {len(verd)}")
if not check_only and ARTIFACT.get('slug'):
    publie = ETAT_ART.read_text(encoding='utf-8').strip() if ETAT_ART.exists() else ''
    if publie != empreinte():
        print(f"ARTIFACT À REPUBLIER slug={ARTIFACT['slug']} fichier={SITE} — publish_files (as index.html) puis build_index.py --artifact-publie")
if dette: print(f'DETTE {len(dette)} défaut(s) de format antérieurs (outils/dette-format.txt)')
for a in alertes: print('ALERTE', a)
for e in erreurs: print('ERREUR', e)
print(f'{len(erreurs)} erreur(s), {len(alertes)} alerte(s)' + (' — contrôle seul, rien écrit' if check_only else ''))
sys.exit(1 if erreurs else 0)
