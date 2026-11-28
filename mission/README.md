# Mission: Oscar's Shuffle

Remember Oscar's magic 8-ball from Mission 6? Ask it the same question twice and you might get two different answers. That's plain random.

Oscar's tarot deck works differently. Ask the same question on the same day and you get the same cards. Every time. Change one letter and the whole reading changes. It's **random but calculated**.

In this mission you rebuild Oscar's shuffle in Python. When you finish, your program and the website will draw the exact same cards.

## What's in this folder

| File | What it is |
| --- | --- |
| `starter.py` | Your file. Fill in the TODOs. |
| `check.py` | Tests your work one step at a time. |
| `oscar_deck.py` | The 22 cards, topics, feelings and word clues. Read it. Don't change it. |
| `oscar_random.py` | The hash and the random number generator. Use it. Bonus: figure out how it works. |
| `solution.py` | The answer key. Teachers only. No peeking. |

Put all the files in the same folder. Then run:

```
python check.py
```

You'll see five empty boxes. Your job is to fill them all.

## The big idea in five steps

**1. Your words become a number.** Your name, question, topic, feeling, spread and today's date get glued into one line of text. A *hash function* turns that text into a big number called the **seed**.

**2. Some cards get heavier.** Every card starts with weight 1. Your topic, your feeling and certain words in your question add weight to cards that fit. Heavier cards are more likely to show up. Any card can still show up.

**3. The weighted draw.** The seed starts a *random number generator*. Each card gets a random number, and its weight turns that into a key. The nine biggest keys make the fan.

**4. Mix the fan.** The *Fisher-Yates shuffle* mixes the nine cards so the heaviest one isn't always first.

**5. Deal and flip.** You pick cards from the fan. Each one gets its own coin flip for landing upside down. Upside down means a Reverse Bot is talking.

## Checkpoints with the website

Open Oscar's Reading Room in a browser. Type the exact same name, question, topic, feeling and spread you use in Python.

- **After step 1:** scroll to *How Oscar shuffles*. The seed on the page should match the seed your program prints.
- **After step 4:** the *Weights in your fan* box lists the nine fan cards. They should be the same nine as yours.
- **After step 5:** pick the same spots in the fan. Count from the left, starting at 1. You should get the same cards, upside down in the same places.

It has to be the **same day**. The date is part of the seed. Tomorrow, everything changes.

## Why can't the computer just flip a real coin?

It can't. A computer follows instructions exactly. So programmers use a formula that makes numbers that *look* random. Start it with the same seed and you get the same numbers. That's called a *pseudo-random number generator*. Video games use it for loot drops, level maps and card shuffles. Minecraft world seeds work the same way.

## Bonus missions

1. **Count it up.** Shuffle 1,000 times with different names. How often does each card reach the fan? Do heavy cards really show up more?
2. **Tune the deck.** Change `TOPIC_BONUS` to 10. What happens to the fan? Is that still fair? (Change it back after, or your cards won't match the website.)
3. **New clue.** Add a new word clue to `WORDS`, like pets or music. Which cards fit?
4. **Crack the hash.** Read `oscar_random.py`. Change one letter in your name. How many digits of the seed change?

## Can the cards really see the future?

No. Your program proves it. The cards come from your words, a little math and the date. That's it. Tarot is a way to tell stories and think about your own life. Oscar says it best: *The ball shows the past. The future is yours to build.*

---

## For teachers

**What students practice:** strings (`strip`, `lower`, `join`), lists and indexing, loops, `if` checks, dictionaries, regular expressions with `re.search`, sorting a list of tuples, swapping values, and functions that return values.

**CS ideas:** hash functions, seeds, pseudo-random number generators, weighted random sampling, the Fisher-Yates shuffle, and reproducibility.

**How it fits together:** `check.py` grades each step on its own. A student who is stuck on step 3 still gets checked on steps 4 and 5, because the checker feeds each step the right inputs from stored answers. It does not need `solution.py`, so you can hand out everything but the key.

**Python version:** 3.6 or newer. No packages to install. Works in IDLE, Thonny, Replit and similar editors.

**If the website changes:** the deck data in `oscar_deck.py` must match `index.html`. Run `python tests/shuffle_match.py` from the project folder. It runs real readings in a browser and checks that Python draws the same cards.
