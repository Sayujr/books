#!/usr/bin/env python3
"""Build picker-books.json from the Goodreads CSV export. all-books.json is left untouched because other pages read it.
Covers come from all-books.json where known, otherwise from Open Library by ISBN (stored as 'ol:<isbn>').
Format: {shelves:[names], books:[[id,title,author,stars,yearRead,cover,readCount,[shelfIdx],pages,pubYear,isbn,kind]]}  kind 0=read, 1=to-read"""
import csv, json, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
rows = list(csv.DictReader(open(os.path.join(ROOT, 'data-src', 'goodreads_library_export.csv'), encoding='utf-8')))
old = {b[4].split('/')[-1]: b[4] for b in json.load(open(os.path.join(ROOT, 'all-books.json')))['books'] if b[4]}
SKIPSHELF = {'to-read', 'read', 'currently-reading', 'on-a-break', 'never-to-be-read'}
shelves, sidx, books = [], {}, []
def isbn_of(r):
    for c in ('ISBN13', 'ISBN'):
        v = re.sub(r'[^0-9Xx]', '', r[c] or '')
        if v: return v
    return ''
def toint(x):
    try: return int(float(x))
    except: return 0
for r in rows:
    kind = {'read': 0, 'to-read': 1}.get(r['Exclusive Shelf'])
    if kind is None: continue
    ix = []
    for s in (x.strip() for x in r['Bookshelves'].split(',')):
        if not s or s in SKIPSHELF: continue
        if s not in sidx: sidx[s] = len(shelves); shelves.append(s)
        ix.append(sidx[s])
    bid = r['Book Id']; isbn = isbn_of(r)
    cover = old.get(bid) or ('ol:' + isbn if isbn else '')
    books.append([bid, r['Title'], r['Author'], toint(r['My Rating']), (r['Date Read'] or '')[:4], cover,
                  max(toint(r['Read Count']), 1 if kind == 0 else 0), ix, toint(r['Number of Pages']) or None,
                  toint(r['Original Publication Year']) or None, isbn, kind])
json.dump({'shelves': shelves, 'books': books}, open(os.path.join(ROOT, 'picker-books.json'), 'w'), separators=(',', ':'), ensure_ascii=False)
print(len(books), 'books', len(shelves), 'shelves', sum(1 for b in books if b[5].startswith('ol:')), 'ol covers')
