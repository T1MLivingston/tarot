"""Mission: Oscar's Shuffle. YOUR FILE.

Fill in each TODO. Run  python check.py  to test your work step by step.
When every step passes, run  python starter.py  for a full reading.
"""
import datetime
import re

from oscar_deck import CARDS, TOPICS, FEELS, SPREADS, WORDS
from oscar_deck import TOPIC_BONUS, FEEL_BONUS, WORD_BONUS, FAN_SIZE
from oscar_random import hash_text, make_rng, card_roll


# Step 1. Turn your answers into one line of text.
# Example: name "Maya ", question "Will I pass?", topic "school", feel "worried",
#          spread "three", day "2026-11-28"
#   gives  "maya|will i pass?|school|worried|three|2026-11-28"
# Hints: .strip() trims spaces off the ends. "|".join(a_list) glues a list
#        together with | between. .lower() makes it all lowercase.
def make_seed_text(name, question, topic, feel, spread, day):
    # TODO: build the text and return it
    return ""


# Step 2. Every card starts at weight 1. Clues add weight.
#   Cards in TOPICS[topic][1] get + TOPIC_BONUS
#   Cards in FEELS[feel][1]  get + FEEL_BONUS
#   For each (pattern, cards, label) in WORDS: if the pattern is found in the
#   question, each of those cards gets + WORD_BONUS
# Do them in that order. (Order matters for the decimals to match exactly.)
# Hint: re.search(pattern, question, re.IGNORECASE) is truthy when it finds a match.
def make_weights(topic, feel, question):
    weights = [1] * len(CARDS)
    # TODO: add the topic bonus

    # TODO: add the feeling bonus

    # TODO: add the word bonus

    return weights


# Step 3. The weighted draw.
# Go through the cards in order, 0 to 21. For each card:
#     key = rng() ** (1 / weight)
# A heavy card turns its roll into a bigger key.
# Sort from biggest key to smallest. Return the card numbers of the top FAN_SIZE.
# Hint: make a list of (key, card) pairs. Then list.sort(reverse=True) sorts by key.
def draw_fan(weights, rng):
    # TODO
    return []


# Step 4. Mix the fan so the heaviest card isn't always first.
# Fisher-Yates shuffle:
#     for i from the last spot down to 1:
#         j = int(rng() * (i + 1))
#         swap cards[i] and cards[j]
# Hint: range(len(cards) - 1, 0, -1) counts down from the last spot to 1.
def mix(cards, rng):
    # TODO
    return cards


# Steps 1 to 4 together. This part is done for you.
def shuffle(name, question, topic, feel, spread, day=None):
    if day is None:
        day = datetime.date.today().isoformat()
    text = make_seed_text(name, question, topic, feel, spread, day)
    seed = hash_text(text)
    rng = make_rng(seed)
    weights = make_weights(topic, feel, question)
    fan = draw_fan(weights, rng)
    mix(fan, rng)
    return seed, weights, fan


# Step 5. Deal. picks is a list of fan spots, like [0, 4, 8].
# For each pick, in order:
#     card = fan[spot]
#     roll = card_roll(seed, spot, order)     (order is 0 for your 1st pick, 1 for your 2nd...)
#     upside_down = roll < rev_chance
# Return a list of (card, upside_down) pairs.
def deal(seed, fan, picks, rev_chance):
    hand = []
    # TODO
    return hand


# The rest runs a reading in the terminal. It's done for you.
def ask(prompt, choices):
    keys = list(choices)
    while True:
        answer = input(prompt + " (" + ", ".join(keys) + "): ").strip().lower()
        if answer in choices:
            return answer
        print("Pick one of these:", ", ".join(keys))


def main():
    print("Oscar's Reading Room. Python edition.")
    print("The ball shows the past. The future is yours to build.\n")
    name = input("Your name (optional): ")
    question = input("Your question: ")
    topic = ask("Topic", TOPICS)
    feel = ask("Feeling", FEELS)
    spread = ask("Spread", SPREADS)
    reversals = input("Let Reverse Bots appear? (y/n): ").strip().lower() != "n"

    seed, weights, fan = shuffle(name, question, topic, feel, spread)
    print("\nSeed:", seed)
    print("Nine cards drift toward you. They are face down, numbered 1 to 9 from the left.")

    spots = SPREADS[spread][1]
    picks = []
    while len(picks) < len(spots):
        answer = input("Pick card " + str(len(picks) + 1) + " of " + str(len(spots)) + " (1 to 9): ").strip()
        if answer.isdigit() and 1 <= int(answer) <= 9 and int(answer) - 1 not in picks:
            picks.append(int(answer) - 1)
        else:
            print("Type a number from 1 to 9 that you haven't picked yet.")

    rev_chance = FEELS[feel][2] if reversals else 0
    print()
    for spot_name, (card, upside_down) in zip(spots, deal(seed, fan, picks, rev_chance)):
        name_, bot, keys = CARDS[card]
        if upside_down:
            print(spot_name + ": " + name_ + ", upside down. " + bot + "'s Reverse Bot is talking.")
        else:
            print(spot_name + ": " + name_ + ". " + bot + " is here.")
        print("   " + keys)
    print("\nTry the same answers on the website today. You should get the same cards.")


if __name__ == "__main__":
    main()
