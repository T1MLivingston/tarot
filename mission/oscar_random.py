"""Oscar's random number tools. The same math the website uses.

You can use these without understanding every line. That's normal.
Programmers use hash functions and random number generators all the time
without writing their own.

Bonus challenge: read this file and figure out what each step does.

A note on the strange math: JavaScript (the website's language) does math on
whole numbers that are 32 bits long. Python's whole numbers can be as big as
you want. So every time a number might grow past 32 bits, we chop it back
down with "& MASK". That keeps Python and the website in step.
"""

MASK = 0xFFFFFFFF  # 32 ones in binary. "& MASK" keeps only the last 32 bits.


def imul(a, b):
    """Multiply two numbers and keep only the last 32 bits, like JavaScript's Math.imul."""
    return ((a & MASK) * (b & MASK)) & MASK


def hash_text(text):
    """Turn text into a seed number. This is the cyrb53 hash.

    Same text in, same number out. Change one letter and the number changes
    completely. That's what makes a good hash.
    """
    h1 = 0xDEADBEEF
    h2 = 0x41C6CE57
    # JavaScript reads text as UTF-16 pieces. Emoji count as two pieces.
    # Encoding to UTF-16 here makes Python read the text the same way.
    data = text.encode("utf-16-le")
    for i in range(0, len(data), 2):
        ch = data[i] | (data[i + 1] << 8)
        h1 = imul(h1 ^ ch, 2654435761)
        h2 = imul(h2 ^ ch, 1597334677)
    h1 = imul(h1 ^ (h1 >> 16), 2246822507)
    h1 ^= imul(h2 ^ (h2 >> 13), 3266489909)
    h2 = imul(h2 ^ (h2 >> 16), 2246822507)
    h2 ^= imul(h1 ^ (h1 >> 13), 3266489909)
    big = 4294967296 * (2097151 & h2) + h1
    # The website keeps only the last 32 bits of the hash as the seed.
    return big % 4294967296


def make_rng(seed):
    """Make a random number generator from a seed. This is mulberry32.

    It gives back a function. Each time you call that function, you get a
    new number from 0 up to (but not including) 1. Same seed, same numbers,
    every time.
    """
    state = seed & MASK

    def rng():
        nonlocal state
        state = (state + 0x6D2B79F5) & MASK
        t = imul(state ^ (state >> 15), 1 | state)
        t = ((t + imul(t ^ (t >> 7), 61 | t)) & MASK) ^ t
        return ((t ^ (t >> 14)) & MASK) / 4294967296

    return rng


def card_roll(seed, fan_spot, pick_order):
    """One number from 0 to 1 for the upside-down coin flip.

    Each card you pick gets its own little generator. Its seed mixes the
    reading's seed, where the card sat in the fan, and which pick it was.
    """
    mixed = (seed ^ imul(fan_spot + 1, 2654435761) ^ imul(pick_order + 7, 40503)) & MASK
    return make_rng(mixed)()
