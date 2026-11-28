"""Check your work, one step at a time.

Run:  python check.py
It tests the functions in starter.py against Oscar's answers.
To check a different file:  python check.py my_file.py
"""
import importlib.util
import pathlib
import sys

from oscar_deck import FEELS
from oscar_random import make_rng

HERE = pathlib.Path(__file__).resolve().parent

# Oscar's answers for four test readings. Made with the answer key and
# checked against the website. Each step gets the right inputs from here,
# so a mistake in one step doesn't break the steps after it.
EXPECTED = [
    {'inputs': ('Maya ', 'Will I pass my math test?', 'school', 'worried', 'three', '2026-11-28', [0, 4, 8]), 'text': 'maya|will i pass my math test?|school|worried|three|2026-11-28', 'seed': 2326767098, 'weights': [1, 3.9, 2.0, 1, 2.6, 3.9, 1, 2.6, 2.0, 1, 1, 3.9, 1, 1, 2.6, 1, 1, 2.0, 2.0, 1, 3.9, 2.6], 'drawn': [11, 3, 7, 6, 18, 13, 20, 15, 14], 'mixed': [0, 8, 2, 7, 6, 5, 1, 4, 3], 'fan': [11, 20, 14, 13, 3, 15, 7, 18, 6], 'hand': [(11, False), (3, False), (6, False)]},
    {'inputs': ('', '', 'curious', 'curious', 'one', '2026-01-01', [3]), 'text': '||curious|curious|one|2026-01-01', 'seed': 1329249747, 'weights': [2.0, 1, 3.6, 1, 1, 1, 1, 1, 1, 3.6, 3.6, 1, 1, 1, 1, 1, 1, 2.6, 2.6, 1, 1, 1], 'drawn': [15, 5, 2, 17, 0, 10, 8, 6, 13], 'mixed': [1, 0, 7, 4, 3, 2, 8, 5, 6], 'fan': [17, 5, 13, 2, 10, 15, 6, 8, 0], 'hand': [(2, False)]},
    {'inputs': ('Leo', "Can't stop playing games on my phone", 'family', 'stuck', 'crew', '2026-05-04', [2, 3, 4, 5, 6]), 'text': "leo|can't stop playing games on my phone|family|stuck|crew|2026-05-04", 'seed': 1200911916, 'weights': [1, 2.3, 2.6, 2.6, 2.6, 2.6, 1, 3.3, 1, 1, 1, 1, 3.3, 2.0, 2.6, 3.3, 1, 2.6, 1, 1, 1, 2.3], 'drawn': [3, 5, 2, 14, 6, 13, 15, 0, 20], 'mixed': [1, 4, 8, 3, 0, 5, 6, 2, 7], 'fan': [2, 15, 20, 6, 3, 13, 5, 0, 14], 'hand': [(20, False), (6, True), (3, True), (13, False), (5, False)]},
    {'inputs': ('Zoë', 'Should I try out for the team?', 'friends', 'excited', 'three', '2027-02-14', [8, 7, 6]), 'text': 'zoë|should i try out for the team?|friends|excited|three|2027-02-14', 'seed': 4259206384, 'weights': [2.0, 2.0, 2.6, 1, 1, 1, 5.2, 2.0, 2.6, 1, 1, 3.9, 1, 1, 1, 1, 1, 3.9, 1, 4.9, 1, 1], 'drawn': [7, 8, 6, 21, 19, 20, 18, 1, 5], 'mixed': [5, 7, 3, 6, 1, 8, 2, 4, 0], 'fan': [18, 7, 21, 8, 19, 6, 1, 5, 20], 'hand': [(20, False), (5, False), (1, True)]},
]

def load(path):
    spec = importlib.util.spec_from_file_location("student", str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_step(title, fn):
    try:
        problem = fn()
    except Exception as e:  # show the error kindly instead of crashing
        problem = "Your code crashed: " + type(e).__name__ + ": " + str(e)
    if problem:
        print("  [ ] " + title)
        print("      " + problem)
        return False
    print("  [x] " + title)
    return True


def main():
    path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "starter.py"
    you = load(path)
    print("Checking", path.name, "\n")

    def step1():
        for t in EXPECTED:
            got = you.make_seed_text(*t["inputs"][:6])
            if got != t["text"]:
                return "For name " + repr(t["inputs"][0]) + " you made " + repr(got) + ". Oscar expected " + repr(t["text"]) + "."

    def step2():
        for t in EXPECTED:
            name, q, topic, feel = t["inputs"][:4]
            got = you.make_weights(topic, feel, q)
            want = t["weights"]
            if len(got) != len(want):
                return "Your list has " + str(len(got)) + " weights. It should have 22."
            for card in range(len(want)):
                if abs(got[card] - want[card]) > 1e-6:
                    return ("Question " + repr(q) + ": card " + str(card) + " has weight " + str(got[card])
                            + ". It should be " + str(want[card]) + ".")

    def step3():
        for t in EXPECTED:
            got = you.draw_fan(t["weights"], make_rng(t["seed"]))
            if got != t["drawn"]:
                return "With seed " + str(t["seed"]) + " you drew " + str(got) + ". Oscar drew " + str(t["drawn"]) + "."

    def step4():
        for t in EXPECTED:
            got = you.mix(list(range(9)), make_rng(t["seed"]))
            if got != t["mixed"]:
                return "Mixing [0..8] with seed " + str(t["seed"]) + " gave " + str(got) + ". Oscar got " + str(t["mixed"]) + "."

    def step5():
        for t in EXPECTED:
            feel, picks = t["inputs"][3], t["inputs"][6]
            got = you.deal(t["seed"], t["fan"], picks, FEELS[feel][2])
            if [tuple(x) for x in got] != t["hand"]:
                return "Picks " + str(picks) + " gave " + str(got) + ". Oscar dealt " + str(t["hand"]) + "."

    results = [
        run_step("Step 1. Seed text", step1),
        run_step("Step 2. Weights", step2),
        run_step("Step 3. Weighted draw", step3),
        run_step("Step 4. Mix the fan", step4),
        run_step("Step 5. Deal and flip", step5),
    ]
    done = sum(results)
    print()
    if done == len(results):
        print("All 5 steps pass. Your shuffle matches the website. Run your file for a real reading.")
    else:
        print(str(done) + " of " + str(len(results)) + " steps pass. Fix the first empty box, then run me again.")


if __name__ == "__main__":
    main()
