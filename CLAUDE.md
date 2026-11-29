# LivingBots Tarot: Oscar's Reading Room

A teaching website where Oscar, the LivingBots clairvoyant, gives you a tarot reading and teaches each card as it comes up. Built by Tim Livingston, a middle school CS teacher in Florida, as part of the LivingBots curriculum (livingbots.io). The audience is students in grades 6 to 9 and the teachers who use LivingBots.

## Voice and content rules
- No em dashes anywhere, in copy or comments. Use periods.
- Short, punchy sentences. Warm and direct, like a teacher talking, not a brand.
- Honest framing. Tarot is a reflection and storytelling tool, not fortune-telling that works. The page says so plainly ("Can the cards really see the future? No."). Keep that.
- Kid-safe. Death is "change, not dying." The Devil is about habits and loose chains, never alcohol (Whiskey's name is a Celtic nod; keep focus on her garden, black metal and resilience).
- Oscar's catchphrase: "The ball shows the past. The future is yours to build." His crystal ball sees the past, not the future.

## Files
- `index.html`: the whole site. One file (HTML, CSS, JS, inline SVG). No build step. Open it in a browser. It loads only its own files from `art/` and `fonts/`. Nothing from outside services (no Google Fonts, no analytics), which keeps the privacy note in the footer true. Keep it that way.
- `fonts/`: self-hosted Latin subsets of IM Fell English, IM Fell English SC and Alegreya Sans (SIL OFL, see `fonts/LICENSE.txt`). The `@font-face` rules are at the top of the `<style>` block.
- `art/cards/`: Tim's 22 Major Arcana illustrations, `00.webp` to `21.webp`. Each is 480x800 webp (3:5) with rounded corners baked in. The numeral, frame and title are part of the art. Originals were about 990x1590 PNG; they were trimmed to the card edge and fit to 3:5. To swap in new art, run `python tools/prep_cards.py 08_Strength.png ...` (or `8:file.webp` when the name has no number). Then check the card's `scene`/`swaps` text still matches the picture.
- `art/oscar/`: Tim's Oscar fortune-reader set. Seven poses (`main` = empty palm, `with-ball`, `shuffling`, `revealing`, `thats-me`, `calm`, `eye-closed-pose`), all 640x800 webp on ONE shared canvas with registered feet, so they swap in place. Never trim them one by one. Also `ball-layer.webp` (ball on the same canvas, sits behind `main`), `eye-open`/`eye-closed.webp` (blink patch) and the favicons. Positions for the ball and eye come from Tim's asset-map.json (ball center 80.44% / 36.24%, 13.7% wide; eye 49.55% / 14.2%, 8.39% wide).
- `art/backs/`: Tim's card back art, one per deck. Each is 600x1000 webp (3:5, same as the card faces) with rounded corners baked in. To add a deck, drop in a 3:5 image and add a line to `DECKS`.
- `data/major-arcana-casting.csv`: Tim's original casting sheet (source of truth for scenes, symbol swaps, Reverse Bot lines). Note the fixes below.
- `reference/rws-major-arcana-inspo.jpg`: the Rider-Waite-Smith Major Arcana grid Tim started from.
- `tools/prep_cards.py`: turns new card art into `art/cards/NN.webp`.
- `tests/smoke.py`: Playwright smoke test (runs a full reading, checks for JS errors and horizontal overflow).
- `tests/shuffle_match.py`: runs 7 real readings in the browser and checks `mission/solution.py` draws the same seed and cards.
- `mission/`: the Python shuffle mission for class. `starter.py` (student TODOs), `check.py` (step-by-step grader with stored answers, no key needed), `oscar_deck.py` (deck data copied from index.html), `oscar_random.py` (cyrb53, mulberry32, per-card reversal roll, ported to 32-bit Python math), `solution.py` (answer key), `README.md` (student handout plus teacher notes).
- `.github/workflows/pages.yml`: deploys to GitHub Pages on push to `main`. Publishes `index.html`, `art/` and the mission files, but not `solution.py`.

## Keep Python and the site in sync
If you change `C` order, `TOPICS`, `FEELS`, `SPREADS`, `WORDS`, the weight bonuses, the fan size, the seed text or the hash/PRNG in index.html, update `mission/oscar_deck.py` / `oscar_random.py` / `solution.py` to match, regenerate the `EXPECTED` block in `mission/check.py` from `solution.py`, and run `python tests/shuffle_match.py`.

## How index.html is organized
Sections: `#read` (Oscar + form + fan + spread + reading log; see Reading flow below), `#learn` (deck structure, history timeline, how readings work, reversals, Fool's Journey, honest note), `#cards` (22-card codex with search and detail panel), `#how` (live seed, weights and reversal chance from the last reading).

Reading flow (`#read`) has two modes, switched by `readingMode(on)`:
- Asking: `#askpane` shows h1, lede and the form, in Tim's order: name (small, optional), spread, question, topic, feeling, deck tiles, then the Shuffle button with the Reverse Bots toggle. Reverse Bots default OFF; the choice is saved as `revOn` in localStorage.
- Reading: the form hides and `#recap` shows the question plus topic, feeling, spread and Reverse Bots state, with a "New question" button that goes back to asking (clears the stage, resets Oscar). Oscar (sticky, up to 360px wide) and the cards share the screen.
- Card sizes are % of their container so they fit any width: fan cards 14% wide with -2.4% margins (phone 16.5% / -3.5%, so each card's center stays tappable). Spreads use `--cw`: one card 280px, three cards 250px, Crew spread is one row of five in reading order (phone wraps 3 + 2).
- Shuffling: `showWholeDeck(done)` shows all 22 backs fanning out wide, gathering into a pile, then the nine fan cards rise in (`.fan.enter`). It is only a show; the draw already happened in `shuffle()`. Oscar's "nine cards have drifted toward you" line waits until the fan appears. Reduced motion skips it.
- After the summary, an "Ask Oscar something else" box (`.again`) reshuffles with a new question and the same settings. Its link opens the full form.

Script landmarks (all inside one `{ }` block at the end of body):
- `HISTORY`: one short history per card (old Italian and French names and pictures, what Waite and Smith changed in 1909). Shown first in the card pop-up and in "Learn this card". Tim wants history and tradition, not descriptions of the art.
- `SHEET`: `scene`, `swaps`, `rbot` arrays. `scene` is no longer shown on the page (Tim: the art speaks for itself) but is kept as notes. Started from the casting CSV. `scene` and `swaps` were rewritten to match the finished art (all cards except the Hermit, which waits on Tim naming its bot), so the art, not the CSV, is now the source of truth for what each card shows.
- `C`: the 22 cards. Each row is `[name, bot, keywords, upright, reversed, classic RWS picture, do tip, watch tip, reflection question, cast(1)/suggested(0)]`, then merged with SHEET. The card number `n` picks the art file.
- `face(c, rev)`: renders a card as an SVG wrapping `<image href="art/cards/NN.webp">`. `rev=true` rotates 180 and applies the `#revf` SVG filter (black with white lines = Reverse Bot look). Do not switch this back to a CSS filter: CSS filters on nested SVG blank out inside the 3D flip in Chrome.
- `DECKS` and `back()`: card back choices (Binary Gold default, Suit Corners, Diamond Suits, Big Gear). On screens 1200px+ in asking mode, `#deckprev` shows a big preview of the chosen back on the right labeled just "Your deck" (`showDeck()`); it hides in reading mode. The chosen deck is saved in localStorage. It is only the look and never touches the seed, so the Python mission doesn't care about it.
- Oscar stage (`#ostage`) and `pose(p, backMs)`, `seeCard(c, rev)`, `blink(ms)`: layers are glow, ball layer, card-in-ball (`#oseen`), body pose, eye patch. Ball, glow and blink only show in the `main` pose. Shuffle shows `shuffling` then back to main. Deal shows `revealing`. Each flip puts that card in the ball (reversed = dark and upside down) and shows `thats-me` for Oscar's own card, `calm` for Reverse Bots, Death or the Tower, then back to main. The summary clears the ball and does a long blink. Reduced motion turns off the pulse and blinking.
- `TOPICS`, `FEELS`, `SPREADS`, `WORDS`: the "random but calculated" knobs.
- `shuffle()`: builds the seed text `name|question|topic|feel|spread|YYYY-MM-DD`, hashes with `cyrb53`, seeds `mulberry32`, weights cards (base 1, topic +1.6, feeling +1.0, keyword +1.3 each), draws 9 with weighted sampling (key = u^(1/w)), then shuffles their order for the fan.
- `deal()`: the user's picks map to positions. Each pick gets a seeded reversal roll against `revP` (from FEELS, or 0 if reversals are off).
- `reading(d)`: Oscar's line for a card in a position plus a topic tip.
- `summary()`: closing reading based on which journey row dominates, reversal count, and special combos (Fool, Fool + World, Death or Tower).
- `renderHow()`, `renderCx()`, `detail(n)`: the explainer and codex. `detail(n)` fills `#detail` inside the `<dialog id="cardbox">` pop-up and opens it. Any `.mc` button (codex, Fool's Journey, reading log minis) and any flipped spread card opens it. Closes with the X, Esc or a click on the backdrop.
- Footer `#about`: About plus the "for fun and reflection, talk to a trusted adult" note, Privacy (no tracking, answers stay in the browser, "Forget my answers" clears localStorage) and Accessibility (WCAG 2.1 AA goal, contact via livingbots.io).
- Inputs remembered in localStorage key `oscar-tarot` (wrapped in try/catch).

## Casting (as built)
0 Fool Zero, I Magician Beta*, II High Priestess Echo*, III Empress India, IV Emperor Alpha, V Hierophant Papa, VI Lovers Romeo & Juliet, VII Chariot Foxtrot, VIII Strength November, IX Hermit Oscar, X Wheel Lima*, XI Justice Zulu*, XII Hanged Man Sierra*, XIII Death Kilo, XIV Temperance X-ray, XV Devil Whiskey, XVI Tower Hotel, XVII Star Quebec*, XVIII Moon Oscar, XIX Sun Victor, XX Judgement Yankee, XXI World Golf. (* = suggested, not locked.)

Fixes vs. the CSV, confirmed with Tim:
- The CSV's Bot column had Justice = Kilo and Death = Zulu, but the descriptions were the reverse. Built as Justice = Zulu (from Planet XYZ, signs with glowing orb hands) and Death = Kilo (Key and Low, squares side and circles side).
- CSV says Hermit = Charlie, but the scene and notes say Oscar. Built as Oscar. Oscar holds two cards (Hermit and Moon) and says "Ha. That's me." when either is drawn.
- The Sun art shows Victor alone, so Delta no longer rides on his back.
- Open question: the Hermit art is not Oscar (Oscar is on the Moon). Tim says it's a different bot; waiting on the name. Until then IX is still listed as Oscar with the old scene text.
- Unplaced bots: Charlie, Mike, Tango, Uniform, Delta. Planned for Minor Arcana court cards (Page, Knight, Queen, King).

## Bot quick reference (for writing copy)
Bots live on Planet Vector and are named down the NATO alphabet (Beta replaces Bravo). Reverse Bots are dark mirror versions from another dimension that voice each bot's doubts and fears; they look black with white accents. Zero is a new bot from Planet Binary (zero means "off" there, "first" on Vector). Oscar: gold-and-silver knight, egg-shaped head, one eye, layered skirt plates, pearlescent crystal ball set in his chest that he pulls out (empty chest socket shows). Zen, calm, clairvoyant about the past; he rescued X-ray, Yankee and Zulu before Planet XYZ fell. Alpha is Tim's alter ego (leader, says yes to everything, overloads). Yankee represents Tim's late father; treat with care.

## Roadmap ideas (ask Tim before starting any)
1. (Built: Major Arcana art is in `art/cards/`.) Real art. Reverse Bot versions use the filter; separate Reverse Bot art could replace it later.
2. Split into `index.html`, `styles.css`, `cards.js` (data), `engine.js` once it grows.
3. Minor Arcana: 56 cards, four suits (Wands, Cups, Swords, Pentacles), court cards cast with the unplaced bots.
4. (Built: see `mission/`.) Classroom tie-in: a Python version of the seeded shuffle (hash, PRNG, weighted pick) as a mission, building on the Oscar magic 8-ball wild card from Mission 6.
5. Deploy under livingbots.io. (GitHub Pages workflow is in place as the first step.)

## Testing
`pip install playwright && python -m playwright install chromium`, then `python tests/smoke.py` and `python tests/shuffle_match.py`. The smoke test must print no page errors and a scrollWidth equal to the viewport at 390px.
