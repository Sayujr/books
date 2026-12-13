#!/usr/bin/env python3
"""Fetch public genre/subject data for every read and to-read book in the Goodreads export and write book-meta.json
{id:{genres:[], subjects:[top 8], pages, fiction:bool|null, source:[...]}}.  Cached: reruns only fetch ids not yet present.
Open Library search (work level, batched by ISBN) is the main source; Google Books (keyless) is used when it answers.
About 1 request per second per host."""
import csv, json, os, re, sys, time, urllib.request, urllib.parse
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
CSV = os.path.join(ROOT, 'data-src', 'goodreads_library_export.csv')
OUT = os.path.join(ROOT, 'book-meta.json')
UA = {'User-Agent': 'books-site-meta/1.0'}
last = {}
def get(url, host):
    wait = 1.0 - (time.time() - last.get(host, 0))
    if wait > 0: time.sleep(wait)
    last[host] = time.time()
    req = urllib.request.Request(url, headers=UA)
    try:
        return json.load(urllib.request.urlopen(req, timeout=60))
    except urllib.error.HTTPError as e:
        if e.code == 429: return 'RATE'
        return None
    except Exception:
        return None

RULES = [  # (genre, regex on lowercased subject); word boundaries keep stray substrings (serial, wit and, law) from tagging a book
 ('translation', r'\btranslations? (into|from)|\btranslated\b|\b(japanese|french|russian|german|spanish|italian|chinese|korean|arabic|latin american|swedish|norwegian|portuguese|turkish|polish|czech|hebrew|persian|greek|danish|dutch|icelandic|hungarian|bengali|hindi|urdu|yiddish|finnish) (fiction|literature|novel|poetry)'),
 ('scifi', r'science fiction|dystopi|\bfantasy\b|cyberpunk|space opera|time travel|\baliens?\b|\bwizards?\b|\bdragons?\b|post-apocalyptic|speculative fiction'),
 ('crime', r'detective and mystery|mystery (fiction|&|and) |mystery stories|\bcrime (fiction|novels?|stories)|\bthrillers?\b|\bsuspense\b|\bespionage\b|\bspy stories|\bnoir\b|police procedural|legal thriller'),
 ('adventure', r'\badventure|\bthrillers?\b|\bsuspense\b|\bsurvival\b|war stories|\bespionage\b|\bquests?\b|\bcastaway|\bshipwreck'),
 ('humour', r'\bhumou?r\b|\bhumorous\b|\bcomic (novel|fiction)|\bsatire\b|\bparody\b|\bwit and humou?r'),
 ('poetry', r'\bpoetry\b|\bpoems\b|\bpoets\b|\bverse\b'),
 ('history', r'\bhistory\b|\bhistorical\b|\bancient\b|\bmedieval\b|world war|\bcivilization|\bempires?\b|\bcolonial|\brevolution\b|\brenaissance\b'),
 ('science', r'\bscience\b|\bphysics\b|\bchemistry\b|\bbiology\b|\bmathematics\b|\bastronomy\b|\bcosmology\b|\bevolution\b|\bgenetics\b|\bneuroscience\b|\becology\b|\bnatural history\b|\btechnology\b|\bmedicine\b'),
 ('philosophy', r'\bphilosoph|\bethics\b|\bmetaphysic|\bepistemolog|\bexistential|\bstoic'),
 ('memoir', r'\bbiograph|\bmemoirs?\b|\bautobiograph|\bdiaries\b|personal narratives'),
 ('india', r'\bindia\b|\bindic\b|\bhindu|\bbengal|\bmumbai|\bbombay\b|\bdelhi\b|\bcalcutta\b|\bpunjab|\btamil|\bkashmir|\bsouth asia|\bgandhi\b|\bbuddhis'),
 ('lit', r'literary|general fiction|fiction, general|contemporary fiction|psychological fiction|domestic fiction|bildungsroman|literature and fiction|fiction, literary'),
 ('classics', r'\bclassics?\b|great books|open_syllabus|\bnobel'),
 ('psychology', r'\bpsycholog|\bcognition\b|\bbehaviou?r\b'),
 ('politics', r'\bpolitic|\bdemocra|\bnationalism\b|\bdiplomacy\b|\btotalitarian|\bpropaganda\b|\bsociolog'),
 ('economics', r'\beconomic|\bcapitalism\b|\bfinance\b|\bbusiness\b|\bmanagement\b|\bentrepreneur|\binvesting\b'),
 ('religion', r'\breligio|\bchristian|\bislam|\btheology\b|\bspiritual|\bbible\b|\bmyth'),
]
FICTION = re.compile(r'fiction|novel|stories|fantasy|romance|mystery|thriller|drama|poetry|poems|plays|juvenile literature|short stories|comics|graphic novels')
NONFIC = re.compile(r'non-?fiction|biograph|history|science|philosoph|essays|economics|politics|psycholog|self-help|guide|handbook|reference|textbook|memoir|religion')
BADSUB = re.compile(r'^(nyt:|award:|series:|large type|accessible book|protected daisy|in library|lending library|reading level|internet archive|overdrive|open_syllabus|long now|new york times|bestseller|collection|staff picks|readers|popular|ficci[oó]n|romans|hommes|manuals?$|\d+$)|[^\x00-\x7f]', re.I)

def classify(subjects, extra_cats, year):
    text = [s.lower() for s in subjects + extra_cats]
    genres = []
    for g, rx in RULES:
        if any(re.search(rx, t) for t in text): genres.append(g)
    fic = None
    if text:
        f = any(FICTION.search(t) and 'non-fiction' not in t and 'nonfiction' not in t for t in text)
        n = any(NONFIC.search(t) for t in text)
        fic = bool(f and not (n and not any(re.search(r'^fiction|fiction$|novel|stories', t) for t in text))) if (f or n) else None
    if fic is False:  # nonfiction (essays, letters, reference) is never literary fiction, crime or humour
        genres = [g for g in genres if g not in ('lit', 'crime', 'humour', 'adventure')]
    if fic and year and year < 1930 and 'classics' not in genres: genres.append('classics')
    if fic and 'lit' not in genres and not set(genres) & {'scifi', 'crime', 'humour', 'poetry'} and re.search(r'fiction|novel', ' '.join(text)): genres.append('lit')
    return genres, fic

def cleansubs(subs):
    out, seen = [], set()
    for s in subs:
        s = (s or '').strip()
        if not s or BADSUB.search(s) or len(s) > 48: continue
        k = s.lower()
        if k in seen: continue
        seen.add(k); out.append(s)
    return out[:8], out

def isbn_of(r):
    for c in ('ISBN13', 'ISBN'):
        v = re.sub(r'[^0-9Xx]', '', r[c] or '')
        if v: return v
    return ''

# genre removals decided by hand where the public subjects mislead (title substring -> genres to drop)
OVERRIDES = {'Curious Incident of the Dog': ['crime'], 'Molloy': ['crime'], 'The Guide': ['humour'], 'Montaigne': ['lit']}

def reclassify():
    meta = json.load(open(OUT)); rows = {r['Book Id']: r for r in csv.DictReader(open(CSV, encoding='utf-8'))}
    for bid, m in meta.items():
        try: yr = int(rows[bid]['Original Publication Year'] or 0)
        except Exception: yr = 0
        m['genres'], fic = classify(m['subjects'], [], yr)
        if m['fiction'] is None: m['fiction'] = fic
        for k, drop in OVERRIDES.items():
            if k in rows[bid]['Title'] or k in rows[bid]['Author']: m['genres'] = [g for g in m['genres'] if g not in drop]
    json.dump(meta, open(OUT, 'w'), separators=(',', ':')); print('reclassified', len(meta))

def main():
    if '--reclassify' in sys.argv: return reclassify()
    rows = [r for r in csv.DictReader(open(CSV, encoding='utf-8')) if r['Exclusive Shelf'] in ('read', 'to-read')]
    meta = json.load(open(OUT)) if os.path.exists(OUT) else {}
    todo = [r for r in rows if r['Book Id'] not in meta]
    print('to fetch', len(todo), 'cached', len(meta), flush=True)
    google_ok = True; g429 = 0
    def save(): json.dump(meta, open(OUT, 'w'), separators=(',', ':'))
    # pass 1: Open Library work-level search batched by ISBN
    with_isbn = [r for r in todo if isbn_of(r)]
    found = {}
    for n in range(0, len(with_isbn), 15):
        b = with_isbn[n:n + 15]
        q = 'isbn:(' + ' OR '.join(isbn_of(r) for r in b) + ')'
        d = get('https://openlibrary.org/search.json?' + urllib.parse.urlencode({'q': q, 'limit': 100, 'fields': 'key,isbn,subject,number_of_pages_median,first_publish_year'}), 'ol')
        if isinstance(d, dict):
            for doc in d.get('docs', []):
                isb = set(doc.get('isbn') or [])
                for r in b:
                    if isbn_of(r) in isb and r['Book Id'] not in found: found[r['Book Id']] = doc
        print('ol isbn', n + len(b), '/', len(with_isbn), 'hits', len(found), flush=True)
    for i, r in enumerate(todo):
        bid = r['Book Id']; src = []; subs = []; cats = []; pages = None
        doc = found.get(bid)
        if not doc:  # title and author search
            t = re.sub(r'\s*\([^)]*\)', '', r['Title'])
            d = get('https://openlibrary.org/search.json?' + urllib.parse.urlencode({'title': t, 'author': r['Author'], 'limit': 1, 'fields': 'key,title,subject,number_of_pages_median,first_publish_year'}), 'ol')
            if isinstance(d, dict) and d.get('docs'): doc = d['docs'][0]
        if doc:
            subs = doc.get('subject') or []; pages = doc.get('number_of_pages_median'); src.append('openlibrary')
        isb = isbn_of(r)
        if google_ok and (isb or True):
            q = 'isbn:' + isb if isb else 'intitle:' + re.sub(r'\s*\([^)]*\)', '', r['Title']) + ' inauthor:' + r['Author']
            g = get('https://www.googleapis.com/books/v1/volumes?' + urllib.parse.urlencode({'q': q, 'maxResults': 1}), 'g')
            if g == 'RATE':
                g429 += 1
                if g429 >= 3: google_ok = False; print('google books quota reached, skipping it', flush=True)
            elif isinstance(g, dict) and g.get('items'):
                g429 = 0
                vi = g['items'][0].get('volumeInfo', {})
                cats = vi.get('categories') or []
                if not pages and vi.get('pageCount'): pages = vi['pageCount']
                if cats: src.append('googlebooks')
        top, allsubs = cleansubs(subs)
        try: yr = int(r['Original Publication Year'] or 0)
        except: yr = 0
        genres, fic = classify(allsubs, cats, yr)
        try: csvp = int(r['Number of Pages'] or 0)
        except: csvp = 0
        meta[bid] = {'genres': genres, 'subjects': top, 'pages': csvp or pages or None, 'fiction': fic, 'source': src}
        if i % 25 == 0:
            save(); print('book', i, '/', len(todo), flush=True)
    save(); print('done', len(meta))
if __name__ == '__main__': main()
