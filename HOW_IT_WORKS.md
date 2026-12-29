# How it works in my own Anki

The note types here are the ones I use myself. What makes them useful every day is the data behind them, and most of that isn't in this deck because of its size:

| | In this deck | In my own Anki |
|---|---|---|
| **Dictionary** | about 1,200 words, the ones on these cards | ten dictionaries for German, Spanish, English and Arabic: Wiktionary, Ding, FreeDict, Arabic WordNet and others, about 430 MB |
| **Places** | – | tap a place name for its map and facts: 60,000 places, made from Wikidata, Wikipedia and Natural Earth |
| **Glossary** | the pages these cards need | hundreds of pages that grew with my cards |

**A card alone isn't enough.** If you copy only a template, a tap finds nothing. This is what works together, all without add-ons:

1. **Files in Anki's media folder.** Every script, dictionary, map and 3D model is a file in `collection.media`. The names start with `_`, so Anki doesn't treat them as unused.
2. **Settings.** They name the files a note type loads: `--dict-packs` for dictionaries, `--gl-files` for glossary lists. The usual values of all settings stand in one file, `_code_settings_show_v3.js`; a line in the Styling always wins over it.
3. **A hidden list in the first card template.** It names the same files, so an export with media takes them along.
4. **An order for every tap.** First the note's own *Glossary* field, then the glossary lists and pages, then the dictionary.

## Build a full dictionary

You need Python 3.8 or newer. Example for German:

1. **Download the word list** of your language from [kaikki.org](https://kaikki.org/dictionary/) (choose the language, then "JSONL data"; German is 1 GB).
2. **Download [make_dictionary.py](make_dictionary.py)** into the same folder and run
   ```
   python make_dictionary.py kaikki.org-dictionary-German.jsonl de 10
   ```
   German gives 344,000 words and forms in 110 files, 13 MB together.
3. **Copy the new files** from the folder `dictionary` into `collection.media`, restart Anki and sync. The top of the script says where that folder is.
4. **Name the dictionary** in Browse → Cards → Styling. Put this at the very end, in every note type that should use it:
   ```
   :root { --dict-packs: "de_v10 en es"; }
   ```

Now a tap on almost any German word opens its meaning, forms and origin. It works the same way for other languages. The explanations are in English, because the list comes from the English Wiktionary. The script also describes the file format, in case you have another source.

## Add your own glossary

- **A short explanation:** one line in the *Glossary* field of a note: `espresso = en: strong coffee | es: café fuerte`
- **Only after answering:** `back: espresso → name_of_the_page` opens a page on the back of the card and gives nothing away on the front.
- **A word for all cards:** a note of the type *Showcase Glossary Word*.
- **A full page with a 3D machine or a living cell:** copy `_gl_show_engine.js` or `_gl_show_insulin2.js` in the media folder. The card *3D machines and cells* in 00 Start here shows it step by step.
