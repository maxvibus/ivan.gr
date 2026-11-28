#!/usr/bin/env python3
"""ivan.gr — στατικός ιστότοπος από τα κείμενα (content/*.json).
Κρατά τις παλιές διευθύνσεις του Blogger (/2026/09/x.html, /p/x.html) ώστε κανένας σύνδεσμος να μη χαθεί.
Όλοι οι εσωτερικοί σύνδεσμοι είναι σχετικοί, ώστε ο ιστότοπος να δουλεύει και σε προεπισκόπηση με πρόθεμα."""
import json, os, re, html, shutil, posixpath, datetime
from urllib.parse import urlparse
from bs4 import BeautifulSoup, NavigableString
import pyphen
import hashlib, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import og, near
HYPH = {'el': pyphen.Pyphen(lang='el_GR'), 'en': pyphen.Pyphen(lang='en_GB'), 'fr': pyphen.Pyphen(lang='fr'), 'de': pyphen.Pyphen(lang='de_DE')}
WORD = re.compile(r'[^\W\d_]{8,}')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = ROOT  # ο ιστότοπος ζει στη ρίζα του αποθετηρίου
SITE = 'https://www.ivan.gr'
# διεύθυνση για τις επιστολές αναγνωστών· όσο είναι κενή, η δυνατότητα μένει κρυφή
LETTERS_EMAIL = ''
data = json.load(open(os.path.join(ROOT, 'content', 'texts.json'), encoding='utf-8'))
fixes = json.load(open(os.path.join(ROOT, 'content', 'fixes.json'), encoding='utf-8'))
manual = json.load(open(os.path.join(ROOT, 'content', 'manual-translations.json'), encoding='utf-8'))

L = {
 'el': dict(name='ΕΛ', sub='Φιλοσοφία · Θεολογία · Γλώσσα',
   intro='Κείμενα φιλοσοφίας, θεολογίας και γλώσσας, που διαμορφώνονται μέσα από γραπτό διάλογο με γλωσσικά μοντέλα.',
   latest='Νεότερο', recent='Πρόσφατα', all='Όλα τα κείμενα', search='Αναζήτηση', none='Τίποτα δεν βρέθηκε.', read='Ανάγνωση',
   prev='Προηγούμενο', next='Επόμενο', index='Όλα τα κείμενα', down='Στα κείμενα', author='Ιβάν Δ. Αθανασόπουλος',
   months=['Ιανουαρίου','Φεβρουαρίου','Μαρτίου','Απριλίου','Μαΐου','Ιουνίου','Ιουλίου','Αυγούστου','Σεπτεμβρίου','Οκτωβρίου','Νοεμβρίου','Δεκεμβρίου'],
   short=['Ιαν','Φεβ','Μαρ','Απρ','Μαΐ','Ιουν','Ιουλ','Αυγ','Σεπ','Οκτ','Νοε','Δεκ']),
 'en': dict(name='EN', sub='Philosophy · Theology · Language',
   intro='Texts on philosophy, theology and language, shaped through written dialogue with language models.',
   latest='Latest', recent='Recent', all='All texts', search='Search', none='Nothing found.', read='Read',
   prev='Previous', next='Next', index='All texts', down='To the texts', author='Ivan D. Athanasopoulos',
   months=['January','February','March','April','May','June','July','August','September','October','November','December'],
   short=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']),
 'fr': dict(name='FR', sub='Philosophie · Théologie · Langage',
   intro='Des textes de philosophie, de théologie et de langage, façonnés au fil d’un dialogue écrit avec des modèles de langage.',
   latest='Le plus récent', recent='Récents', all='Tous les textes', search='Rechercher', none='Aucun résultat.', read='Lire',
   prev='Précédent', next='Suivant', index='Tous les textes', down='Vers les textes', author='Ivan D. Athanasopoulos',
   months=['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'],
   short=['janv.','févr.','mars','avr.','mai','juin','juil.','août','sept.','oct.','nov.','déc.']),
 'de': dict(name='DE', sub='Philosophie · Theologie · Sprache',
   intro='Texte zu Philosophie, Theologie und Sprache, entstanden im schriftlichen Dialog mit Sprachmodellen.',
   latest='Neuester Text', recent='Neu', all='Alle Texte', search='Suchen', none='Nichts gefunden.', read='Lesen',
   prev='Vorheriger', next='Nächster', index='Alle Texte', down='Zu den Texten', author='Ivan D. Athanasopoulos',
   months=['Januar','Februar','März','April','Mai','Juni','Juli','August','September','Oktober','November','Dezember'],
   short=['Jan.','Feb.','März','Apr.','Mai','Juni','Juli','Aug.','Sept.','Okt.','Nov.','Dez.']),
}
LANGS = ['el', 'en', 'fr', 'de']
HOME = {'el': 'keimena/index.html', 'en': 'p/en.html', 'fr': 'p/fr.html', 'de': 'p/de.html'}  # βιβλιοθήκη ανά γλώσσα
FRONT = {'el': 'index.html', 'en': 'p/en.html', 'fr': 'p/fr.html', 'de': 'p/de.html'}  # πρώτη σελίδα ανά γλώσσα
E = html.escape

def path_of(url):
    return urlparse(url).path.lstrip('/')

def rel(frm, to):
    """σχετικός σύνδεσμος από το αρχείο frm στο αρχείο to (και τα δύο από τη ρίζα)."""
    if to.endswith('index.html'):
        d = posixpath.dirname(to)
        r = posixpath.relpath(d or '.', posixpath.dirname(frm) or '.')
        return './' if r == '.' else r + '/'
    return posixpath.relpath(to, posixpath.dirname(frm) or '.')

def dparts(s):
    y, m, d = int(s[:4]), int(s[5:7]), int(s[8:10])
    return y, m, d

def dlong(s, lang):
    y, m, d = dparts(s); M = L[lang]['months'][m-1]
    if lang == 'en': return f'{M} {d}, {y}'
    if lang == 'de': return f'{d}. {M} {y}'
    return f'{d} {M} {y}'

def dshort(s, lang):
    y, m, d = dparts(s); M = L[lang]['short'][m-1]
    return f'{M} {d}' if lang == 'en' else (f'{d}. {M}' if lang == 'de' else f'{d} {M}')

def norm(s):
    import unicodedata
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return s.lower().replace('ς', 'σ')

def hyphenate(soup, lang):
    d = HYPH.get(lang)
    if not d: return
    for t in soup.find_all(string=True):
        if not isinstance(t, NavigableString) or t.parent is None or t.parent.name in ('h1','h2','h3','h4','a','script','style','code'): continue
        if not any(par.name in ('p','li','blockquote','td') for par in t.parents): continue
        new = WORD.sub(lambda m: d.inserted(m.group(0), hyphen='\u00ad'), str(t))
        if new != str(t): t.replace_with(NavigableString(new))

def clean(h, frm, lang='el'):
    soup = BeautifulSoup(h, 'html.parser')
    for t in soup.find_all(True):
        if t.name in ('svg', 'figure') or t.find_parent('svg'): continue   # τα σκίτσα κρατούν τις κλάσεις της κίνησης
        for a in ('style', 'class', 'id', 'dir', 'align', 'face', 'size', 'color'):
            if a in t.attrs and not (a == 'class' and t.name == 'div' and 'ivan-translation' in ' '.join(t.get('class', []))):
                if a == 'class' and 'ivan-translation-note' in ' '.join(t.get('class', [])): continue
                del t.attrs[a]
        if t.name in ('span', 'font'): t.unwrap()
    for a in soup.find_all('a', href=True):
        u = urlparse(a['href'])
        if u.netloc in ('www.ivan.gr', 'ivan.gr', 'ivanathanasopoulos.blogspot.com') and u.path.endswith('.html'):
            a['href'] = rel(frm, u.path.lstrip('/')) + (('#' + u.fragment) if u.fragment else '')
        elif u.netloc:
            a['rel'] = 'noopener'
    hyphenate(soup, lang)
    out = str(soup)
    out = re.sub(r'<p>(\s|&nbsp;| |<br/?>)*</p>', '', out)
    return out

def text_of(h):
    soup = BeautifulSoup(h, 'html.parser')
    for t in soup.find_all(['figure', 'svg']): t.decompose()   # σχέδια και λεζάντες δεν είναι κείμενο
    return re.sub(r'\s+', ' ', soup.get_text(' ')).strip()

def excerpt(t, n=320):
    if len(t) <= n: return t
    c = t[:n]; i = max(c.rfind('. '), c.rfind('; '), c.rfind('· '))
    return c[:i+1] if i > n*0.5 else re.sub(r'\s+\S*$', '', c) + '…'

def apply_fixes(item):
    for f in fixes:
        if f['url'] == item['url']:
            for old, new in f['replace']:
                if old not in item['html']: raise SystemExit('fix not found: ' + item['url'] + ' :: ' + old)
                item['html'] = item['html'].replace(old, new)

# --- συλλογή κειμένων -------------------------------------------------------
TNOTE = {'en': ('AI-assisted translation from the Greek.', 'Greek original'), 'fr': ('Traduction du grec assistée par IA.', 'Original grec'), 'de': ('KI-gestützte Übersetzung aus dem Griechischen.', 'Griechisches Original')}
newdir = os.path.join(ROOT, 'content', 'new-posts')
for fn in sorted(os.listdir(newdir)) if os.path.isdir(newdir) else []:
    if not fn.endswith('.json'): continue
    n = json.load(open(os.path.join(newdir, fn), encoding='utf-8'))
    pth = f"{n['date'][:4]}/{n['date'][5:7]}/{n['slug']}.html"
    data['posts'].append(dict(id=n['slug'], title=n['title'], url=f'{SITE}/{pth}', published=n['date'], updated=n.get('updated', n['date']), labels=n.get('labels', []), html=n['html'], og=n.get('og')))
    for lg, t in n.get('translations', {}).items():
        note, back = TNOTE[lg]
        data['pages'].append(dict(id=t['slug'], title=t['title'], url=f"{SITE}/p/{t['slug']}.html", published=n['date'], updated=n['date'], labels=[],
            html=f'<div class="ivan-translation" lang="{lg}"><p class="ivan-translation-note">{note} <a href="{SITE}/{pth}">{back}</a></p>' + t['html'] + '</div>', og=n.get('og')))
posts = sorted(data['posts'], key=lambda p: p['published'], reverse=True)
for p in posts: p['lang'] = 'el'; p['path'] = path_of(p['url']); apply_fixes(p)
by_url = {p['url']: p for p in posts}
trans = {}   # ελληνικό url -> {lang: σελίδα}
orphans = []
for g in data['pages']:
    if 'ivan-language-index' in g['html'][:300]: continue
    if g['url'] in manual:
        orig, lg = manual[g['url']]
    else:
        m = re.search(r'lang="(en|fr|de)"', g['html'][:400])
        if not m: raise SystemExit('unknown page: ' + g['url'])
        lg = m.group(1)
        o = re.search(r'ivan-translation-note.*?href="([^"]+)"', g['html'], re.S)
        orig = o.group(1).replace('http://', 'https://') if o else None
    g['lang'] = lg; g['path'] = path_of(g['url']); apply_fixes(g)
    if orig and orig not in by_url and orig.replace('https://www.', 'https://') in by_url: orig = orig.replace('https://www.', 'https://')
    if orig in by_url:
        g['orig'] = orig; g['orig_path'] = by_url[orig]['path']; g['published'] = by_url[orig]['published']
        trans.setdefault(orig, {})[g['lang']] = g
    else:
        g['orig'] = None; orphans.append(g)

# --- κοινά κομμάτια ---------------------------------------------------------
OG_IDX_P = None; OG_IDX = {}
def og_image(key, title, meta):
    """Φτιάχνει την κάρτα κοινοποίησης μόνο όταν άλλαξε ο τίτλος ή η γραμμή κάτω από αυτόν."""
    global OG_IDX_P, OG_IDX
    if OG_IDX_P is None:
        OG_IDX_P = os.path.join(OUT, 'og', 'index.json')
        try: OG_IDX = json.load(open(OG_IDX_P, encoding='utf-8'))
        except Exception: OG_IDX = {}
    # Από 15.11.2026 όλες οι σελίδες δείχνουν την ίδια κάρτα με το σήμα στο κέντρο, γιατί το Facebook
    # στα σχόλια κόβει την εικόνα σε μικρό τετράγωνο από το κέντρο και ο τίτλος γινόταν θραύσματα.
    # Τον τίτλο και την περιγραφή τα γράφει το ίδιο το Facebook δίπλα στην εικόνα. Οι παλιές κάρτες με τίτλο μένουν στο og/.
    rp = 'og/ivan.png'
    if not os.path.exists(os.path.join(OUT, rp)): og.mark(os.path.join(OUT, rp))
    return rp

def og_save():
    if OG_IDX_P:
        json.dump(OG_IDX, open(OG_IDX_P, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)

def head(frm, lang, title, desc, canon_path, alts=None, extra='', img=None, ogtype='website'):
    img = img or og_image('site', 'Ιβάν Δ. Αθανασόπουλος', '')
    css = rel(frm, 'assets/site.css'); ico = rel(frm, 'assets/icon-32.png') + '?v=20261125'; ico180 = rel(frm, 'assets/icon-180.png') + '?v=20261125'
    fr = rel(frm, 'assets/fonts/ebgaramond-regular.woff2')
    alt = ''
    for l, pth in (alts or {}).items():
        alt += f'<link rel="alternate" hreflang="{l}" href="{SITE}/{pth.replace("index.html","")}">\n'
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="author" content="Ιβάν Δ. Αθανασόπουλος">
<meta name="theme-color" content="#FBF8F2">
<script>try{{var d=document.documentElement,t=localStorage.getItem('ivan-theme');if(t!=='day')d.dataset.theme='night';if(sessionStorage.getItem('from-ek')){{sessionStorage.removeItem('from-ek');d.classList.add('from-ek');}}}}catch(e){{}}</script>
<meta name="referrer" content="no-referrer">
<link rel="canonical" href="{SITE}/{canon_path.replace('index.html','')}">
{alt}<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{SITE}/{canon_path.replace('index.html','')}">
<meta property="og:type" content="{ogtype}">
<meta property="og:site_name" content="ivan.gr">
<meta property="og:image" content="{SITE}/{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{ico}" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{ico180}">
<link rel="preload" href="{fr}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{css}">
<link rel="alternate" type="application/atom+xml" title="ivan.gr" href="{rel(frm,'feed.xml')}">
<script src="{rel(frm,'assets/site.js')}" defer></script>
{extra}</head>
'''

def langnav(frm, cur, targets):
    out = []
    for l in LANGS:
        if l not in targets: continue
        lab = L[l]['name']
        if l == cur: out.append(f'<span aria-current="true" lang="{l}">{lab}</span>')
        else: out.append(f'<a href="{rel(frm, targets[l])}" lang="{l}" hreflang="{l}">{lab}</a>')
    return '<nav class="langs" aria-label="Γλώσσα · Language">' + ''.join(out) + '</nav>'

NIGHT_BTN = ('<button type="button" class="night" aria-label="Νυχτερινή ανάγνωση" aria-pressed="false">'
    '<svg class="i-moon" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M19.6 14.8c-.9.4-2 .6-3.1.6a7.2 7.2 0 0 1-6.6-10.2 8.1 8.1 0 1 0 9.7 9.6z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><path d="M16.8 5.2l.4 1.1 1.1.4-1.1.4-.4 1.1-.4-1.1-1.1-.4 1.1-.4z" fill="currentColor" opacity=".7"/></svg>'
    '<svg class="i-sun" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="3.9" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M12 2.6v2.6M12 18.9v2.4M2.7 12h2.5M18.9 12h2.4M5.4 5.5l1.7 1.7M16.9 17l1.6 1.6M5.5 18.6l1.7-1.7M17 7.1l1.6-1.7" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>'
    '</button>')

def footer(frm, lang='el'):
    # κάτω, μαζί με το ivan.gr: η μία πρόταση που λέει τι είναι ο τόπος, όρθια, όχι πλάγια
    return (f'<footer class="foot"><p class="ftag"><a href="{rel(frm, FRONT[lang])}">ivan.gr</a></p>'
            f'<p class="fcopy">© 2025–2026 {E(L[lang]["author"])}</p></footer>\n')

def write(p, s):
    fp = os.path.join(OUT, p); os.makedirs(os.path.dirname(fp) or OUT, exist_ok=True)
    open(fp, 'w', encoding='utf-8').write(s)

# --- βιβλιοθήκες (ανά γλώσσα) ---------------------------------------------
PLAIN_DESC = {'el': 'Κείμενα του Ιβάν Δ. Αθανασόπουλου.', 'en': 'Texts by Ivan D. Athanasopoulos.', 'fr': 'Textes d’Ivan D. Athanasopoulos.', 'de': 'Texte von Ivan D. Athanasopoulos.'}
LIBNAME = {'el': 'Κείμενα', 'en': 'Texts', 'fr': 'Textes', 'de': 'Texte'}

def masthead(frm, lang, cur, alts):
    n = []
    if lang == 'el':
        links = [('front', 'Σήμερα', 'index.html'), ('lib', 'Κείμενα', 'keimena/index.html'), ('arch', 'Αρχείο φύλλων', 'fylla/index.html'), ('map', 'Χάρτης', 'xartis/index.html')] + ([('letters', 'Επιστολές', 'epistoles/index.html')] if LETTERS_EMAIL else [])
        for key, lab, to in links:
            if key == 'arch' and not ISSUES: continue
            a = ' aria-current="page"' if key == cur else ''
            n.append(f'<a href="{rel(frm, to)}"{a}>{lab}</a>')
        n.append(f'<a class="ek" href="{rel(frm, "ek/index.html")}">εκ</a>')
    return (f'<header class="mast"><a class="wm" href="{rel(frm, FRONT[lang])}">ivan.gr</a>'
            f'<nav class="mnav" aria-label="Πλοήγηση">{"".join(n)}</nav>'
            f'<div class="mtools">{langnav(frm, lang, alts)}{NIGHT_BTN}</div></header>\n')

def library(lang, frm=None):
    frm = frm or HOME[lang]; T = L[lang]
    if lang == 'el':
        items = [dict(t=p['title'].strip(), path=p['path'], date=p['published'], txt=text_of(p['html'])) for p in posts]
    else:
        lst = [g for d in trans.values() for l, g in d.items() if l == lang] + [g for g in orphans if g['lang'] == lang]
        lst.sort(key=lambda g: g['published'], reverse=True)
        items = [dict(t=g['title'].strip(), path=g['path'], date=g['published'],
                      txt=re.sub(r'^.*?(Greek original|Original grec|Griechisches Original)\s*', '', text_of(g['html']))) for g in lst]
    lead, recent = items[0], items[1:7]
    years = {}
    for it in items: years.setdefault(it['date'][:4], []).append(it)
    alts = dict(HOME)
    is_front = frm == FRONT[lang]
    ld = ''
    if is_front:
        ld = ('<script type="application/ld+json">' + json.dumps({
            '@context': 'https://schema.org', '@type': 'WebSite', 'name': 'ivan.gr', 'url': SITE + '/',
            'inLanguage': lang,
            'author': {'@type': 'Person', 'name': L['el']['author'], 'alternateName': [L['en']['author'], 'ivan'], 'url': SITE + '/'}},
            ensure_ascii=False) + '</script>\n')
    s = head(frm, lang, T['author'] + ' · ivan.gr' if is_front else LIBNAME[lang] + ' · ivan.gr', PLAIN_DESC[lang], HOME[lang], alts, extra=ld)
    s += '<body class="lib">\n' + masthead(frm, lang, 'lib', alts)
    s += '<main id="texts" class="wrap">\n'
    s += f'<h1 class="vh">{E("ivan.gr" if is_front else LIBNAME[lang])}</h1>\n'
    s += '<article class="lead">\n'
    s += f'<p class="kicker">{E(T["latest"])} · <time datetime="{lead["date"][:10]}">{E(dlong(lead["date"], lang))}</time></p>\n'
    s += f'<h2><a href="{rel(frm, lead["path"])}">{E(lead["t"])}</a></h2>\n'
    s += f'<p class="ex">{E(excerpt(lead["txt"]))}</p>\n'
    s += f'<p class="go"><a href="{rel(frm, lead["path"])}">{E(T["read"])}</a></p>\n</article>\n'
    s += f'<section class="index" id="index"><div class="ihead"><h2 class="h">{E(T["all"])} <span class="n">{len(items)}</span></h2>\n'
    s += f'<label class="search"><span class="vh">{E(T["search"])}</span><input type="search" placeholder="{E(T["search"])}" autocomplete="off" spellcheck="false" data-src="{rel(frm, "search/" + lang + ".json")}"></label></div>\n'
    for y in sorted(years, reverse=True):
        s += f'<div class="year"><h3>{y}</h3><ul>\n'
        for it in years[y]:
            s += f'<li data-p="{E(it["path"])}" data-k="{E(norm(it["t"] + " " + it["txt"][:400]))}"><a href="{rel(frm, it["path"])}"><span>{E(it["t"])}</span><time datetime="{it["date"][:10]}">{E(dshort(it["date"], lang))}</time></a></li>\n'
        s += '</ul></div>\n'
    s += f'<p class="none" hidden>{E(T["none"])}</p></section>\n'
    write('search/' + lang + '.json', json.dumps([{'p': it['path'], 'x': it['txt']} for it in items], ensure_ascii=False, separators=(',', ':')))
    if lang == 'el':
        s += f'<p class="book">Μέσα από αυτόν τον διάλογο αναδύθηκε το <a href="{rel(frm, "ek/index.html")}">«εκ»</a> — βιβλίο, 2027.</p>\n'
    s += '</main>\n' + footer(frm, lang) + '</body>\n</html>\n'
    write(frm, s)

# --- φύλλα (το φύλλο της ημέρας) -------------------------------------------
WEEKDAYS = ['Δευτέρα', 'Τρίτη', 'Τετάρτη', 'Πέμπτη', 'Παρασκευή', 'Σάββατο', 'Κυριακή']
ISSUES = []
_fd = os.path.join(ROOT, 'content', 'fylla')
for fn in sorted(os.listdir(_fd)) if os.path.isdir(_fd) else []:
    if fn.endswith('.json'):
        ISSUES.append(json.load(open(os.path.join(_fd, fn), encoding='utf-8')))
ISSUES.sort(key=lambda x: x['date'], reverse=True)

def issue_date(d):
    y, m, dd = dparts(d)
    wd = WEEKDAYS[datetime.date(y, m, dd).weekday()]
    return f'{wd} {dd} {L["el"]["months"][m-1]} {y}'

def issue_page(iss, frm, is_front):
    cards, wins = [], []
    def window(wid, kind, title, meta, body, perm=None):
        p = f'<p class="wperm"><a href="{rel(frm, perm)}">Μόνιμη σελίδα</a></p>' if perm else ''
        wins.append(f'<dialog class="win" id="w-{wid}" aria-labelledby="wt-{wid}"><button type="button" class="wclose" aria-label="Κλείσιμο">'
                    f'<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></button>'
                    f'<p class="wkind">{E(kind)}</p><h2 id="wt-{wid}">{E(title)}</h2>' + (f'<p class="wmeta">{meta}</p>' if meta else '') +
                    f'<div class="body">{body}</div>{p}</dialog>')
    t = iss.get('text')
    if t:
        post = by_url.get(t['ref']) if 'ref' in t else None
        if post:
            title = post['title'].strip(); body = clean(post['html'], frm)
            cards.append(f'<button type="button" class="card c-text" data-w="text"><span class="ck">Το κείμενο της ημέρας</span>'
                         f'<span class="ct">{E(title)}</span><span class="ce">{E(excerpt(text_of(post["html"]), 300))}</span>'
                         f'<span class="cm">{E(dlong(post["published"], "el"))}</span></button>')
            window('text', 'Το κείμενο της ημέρας', title, E(dlong(post['published'], 'el')), body, post['path'])
    sk = iss.get('sketch')
    if sk:
        img = f'<img src="{rel(frm, sk["image"])}" alt="{E(sk.get("alt", sk.get("title", "")))}" loading="lazy">'
        cards.append(f'<button type="button" class="card c-sketch" data-w="sketch"><span class="ck">Σκίτσο</span>{img}'
                     f'<span class="cm">{E(sk.get("caption", ""))}</span></button>')
        window('sketch', 'Σκίτσο', sk.get('title', ''), '', f'<figure>{img}<figcaption>{sk.get("about", "")}</figcaption></figure>')
    news = iss.get('news', [])
    for i, n in enumerate(news):
        wid = f'n{i}'
        cards.append(f'<button type="button" class="card c-news" data-w="{wid}"><span class="ck">{E(n["kind"])}</span>'
                     f'<span class="ct">{E(n["title"])}</span><span class="cl">{E(n.get("line", ""))}</span></button>')
        src = f'<a href="{E(n["url"])}" rel="noopener" target="_blank">{E(n.get("source", n["url"]))}</a>' if n.get('url') else E(n.get('source', ''))
        meta = src + (f' · {E(n["date"])}' if n.get('date') else '')
        body = (f'<p>{E(n["summary"])}</p>' if n.get('summary') else '') + (f'<p class="myline">{E(n["line"])}</p>' if n.get('line') else '')
        window(wid, n['kind'], n['title'], meta, body)
    s = head(frm, 'el', 'ivan.gr' if is_front else f'Φύλλο {iss["number"]} · ivan.gr',
             f'Φύλλο {iss["number"]} · {issue_date(iss["date"])}', 'index.html' if is_front else frm, {'el': 'index.html'})
    s += '<body class="issue">\n' + masthead(frm, 'el', 'front' if is_front else 'arch', FRONT)
    s += f'<main class="sheet"><p class="dateline">Φύλλο {iss["number"]} · {issue_date(iss["date"])}</p>\n'
    top = [c for c in cards if 'c-text' in c or 'c-sketch' in c]
    if top: s += '<div class="top">' + ''.join(top) + '</div>\n'
    if news:
        s += '<section class="news" aria-label="Νέα που διάλεξα"><h2 class="h">Νέα που διάλεξα</h2><div class="ngrid">' + ''.join(c for c in cards if 'c-news' in c) + '</div></section>\n'
    low = ''
    if iss.get('note'):
        low += f'<section class="note"><h2 class="h">Σημείωση</h2><div class="body">{iss["note"]}</div></section>'
    th = [by_url[u] for u in iss.get('thread', []) if u in by_url]
    if th:
        low += '<section class="thread"><h2 class="h">Το νήμα</h2><ul>' + ''.join(
            f'<li><a href="{rel(frm, p["path"])}">{E(p["title"].strip())}</a> <time>{E(dshort(p["published"], "el"))} {p["published"][:4]}</time></li>' for p in th) + '</ul></section>'
    if low: s += f'<div class="low">{low}</div>\n'
    s += '</main>\n' + ''.join(wins) + '\n' + footer(frm) + '</body>\n</html>\n'
    write(frm, s)

def front():
    """Η πρώτη σελίδα ως τετράδιο: η γραμμή της ημέρας, το νεότερο κείμενο με το σκίτσο του, και σελίδες-κάρτες."""
    frm = 'index.html'; T = L['el']
    items = [dict(t=p['title'].strip(), path=p['path'], date=p['published'], html=p['html'], txt=text_of(p['html'])) for p in posts]
    lead, rest = items[0], items[1:9]
    def sketch_of(it):
        m = re.search(r'<figure[^>]*>\s*<svg.*?</figure>', it['html'], re.S)
        return m.group(0) if m else ''
    ld = ('<script type="application/ld+json">' + json.dumps({
        '@context': 'https://schema.org', '@type': 'WebSite', 'name': 'ivan.gr', 'url': SITE + '/', 'inLanguage': 'el',
        'author': {'@type': 'Person', 'name': L['el']['author'], 'alternateName': [L['en']['author'], 'ivan'], 'url': SITE + '/'}},
        ensure_ascii=False) + '</script>\n')
    s = head(frm, 'el', T['author'] + ' · ivan.gr', PLAIN_DESC['el'], 'index.html', dict(FRONT), extra=ld)
    s += '<body class="front">\n' + masthead(frm, 'el', 'front', dict(FRONT))
    today = datetime.date.today()
    yr = today.year - 2024; GN = ['', 'Α΄', 'Β΄', 'Γ΄', 'Δ΄', 'Ε΄', 'ΣΤ΄', 'Ζ΄', 'Η΄', 'Θ΄', 'Ι΄']
    s += (f'<div class="daybar" aria-label="Σήμερα"><span class="dyear">Έτος {GN[yr] if yr < len(GN) else yr}</span><span class="dday" data-today>{E(issue_date(today.isoformat()))}</span>'
          '<button type="button" class="orrery" aria-pressed="false" aria-label="Το ηλιακό σύστημα σήμερα· πάτημα για παύση ή συνέχεια της κίνησης">'
          '<svg viewBox="0 0 132 32" aria-hidden="true"><g class="orb"></g><circle class="sun" cx="66" cy="16" r="2.6"/><g class="pl"></g></svg></button>'
          f'<span class="dtime" data-clock></span><span class="dcount">{len(items)} κείμενα</span></div>\n')
    s += '<main class="tetradio">\n<h1 class="vh">ivan.gr</h1>\n'
    sk = sketch_of(lead)
    s += '<article class="sheet-lead">\n'
    if sk: s += sk
    s += f'<div class="lt"><p class="kicker">{E(T["latest"])} · <time datetime="{lead["date"][:10]}">{E(dlong(lead["date"], "el"))}</time></p>\n'
    s += f'<h2><a href="{rel(frm, lead["path"])}">{E(lead["t"])}</a></h2>\n<p class="ex">{E(excerpt(lead["txt"]))}</p>\n'
    s += f'<p class="go"><a href="{rel(frm, lead["path"])}">{E(T["read"])}</a></p></div>\n</article>\n'
    s += f'<section class="pages" aria-label="Στο τετράδιο"><div class="phead"><h2 class="h">Στο τετράδιο</h2><a class="pall" href="{rel(frm, "keimena/index.html")}">όλα σε λίστα · {len(items)}</a></div><div class="pgrid">\n'
    def sketch_src(it):
        """Η διαδρομή του σκίτσου μιας κάρτας: από τον κατάλογο σκίτσων ή, για τα νέα κείμενα, από το σκίτσο μέσα στο ίδιο το κείμενο."""
        sk = SKETCHES.get(it['path'])
        if sk and sk.get('approved'): return 'assets/sketches/' + sk['slug'] + '.svg'
        m = re.search(r'<figure[^>]*>\s*(<svg.*?</svg>)', it['html'], re.S)
        if not m: return ''
        sp = 'assets/sketches/post-' + posixpath.basename(it['path'])[:-5] + '.svg'
        write(sp, m.group(1)); return sp
    def thumb(it):
        sp = sketch_src(it)
        if not sp: return ''
        try: return '<span class="pimg">' + open(os.path.join(ROOT, sp), encoding='utf-8').read() + '</span>'
        except OSError: return ''
    for it in rest:
        s += (f'<div class="page">{thumb(it)}<a class="pa" href="{rel(frm, it["path"])}"><time datetime="{it["date"][:10]}">{E(dlong(it["date"], "el"))}</time>'
              f'<span class="pt">{E(it["t"])}</span><span class="pe">{E(excerpt(it["txt"], 170))}</span></a></div>\n')
    # τα υπόλοιπα κείμενα έρχονται με το κύλισμα, οκτώ τη φορά· χωρίς σενάρια μένει ο σύνδεσμος για όλα
    more = [dict(h=rel(frm, it['path']), i=it['date'][:10], d=dlong(it['date'], 'el'), t=it['t'], e=excerpt(it['txt'], 170), s=sketch_src(it)) for it in items[9:]]
    s += '</div><div class="pmore" aria-hidden="true"></div>\n'
    s += '<script type="application/json" id="tetradio-more">' + json.dumps(more, ensure_ascii=False).replace('</', '<\\/') + '</script>\n'
    s += '</section>\n'
    s += (f'<p class="more"><a href="{rel(frm, "keimena/index.html")}">Όλα τα κείμενα · {len(items)}</a>'
          f'<span>·</span><a class="ek" href="{rel(frm, "ek/index.html")}">«εκ» — βιβλίο, 2027</a></p>\n')
    s += '</main>\n' + footer(frm) + '</body>\n</html>\n'
    write(frm, s)

def issues_build():
    if not ISSUES:
        front()
        return
    issue_page(ISSUES[0], 'index.html', True)
    for iss in ISSUES:
        issue_page(iss, f'fylla/{iss["date"]}/index.html', False)
    frm = 'fylla/index.html'
    s = head(frm, 'el', 'Αρχείο φύλλων · ivan.gr', 'Όλα τα φύλλα του ivan.gr', frm, {'el': frm})
    s += '<body class="lib">\n' + masthead(frm, 'el', 'arch', FRONT) + '<main class="wrap"><h1 class="libh">Αρχείο φύλλων</h1><ol class="arch">'
    for iss in ISSUES:
        head_t = ''
        t = iss.get('text')
        if t and t.get('ref') in by_url: head_t = by_url[t['ref']]['title'].strip()
        s += f'<li><a href="{rel(frm, "fylla/" + iss["date"] + "/index.html")}"><span>Φύλλο {iss["number"]}</span><time>{E(issue_date(iss["date"]))}</time><em>{E(head_t)}</em></a></li>'
    s += '</ol></main>\n' + footer(frm) + '</body>\n</html>\n'
    write(frm, s)

# --- σελίδες κειμένων ------------------------------------------------------
READ_MIN = {
    'el': lambda m: f'{m} λεπτό ανάγνωσης' if m == 1 else f'{m} λεπτά ανάγνωσης',
    'en': lambda m: f'{m} min read',
    'fr': lambda m: f'{m} min de lecture',
    'de': lambda m: f'{m} Min. Lesezeit',
}

def page(item, lang, alts, prev=None, nxt=None):
    frm = item['path']; T = L[lang]
    body = clean(item['html'], frm, lang)
    sk = SKETCHES.get(frm) or SKETCHES.get(item.get('orig_path', ''))
    if sk and sk.get('approved') and '<figure' not in item['html']:
        svg = open(os.path.join(ROOT, 'assets', 'sketches', sk['slug'] + '.svg'), encoding='utf-8').read()
        body = f'<figure class="sketch">{svg}<figcaption>{E(sk["caption"][lang])}</figcaption></figure>' + body
    desc = excerpt(text_of(item['html']), 180)
    mins = max(1, round(len(text_of(item['html']).split()) / 200))
    # Κείμενο με δική του κάρτα κοινοποίησης (π.χ. το σκίτσο του): την κρατά, αλλιώς το σήμα.
    # Από 18.11.2026 κάθε κείμενο με σκίτσο δείχνει το σκίτσο του (og/sk/<όνομα>.png, από tools/og_sketches.js).
    if not item.get('og'):
        skn = sk['slug'] if (sk and sk.get('approved')) else ('post-' + posixpath.basename(item.get('orig_path') or frm)[:-5] if '<figure' in item['html'] else '')
        if skn and os.path.exists(os.path.join(ROOT, 'og', 'sk', skn + '.png')): item['og'] = 'og/sk/' + skn + '.png'
    img = item.get('og') or og_image(frm[:-5] if frm.endswith('.html') else frm, item['title'].strip(), dlong(item['published'], lang) + ' · ' + READ_MIN[lang](mins))
    s = head(frm, lang, item['title'].strip() + ' · ivan.gr', desc, frm, alts, img=img, ogtype='article')
    s += '<body class="text">\n<div class="prog" aria-hidden="true"></div>\n'
    s += f'<header class="bar"><a class="home-link" href="{rel(frm, FRONT[lang])}">ivan.gr</a>{langnav(frm, lang, alts) if len(alts) > 1 else ""}{NIGHT_BTN}</header>\n'
    s += f'<main class="wrap"><article class="post"><h1>{E(item["title"].strip())}</h1>\n'
    dinfo = DATES.get(frm) or DATES.get(item.get('orig_path', '')) or {}
    W = DWORDS[lang]
    def dshow(v):  # «2019», «2019-05» ή πλήρης ημερομηνία, με τη σωστή πρόθεση κάθε γλώσσας
        y = v[:4]
        if len(v) == 4: return {'el': f'το {y}', 'en': f'in {y}', 'fr': f'en {y}', 'de': f'{y}'}[lang]
        if len(v) == 7:
            m = int(v[5:7]) - 1
            return {'el': f'τον {MONTHS_ACC[m]} του {y}', 'en': f'in {L["en"]["months"][m]} {y}',
                    'fr': f'en {L["fr"]["months"][m]} {y}', 'de': f'im {L["de"]["months"][m]} {y}'}[lang]
        return {'el': 'στις ', 'en': 'on ', 'fr': 'le ', 'de': 'am '}[lang] + dlong(v, lang)
    parts = [f'{W["pub"]} <time datetime="{item["published"][:10]}">{E(dshow(item["published"][:10]))}</time>']
    if dinfo.get('written'): parts.append(f'{W["wr"]} <time datetime="{dinfo["written"]}">{E(dshow(dinfo["written"]))}</time>')
    if dinfo.get('modified'): parts.append(f'{W["mod"]} <time datetime="{dinfo["modified"]}">{E(dshow(dinfo["modified"]))}</time>')
    s += f'<p class="date">{" · ".join(parts)}<span class="rt"> · {E(READ_MIN[lang](mins))}</span></p>\n'
    s += f'<div class="body">{body}</div></article>\n'
    if lang == 'el':
        mine = [lt for lt in LETTERS if lt.get('about') == frm]
        if mine and LETTERS_EMAIL:
            s += '<section class="letters"><h2 class="h">Επιστολές για αυτό το κείμενο</h2>' + ''.join(letter_html(lt, frm, False) for lt in mine) + '</section>\n'
        s += write_link(frm, item['title'].strip())
    skip = {x['path'] for x in (prev, nxt) if x}
    nb = [q for q in NEAR.get(frm, []) if q[0] not in skip][:3] if lang == 'el' else None
    if nb:
        s += '<section class="near"><h2 class="h">Κοντινά κείμενα</h2><ul>' + ''.join(
            f'<li><a href="{rel(frm, q)}"><span>{E(BYPATH[q]["title"].strip())}</span></a></li>' for q, _ in nb) + '</ul></section>\n'
    s += '<nav class="pn">'
    if nxt: s += f'<a class="nx" href="{rel(frm, nxt["path"])}"><small>{E(T["next"])}</small>{E(nxt["title"].strip())}</a>'
    if prev: s += f'<a class="pv" href="{rel(frm, prev["path"])}"><small>{E(T["prev"])}</small>{E(prev["title"].strip())}</a>'
    s += f'</nav><p class="back"><a href="{rel(frm, HOME[lang])}#index">{E(T["index"])}</a></p></main>\n' + footer(frm, lang)
    s += '</body>\n</html>\n'
    write(frm, s)

NEAR, BYPATH = {}, {}
# ημερομηνίες που δηλώνει ο ivan: πότε γράφτηκε ένα κείμενο, πότε τροποποιήθηκε ουσιαστικά
try: DATES = json.load(open(os.path.join(ROOT, 'content', 'dates.json'), encoding='utf-8'))
except Exception: DATES = {}
DWORDS = {'el': dict(pub='Δημοσιεύτηκε', wr='Γράφτηκε', mod='Τροποποιήθηκε'),
          'en': dict(pub='Published', wr='Written', mod='Revised'),
          'fr': dict(pub='Publié', wr='Écrit', mod='Modifié'),
          'de': dict(pub='Veröffentlicht', wr='Geschrieben', mod='Überarbeitet')}
MONTHS_ACC = ['Ιανουάριο', 'Φεβρουάριο', 'Μάρτιο', 'Απρίλιο', 'Μάιο', 'Ιούνιο', 'Ιούλιο', 'Αύγουστο', 'Σεπτέμβριο', 'Οκτώβριο', 'Νοέμβριο', 'Δεκέμβριο']
try: SKETCHES = json.load(open(os.path.join(ROOT, 'content', 'sketches.json'), encoding='utf-8'))
except Exception: SKETCHES = {}

LETTERS = []
_ld = os.path.join(ROOT, 'content', 'epistoles')
for fn in sorted(os.listdir(_ld)) if os.path.isdir(_ld) else []:
    if fn.endswith('.json'):
        LETTERS.append(json.load(open(os.path.join(_ld, fn), encoding='utf-8')))
LETTERS.sort(key=lambda x: x['date'], reverse=True)

def letter_html(lt, frm, show_about=True):
    s = f'<article class="letter"><p class="lfrom">{E(lt["from"])} · <time datetime="{lt["date"]}">{E(dlong(lt["date"], "el"))}</time>'
    if show_about and lt.get('about') and lt['about'] in BYPATH:
        s += f' · για το κείμενο «<a href="{rel(frm, lt["about"])}">{E(BYPATH[lt["about"]]["title"].strip())}</a>»'
    s += f'</p><div class="ltext">{lt["text"]}</div>'
    if lt.get('reply'):
        s += f'<div class="lreply"><p class="lfrom">Απάντηση του ivan</p>{lt["reply"]}</div>'
    return s + '</article>\n'

def write_link(frm, title):
    from urllib.parse import quote
    if not LETTERS_EMAIL: return ''
    return (f'<p class="write"><a href="mailto:{LETTERS_EMAIL}?subject={quote("Για το κείμενο: " + title)}">Γράψε για αυτό το κείμενο</a>'
            f' <span>· επιστολή προς τον ivan, που μπορεί να δημοσιευτεί μόνο με τη συγκατάθεσή σου</span></p>\n')

def epistoles():
    if not LETTERS_EMAIL: return
    frm = 'epistoles/index.html'; alts = {'el': frm}
    s = head(frm, 'el', 'Επιστολές · ivan.gr', 'Επιστολές αναγνωστών προς τον ivan και οι απαντήσεις του.', frm, alts)
    s += '<body class="lib">\n' + masthead(frm, 'el', 'letters', alts) + '<main class="wrap">\n'
    s += '<h1 class="libh">Επιστολές</h1>\n'
    s += (f'<p class="intro">Τα κείμενα αυτού του τόπου γεννήθηκαν μέσα σε διάλογο. Οι επιστολές τον συνεχίζουν. '
          f'Γράψτε στο <a href="mailto:{LETTERS_EMAIL}">{LETTERS_EMAIL}</a>. Κάθε επιστολή διαβάζεται. '
          f'Όσες δημοσιεύονται, δημοσιεύονται μόνο με τη συγκατάθεσή σας, με το όνομα που επιλέγετε και χωρίς τη διεύθυνσή σας.</p>\n')
    if LETTERS:
        s += ''.join(letter_html(lt, frm) for lt in LETTERS)
    else:
        s += '<p class="none-yet">Δεν έχει δημοσιευτεί ακόμη καμία επιστολή.</p>\n'
    s += '</main>\n' + footer(frm) + '</body>\n</html>\n'
    write(frm, s)

def xartis():
    """Χάρτης των κειμένων: στατικό SVG, θέσεις από απλή διάταξη δυνάμεων, ακμές από τα κοντινά κείμενα."""
    import numpy as np
    keys = [p['path'] for p in posts]; idx = {k: i for i, k in enumerate(keys)}
    edges = set()
    for a in keys:
        for b, sc in NEAR.get(a, [])[:3]:
            edges.add(tuple(sorted((idx[a], idx[b]))))
    n = len(keys); rng = np.random.default_rng(7); P = rng.uniform(-1, 1, (n, 2))
    E_ = np.array(sorted(edges)); kk = 1.6 / np.sqrt(n); t = .12
    for it in range(400):
        d = P[:, None, :] - P[None, :, :]; dist = np.linalg.norm(d, axis=2) + 1e-6
        F = (d / dist[..., None] * (kk * kk / dist)[..., None]).sum(1)
        dv = P[E_[:, 0]] - P[E_[:, 1]]; dl = np.linalg.norm(dv, axis=1)[:, None] + 1e-6
        att = dv / dl * (dl * dl / kk)
        np.add.at(F, E_[:, 0], -att); np.add.at(F, E_[:, 1], att)
        F -= P * .05
        L_ = np.linalg.norm(F, axis=1)[:, None] + 1e-9
        P += F / L_ * np.minimum(L_, t); t *= .992
    W, H, pad = 1000, 720, 40
    mn, mx = P.min(0), P.max(0); S = (P - mn) / (mx - mn)
    X = pad + S[:, 0] * (W - 2 * pad); Y = pad + S[:, 1] * (H - 2 * pad)
    frm = 'xartis/index.html'; alts = {'el': frm}
    s = head(frm, 'el', 'Χάρτης των κειμένων · ivan.gr', 'Κάθε σημείο είναι ένα κείμενο· οι γραμμές ενώνουν κείμενα με κοινό λεξιλόγιο.', frm, alts)
    s += '<body class="mapp">\n' + masthead(frm, 'el', 'map', alts) + '<main class="wrap wide">\n'
    s += '<h1 class="libh">Χάρτης των κειμένων</h1>\n'
    s += '<p class="intro">Κάθε σημείο είναι ένα κείμενο και οι γραμμές ενώνουν κείμενα με κοινό λεξιλόγιο. Τη γειτονιά τη βρίσκει μέτρηση λέξεων, όχι ανάγνωση. Με δύο δάχτυλα ή με τα κουμπιά, μεγέθυνση· στον «Χώρο», σύρετε οριζόντια για να τον γυρίσετε.</p>\n'
    s += '<div class="mapmode" role="group" aria-label="Προβολή"><button type="button" data-m="2d" aria-pressed="true">Επίπεδο</button><button type="button" data-m="3d" aria-pressed="false">Χώρος</button></div>\n'
    s += '<p class="cap" aria-live="polite">Αγγίξτε ένα σημείο για να δείτε τον τίτλο του· δεύτερο άγγιγμα, και ανοίγει.</p>\n'
    s += f'<div class="mapbox"><svg class="map" viewBox="0 0 {W} {H}" data-w="{W}" data-h="{H}" role="group" aria-label="Χάρτης των κειμένων"><g class="vp"><g class="surf" aria-hidden="true"></g><g class="tr"><g class="edges">'
    for a, b in sorted(edges):
        s += f'<line x1="{X[a]:.1f}" y1="{Y[a]:.1f}" x2="{X[b]:.1f}" y2="{Y[b]:.1f}" data-a="{a}" data-b="{b}"/>'
    s += '</g><g class="nodes">'
    for i, k in enumerate(keys):
        p = posts[i]; t = p['title'].strip(); words = len(text_of(p['html']).split())
        r = min(11, 3.2 + (words ** .5) / 9); yr = p['published'][:4]
        s += (f'<a href="{rel(frm, k)}" data-i="{i}" data-t="{E(t)}" data-d="{E(dlong(p["published"], "el"))}" aria-label="{E(t)}">'
              f'<circle class="y{yr}" cx="{X[i]:.1f}" cy="{Y[i]:.1f}" r="{r:.1f}"/></a>')
    s += '</g></g></g></svg></div>\n'
    # ο ίδιος χάρτης στον χώρο: η ίδια διάταξη δυνάμεων σε τρεις διαστάσεις
    rng3 = np.random.default_rng(11); Q = rng3.uniform(-1, 1, (n, 3)); t = .12
    for it in range(450):
        d = Q[:, None, :] - Q[None, :, :]; dist = np.linalg.norm(d, axis=2) + 1e-6
        F = (d / dist[..., None] * (kk * kk / dist)[..., None]).sum(1)
        dv = Q[E_[:, 0]] - Q[E_[:, 1]]; dl = np.linalg.norm(dv, axis=1)[:, None] + 1e-6
        att = dv / dl * (dl * dl / kk)
        np.add.at(F, E_[:, 0], -att); np.add.at(F, E_[:, 1], att)
        F -= Q * .05
        L_ = np.linalg.norm(F, axis=1)[:, None] + 1e-9
        Q += F / L_ * np.minimum(L_, t); t *= .992
    Q -= Q.mean(0); Q /= np.abs(Q).max()
    nodes3 = []
    for i, k in enumerate(keys):
        p = posts[i]; words = len(text_of(p['html']).split())
        nodes3.append([round(float(Q[i, 0]), 4), round(float(Q[i, 1]), 4), round(float(Q[i, 2]), 4), round(min(11, 3.2 + (words ** .5) / 9), 1),
                       int(p['published'][:4]), p['title'].strip(), dlong(p['published'], 'el'), rel(frm, k)])
    s += ('<div class="mapbox3" hidden><canvas class="map3" aria-label="Ο χάρτης των κειμένων στον χώρο· σύρετε οριζόντια για να τον γυρίσετε"></canvas>'
          '<div class="maplabel" hidden></div></div>\n')
    s += '<script type="application/json" id="map3d">' + json.dumps({'n': nodes3, 'e': [list(map(int, e)) for e in sorted(edges)]}, ensure_ascii=False).replace('</', '<\\/') + '</script>\n'
    s += '<p class="legend"><span class="k y2026"></span>2026 <span class="k y2025"></span>2025 · μέγεθος σημείου: μήκος κειμένου</p>\n'
    s += '</main>\n' + footer(frm) + '</body>\n</html>\n'
    write(frm, s)
def run():
    global NEAR, BYPATH
    BYPATH = {p['path']: p for p in posts}
    NEAR = near.neighbours({p['path']: text_of(p['html']) for p in posts}, k=5)
    xartis()
    epistoles()
    for l in LANGS: library(l)
    issues_build()
    for i, p in enumerate(posts):
        alts = {'el': p['path']}
        for l, g in trans.get(p['url'], {}).items(): alts[l] = g['path']
        page(p, 'el', alts, posts[i+1] if i+1 < len(posts) else None, posts[i-1] if i > 0 else None)
        for l, g in trans.get(p['url'], {}).items():
            page(g, l, alts)
    for g in orphans: page(g, g['lang'], {g['lang']: g['path']})
    # βιβλίο
    src = os.path.join(ROOT, 'tools', 'ek')
    dst = os.path.join(OUT, 'ek')
    if os.path.isdir(dst): shutil.rmtree(dst)
    shutil.copytree(src, dst)
    # τροφοδοσία, χάρτης
    now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    feed = f'<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="el"><title>ivan.gr</title><link href="{SITE}/"/><link rel="self" href="{SITE}/feed.xml"/><id>{SITE}/</id><updated>{now}</updated><author><name>Ιβάν Δ. Αθανασόπουλος</name></author>\n'
    for p in posts[:30]:
        feed += f'<entry><title>{E(p["title"].strip())}</title><link href="{SITE}/{p["path"]}"/><id>{SITE}/{p["path"]}</id><published>{p["published"]}</published><updated>{p["updated"]}</updated><summary>{E(excerpt(text_of(p["html"]), 400))}</summary></entry>\n'
    write('feed.xml', feed + '</feed>\n')
    urls = ['', 'keimena/', 'xartis/'] + [HOME[l] for l in LANGS[1:]] + ['ek/'] + ([f'fylla/{i["date"]}/' for i in ISSUES] + ['fylla/'] if ISSUES else []) + [p['path'] for p in posts] + [g['path'] for d in trans.values() for g in d.values()] + [g['path'] for g in orphans]
    write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{SITE}/{u}</loc></url>\n' for u in urls) + '</urlset>\n')
    write('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
    og_save()
    print('posts', len(posts), 'translations', sum(len(d) for d in trans.values()), 'orphans', len(orphans))

if __name__ == '__main__':
    run()
