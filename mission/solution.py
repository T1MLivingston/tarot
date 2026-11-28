"""Oscar's shuffle, the finished version. TEACHER ANSWER KEY.

Run it:  python solution.py
It asks the same questions as the website and draws the same cards.
"""
import datetime
import re

from oscar_deck import CARDS, TOPICS, FEELS, SPREADS, WORDS
from oscar_deck import TOPIC_BONUS, FEEL_BONUS, WORD_BONUS, FAN_SIZE
from oscar_random import hash_text, make_rng, card_roll


# Step 1. Turn your answers into one line of text.
def make_seed_text(name, question, topic, feel, spread, day):
    parts = [name.strip(), question.strip(), topic, feel, spread, day]
    return "|".join(parts).lower()


# Step 2. Every card starts at weight 1. Clues add weight.
def make_weights(topic, feel, question):
    weights = [1] * len(CARDS)
    for card in TOPICS[topic][1]:
        weights[card] += TOPIC_BONUS
    for card in FEELS[feel][1]:
        weights[card] += FEEL_BONUS
    for pattern, cards, label in WORDS:
        if re.search(pattern, question, re.IGNORECASE):
            for card in cards:
                weights[card] += WORD_BONUS
    return weights


# Step 3. The weighted draw. Each card rolls a number.
# Heavy cards turn their roll into a bigger key. The 9 biggest keys win.
def draw_fan(weights, rng):
    keyed = []
    for card in range(len(weights)):
        key = rng() ** (1 / weights[card])
        keyed.append((key, card))
    keyed.sort(reverse=True)
    return [card for key, card in keyed[:FAN_SIZE]]


# Step 4. Mix up the fan so heavy cards aren't always on the left.
# This is the Fisher-Yates shuffle. Walk from the back, swap with a random earlier spot.
def mix(cards, rng):
    for i in range(len(cards) - 1, 0, -1):
        j = int(rng() * (i + 1))
        cards[i], cards[j] = cards[j], cards[i]
    return cards


# Steps 1 to 4 together.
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


# Step 5. You pick spots in the fan. Each pick gets a coin flip for upside down.
def deal(seed, fan, picks, rev_chance):
    hand = []
    for order in range(len(picks)):
        spot = picks[order]
        card = fan[spot]
        upside_down = card_roll(seed, spot, order) < rev_chance
        hand.append((card, upside_down))
    return hand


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
