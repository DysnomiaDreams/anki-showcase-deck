# What vanilla Anki can do

Take machines apart in 3D, run electric and pneumatic circuits, interact with chemical reactions, or let a card listen while you play the kalimba. All of this runs in plain Anki: no add-ons, no internet, fully compatible with AnkiDroid.

[![Short preview: a cannonball goes into orbit, a motor is put into a circuit and opened in 3D, King Midas turns things to gold, all cards run at once](preview.gif)](https://cdn.jsdelivr.net/gh/DysnomiaDreams/anki-showcase-deck@5b2b5329d49a2a643af2f5e1da322218f211cb50/Anki_Study_Session.mp4)

**[▶ Watch the video with sound](https://cdn.jsdelivr.net/gh/DysnomiaDreams/anki-showcase-deck@5b2b5329d49a2a643af2f5e1da322218f211cb50/Anki_Study_Session.mp4)** (2:29)

These are samples of the note types I made for my own learning. They're tailored to my needs, and I never expected to share them. The cards are only examples: take them apart, put your own content in, and learn your own way.

## Try it

1. **[Download the example cards](https://github.com/DysnomiaDreams/anki-showcase-deck/raw/HEAD/Anki_Showcase_Deck.apkg)** (9 MB, version 10, 25 December 2026)
2. Open the file with Anki or AnkiDroid.
3. Start with the subdeck **00 Start here**, or jump straight into any other one.

Every card in the video is in there; for the video the windows are enlarged and a few buttons hidden, so you can see the details. Works with a recent version of Anki on a computer and with AnkiDroid. Not tested on iPhone.

## What's inside

71 example cards, one subdeck per note type:

![Four cards: a 3D engine pulled apart, a running motor in 3D, the myth of King Midas and a live star map with Orion](preview.png)

| What it is | What you can do | Subdeck |
|---|---|---|
| **Anki glossary** | tap a marked word on any card: a short explanation, then a full page with pictures, links and models, in English, Spanish, German and Arabic | 01 Sentences, 09 Own glossary words |
| **Pop-up dictionary for Anki** | tap any other word: meaning, word origin and translations, offline (here a small sample; [build a full one](#how-it-works-in-my-own-anki)) | 01 Sentences |
| **3D models on Anki cards** | tap the answer of a sentence and the machine opens: turn, run and take apart an engine, a gearbox, a differential, a relay, a motor, a battery, a shock absorber, a jack, a steam engine; or find the piece that is missing | 01 Sentences |
| **Chemistry and the periodic table** | burn methane bond by bond, turn a molecule, open an atom, see its place in the table | 01 Sentences |
| **Biology simulations** | repair a pancreas cell so that it releases insulin, pull the diaphragm and breathe | 01 Sentences |
| **Anki geography** | drag Italy and Japan to their place on the map | 02 Map |
| **Electrical circuits** | pick the missing part from the menu, add the missing wire, run the circuit, measure it, build your own; hold a running motor, a relay or a fuse to open it in 3D | 03 Circuits |
| **Pneumatic circuits** | turn on the air, press the button and watch the cylinder move; lay the missing hose; hold a part to see its symbol and a cut through the real one | 03 Circuits |
| **Labelled images** | label a volcano, similar to image occlusion, in several languages | 04 Labelled image |
| **Anki sky map and astronomy** | find constellations in a live star map you can move and zoom, steer the Moon through the shadow of the Earth | 05 Stars, 01 Sentences |
| **Computer science** | fill in the table of a logic gate, open it and look inside; train a small neural network | 06 Computer science, 01 Sentences |
| **Maths and physics** | solve a problem step by step, drop balls until they form a bell curve, fire Newton's cannon into orbit | 07 Maths, 01 Sentences |
| **Music** | play "Korobeiniki" or "Ode to Joy" on the kalimba while the card listens through the microphone and shows every wrong note; hear and see a polyrhythm | 08 Kalimba, 01 Sentences |
| **Mythology** | tap King Midas and watch his story, drawn in the style of a Greek vase | 01 Sentences |
| **Language learning** | one card, up to four languages, typed answers | 01 Sentences |

00 Start here explains every note type on one short card. 10 Credits lists sources and licences.

A glossary page opens as a window over the card. ✖, a tap beside it or the Escape key closes it.

## Make your own cards

Add a note and pick a type that starts with **Showcase**. The cards in **00 Start here** explain each one with an example you can copy. *Showcase Sentence* is the easiest. Sizes, colours and texts are settings at the top of each note type's Styling.

## How it works in my own Anki

The note types here are the ones I use myself. What makes them useful every day is the data behind them, and most of that isn't in this deck because of its size:

| | In this deck | In my own Anki |
|---|---|---|
| **Dictionary** | about 900 words, the ones on these cards | ten dictionaries for German, Spanish, English and Arabic: Wiktionary, Ding, FreeDict, Arabic WordNet and others, about 430 MB |
| **Places** | – | tap a place name for its map and facts: 60,000 places, made from Wikidata, Wikipedia and Natural Earth |
| **Glossary** | the pages these cards need | hundreds of pages that grew with my cards |

**A card alone isn't enough.** If you copy only a template, a tap finds nothing. This is what works together, all without add-ons:

1. **Files in Anki's media folder.** Every script, dictionary, map and 3D model is a file in `collection.media`. The names start with `_`, so Anki doesn't treat them as unused.
2. **Settings in the Styling.** They name the files a note type loads: `--dict-packs` for dictionaries, `--gl-files` for glossary lists.
3. **A hidden list in the first card template.** It names the same files, so an export with media takes them along.
4. **An order for every tap.** First the note's own *Glossary* field, then the glossary lists and pages, then the dictionary.

### Build a full dictionary

You need Python 3.8 or newer. Example for German:

1. **Download the word list** of your language from [kaikki.org](https://kaikki.org/dictionary/) (choose the language, then "JSONL data"; German is 1 GB).
2. **Download [make_dictionary.py](make_dictionary.py)** into the same folder and run
   ```
   python make_dictionary.py kaikki.org-dictionary-German.jsonl de 10
   ```
   German gives 344,000 words and forms in 110 files, 13 MB together.
3. **Copy the new files** from the folder `dictionary` into `collection.media`, restart Anki and sync. The top of the script says where that folder is.
4. **Name the dictionary** in Browse → Cards → Styling, in every note type that should use it:
   ```
   --dict-packs: "de_v10 en es";
   ```

Now a tap on almost any German word opens its meaning, forms and origin. It works the same way for other languages. The explanations are in English, because the list comes from the English Wiktionary. The script also describes the file format, in case you have another source.

### Add your own glossary

- **A short explanation:** one line in the *Glossary* field of a note: `espresso = en: strong coffee | es: café fuerte`
- **A word for all cards:** a note of the type *Showcase Glossary Word*.
- **A full page with a 3D machine or a living cell:** copy `_gl_show_engine.js` or `_gl_show_insulin2.js` in the media folder. The card *3D machines and cells* in 00 Start here shows it step by step.

## Good to know

- The cards never read or change your review intervals.
- The 3D machines are my own drawings with sizes from makers' data sheets, not made or approved by these makers.
- Models are simplified for learning. The circuits are not instructions for real wiring or real compressed air.
- Made with Claude (AI). The Arabic and German texts were not checked by a native speaker.
- This is a hobby project, shared as it is.

## Licence and credits

Free, [CC BY-SA 4.0](LICENSE): use, change and share it, link back here and keep the same licence. These parts keep their own licences:

| What | From | Licence |
|---|---|---|
| Constellation figures | traced from the Stellarium illustrations by Johan Meuris | [Free Art License](https://artlibre.org/licence/lal/en/) |
| Constellation lines | Stellarium | CC BY-SA 4.0 |
| Star data | d3-celestial, Olaf Frohn | BSD 3-Clause |
| Dictionary, also the one you build with `make_dictionary.py` | Wiktionary contributors via kaikki.org, shortened | CC BY-SA 4.0 |
| Facts and names | Wikidata | CC0 |
| Maps | Natural Earth | public domain |
| Protein shapes | Protein Data Bank | CC0 |
| Melodies and text | Beethoven, Schiller, Russian folk tune | public domain |
| Fonts | see `_fonts_ofl_v1.txt` and `_fonts_ofl_latin_v1.txt` in the deck | SIL Open Font License 1.1 |
| MathJax | mathjax.org | Apache 2.0 |
| d3-geo, d3-array | Mike Bostock | ISC |
| anki-persistence | Simon Lammer | MIT |

Full licence texts of the libraries: [THIRD_PARTY_LICENSES.txt](THIRD_PARTY_LICENSES.txt), also inside the deck.
