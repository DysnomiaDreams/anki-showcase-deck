#!/usr/bin/env python3
"""make_dictionary.py - turns a free Wiktionary download into a pop-up dictionary for the Showcase note types.

YOU NEED   Python 3.8 or newer, nothing else. About 1 GB of free memory for a big language.
1 DOWNLOAD the word list of your language from https://kaikki.org/dictionary/ (choose the language, then the link "JSONL data").
           It is made from the English Wiktionary: words of any language, explained in English.
2 RUN      python make_dictionary.py kaikki.org-dictionary-German.jsonl de 10
           = the download, the language code, a version number. The files land in the folder "dictionary".
3 COPY     everything in that folder into Anki's folder collection.media, then start Anki again and sync.
           Windows: %APPDATA%\\Anki2\\(profile)\\collection.media   Mac: ~/Library/Application Support/Anki2/(profile)/collection.media
           Linux: ~/.local/share/Anki2/(profile)/collection.media
4 TELL the note type: Browse > Cards > Styling, put this line at the very end and save (in every note type that should use it):
           :root { --dict-packs: "de_v10 en es"; }     which dictionaries, in this order; name_vN = this version of the files
Files never change under the same name on other devices, so take a higher version number each time you build again.

SETTINGS (change them here)"""
MAX_MEANINGS = 6          # meanings kept per word
MAX_EXAMPLES = 1          # example sentences per meaning (0 = none, makes the files much smaller)
MAX_TRANSLATIONS = 3      # translations per word and language (only English words carry them in this download)
TRANSLATE_TO = ('de', 'es', 'ar', 'fr', 'it', 'pt')     # language codes of the translations that are kept
ORIGIN = True             # word origin (etymology)
FORMS = True              # inflected forms lead to their word: "ging" opens "gehen"
FILE_KB = 512             # text per file before compression; smaller files open faster, but there are more of them
OUT = 'dictionary'        # folder for the finished files

# FILE FORMAT, if you want to feed it from another source: _dict_<name>_v<N>_index.js holds {"m": description, "k": first key of
# every file}; _dict_<name>_v<N>_0001.js, 0002 ... hold lines "key<TAB>[records]", sorted by key, zlib + base64. The key is the word in
# small letters. Record: l language, w word, p word type, e language of the explanation, d meanings [text, label, [examples]],
# h extra line (gender, plural), i pronunciation, x {"et": origin}, t translations {"es": [[word, ""]]}, s source.
# Form: {"k": "f", "l": language, "w": form, "f": [[word, "what form"]], "s": source}.
import base64, json, os, re, sys, unicodedata, zlib
# How the card takes words of a language apart (German compounds, Spanish and Arabic endings). Any other language works without a rule.
RULES = {
    'ar': {"name": "Arabic", "dir": "rtl", "fold": "arabic", "min_stem": 2, "part_joiner": "\u0640", "strip": "\u064b-\u065f\u0670\u06d6-\u06ed\u0640", "loose": {"\u0623": "\u0627", "\u0625": "\u0627", "\u0622": "\u0627", "\u0671": "\u0627", "\u0649": "\u064a", "\u0629": "\u0647"}, "prefix_slots": [["\u0648", "\u0641"], ["\u0628", "\u0643", "\u0644", "\u0633", "\u062d", "\u0639", "\u0645\u0646"], ["\u0627\u0644", "\u0644\u0644", "\u0647\u0627\u0644", "\u0639\u0627\u0644"]], "suffix_slots": [["\u0644\u064a", "\u0644\u0643", "\u0644\u0647", "\u0644\u0648", "\u0644\u0627", "\u0644\u0647\u0627", "\u0644\u0646\u0627", "\u0644\u0643\u0645", "\u0644\u0643\u0646", "\u0644\u0647\u0645", "\u0644\u0647\u0646"], ["\u0646\u064a", "\u064a", "\u0643", "\u0647", "\u0647\u0627", "\u0646\u0627", "\u0643\u0645", "\u0643\u0646", "\u0647\u0645", "\u0647\u0646", "\u0648", "\u0627"]], "stem_restore": [["\u062a", "\u0629"], ["\u0627", "\u0649"], ["\u0648", "\u0648\u0627"]], "family": ["apc", "ajp", "arz", "acm", "afb", "ary", "aeb", "arq", "ayl", "ayp", "acw", "ars", "apd", "shu", "acx", "ssh", "abv", "adf", "ayh", "acq", "aao", "jye", "mey", "pga", "sqr", "xaa", "aju", "yhd", "jrb", "ajt", "yud"], "varieties": {"ar": "MSA", "apc": "Levantine", "ajp": "Levantine (S)", "arz": "Egyptian", "acm": "Iraqi", "afb": "Gulf", "ary": "Moroccan", "aeb": "Tunisian", "arq": "Algerian", "ayl": "Libyan", "ayp": "N. Mesopotamian", "acw": "Hijazi", "ars": "Najdi", "apd": "Sudanese", "shu": "Chadian", "acx": "Omani", "ssh": "Shihhi", "abv": "Baharna", "adf": "Dhofari", "ayh": "Hadrami", "acq": "Ta'izzi-Adeni", "aao": "Saharan", "jye": "Judeo-Yemeni", "mey": "Hassaniya", "pga": "Juba", "sqr": "Siculo-Arabic", "xaa": "Andalusian", "aju": "Judeo-Moroccan", "yhd": "Judeo-Iraqi", "jrb": "Judeo-Arabic", "ajt": "Judeo-Tunisian", "yud": "Judeo-Tripolitanian"}},
    'de': {"name": "German", "dir": "ltr", "fold": "lower", "compound": {"joints": ["", "s", "es", "n", "en", "e", "er"], "min_part": 3, "max_parts": 4}},
    'es': {"name": "Spanish", "dir": "ltr", "fold": "lower", "min_stem": 2, "suffix_slots": [["me", "te", "se", "nos", "os", "lo", "la", "los", "las", "le", "les"], ["me", "te", "se", "nos", "os", "lo", "la", "los", "las", "le", "les"]], "unaccent_after_suffix": {"\u00e1": "a", "\u00e9": "e", "\u00ed": "i", "\u00f3": "o", "\u00fa": "u"}, "stem_restore": [["mo", "mos", "nos"], ["a", "ad", "os"], ["e", "ed", "os"], ["i", "id", "os"]]},
}


def key(word, lang):
    word, rule = unicodedata.normalize('NFC', word.replace('\u2019', "'")).strip(), RULES.get(lang, {})
    if rule.get('strip'):
        word = re.sub('[' + rule['strip'] + ']', '', word)
    return ''.join(rule.get('loose', {}).get(c, c) for c in word).lower()


def record(d, lang):
    meanings = []
    for s in d.get('senses', []):
        text = (s.get('glosses') or [''])[-1]
        if not text or 'form-of' in s.get('tags', []):
            continue
        ex = [e['text'][:300] for e in s.get('examples', []) if e.get('text')][:MAX_EXAMPLES]
        label = ', '.join((s.get('topics') or [])[:1])
        meanings.append([text, label, ex] if ex else [text, label])
    if not meanings:
        return None
    r = {'s': 'wkt-en', 'l': lang, 'w': d['word'], 'p': d.get('pos', ''), 'e': 'en', 'd': meanings[:MAX_MEANINGS]}
    tags = [t for s in d.get('senses', []) for t in s.get('tags', [])]
    gender = next((t for t in tags if t in ('masculine', 'feminine', 'neuter')), '')
    plural = next((f['form'] for f in d.get('forms', []) if f.get('form') and set(f.get('tags', [])) - {'definite', 'indefinite'} in ({'plural'}, {'plural', 'nominative'})), '')
    extra = ' \u00b7 '.join(x for x in (gender, plural and 'pl. ' + plural) if x)
    if extra:
        r['h'] = extra
    ipa = next((x['ipa'] for x in d.get('sounds', []) if x.get('ipa')), '')
    if ipa:
        r['i'] = ipa
    if ORIGIN and d.get('etymology_text') and 'Etymology tree' not in d['etymology_text']:
        r['x'] = {'et': d['etymology_text'][:800]}
    t = {}
    for x in d.get('translations', []):
        c = x.get('lang_code') or x.get('code')
        if c in TRANSLATE_TO and c != lang and x.get('word') and len(t.get(c, [])) < MAX_TRANSLATIONS:
            if x['word'] not in [y[0] for y in t.get(c, [])]:
                t.setdefault(c, []).append([x['word'], ''])
    if t:
        r['t'] = t
    return r


def main():
    if len(sys.argv) != 4 or not sys.argv[3].isdigit():
        sys.exit(__doc__)
    source, name, version = sys.argv[1], sys.argv[2], int(sys.argv[3])
    words, forms = {}, {}
    with open(source, encoding='utf-8') as f:
        for n, line in enumerate(f, 1):
            if n % 100000 == 0:
                print(n, 'lines read')
            d = json.loads(line) if line.strip() else {}
            if not d.get('word'):
                continue
            r = record(d, name)
            if r:
                words.setdefault(key(d['word'], name), []).append(json.dumps(r, ensure_ascii=False, separators=(',', ':')))
            if FORMS:
                for s in d.get('senses', []):
                    what = ', '.join(t for t in s.get('tags', []) if t != 'form-of')[:60]
                    for b in s.get('form_of', []):
                        if b.get('word') and key(b['word'], name) != key(d['word'], name):
                            forms.setdefault(key(d['word'], name), {}).setdefault((d['word'], b['word']), what)
    for k, found in forms.items():
        for (form, base), what in list(found.items())[:3]:
            r = {'k': 'f', 's': 'wkt-en', 'l': name, 'w': form, 'f': [[base, what]]}
            words.setdefault(k, []).append(json.dumps(r, ensure_ascii=False, separators=(',', ':')))
    keys = sorted((k for k in words if k and '\t' not in k), key=lambda k: k.encode('utf-16-be'))      # the order JavaScript uses
    if not keys:
        sys.exit('No words found: is this the JSONL file of one language from kaikki.org?')
    os.makedirs(OUT, exist_ok=True)
    base = '_dict_%s_v%d_' % (name, version)
    head = '(self.ATDICT_DATA=self.ATDICT_DATA||{})["%s"]=%s;\n'
    first, block, size = [], [], 0

    def save():
        file = '%s%04d' % (base, len(first))
        data = base64.b64encode(zlib.compress(('\n'.join(block) + '\n').encode('utf-8'), 9)).decode()
        with open(os.path.join(OUT, file + '.js'), 'w', encoding='utf-8') as o:
            o.write(head % (file, json.dumps(data)))

    for k in keys:
        if not block:
            first.append(k)
        block.append(k + '\t[' + ','.join(words[k]) + ']')
        size += len(block[-1].encode('utf-8'))
        if size > FILE_KB * 1024:
            save()
            block, size = [], 0
    if block:
        save()
    about = {'title': name + ' (Wiktionary)', 'pack': name, 'version': version, 'compress': 'deflate', 'shards': len(first), 'keys': [name], 'mwe': 1,
             'counts': {'keys': len(keys), 'entries': len(keys)}, 'langs': {name: RULES.get(name, {'name': name, 'dir': 'ltr', 'fold': 'lower'})},
             'sources': {'wkt-en': {'name': 'Wiktionary (English edition)', 'short': 'Wiktionary en', 'licence': 'CC BY-SA 4.0', 'badge': '',
                                    'credit': 'Wiktionary contributors (kaikki.org) \u2013 CC BY-SA 4.0', 'explain': 'en'}}}
    with open(os.path.join(OUT, base + 'index.js'), 'w', encoding='utf-8') as o:
        o.write(head % (base + 'index', json.dumps({'m': about, 'k': first}, ensure_ascii=False)))
    mb = sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT) if f.startswith(base)) / 1e6
    print('%d words, %d files, %.1f MB in the folder "%s". Next: step 3 at the top of this script.' % (len(keys), len(first) + 1, mb, OUT))
    print('Line for the Styling:  :root { --dict-packs: "%s_v%d ..."; }' % (name, version))


if __name__ == '__main__':
    main()
