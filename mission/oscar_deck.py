"""Oscar's deck. All the facts the shuffle needs, copied from the website.

You don't need to change this file. Read it so you know what's in the deck.
If the website changes, this file has to change too, or the cards won't match.
"""

# The 22 Major Arcana cards. Each one is (name, bot, keywords).
# The card's number is its spot in the list. The Fool is card 0.
CARDS = [
    ("The Fool", "Zero", "new start, leap of faith, curiosity"),
    ("The Magician", "Beta", "skill, creativity, making it happen"),
    ("The High Priestess", "Echo", "intuition, hidden knowledge, listening"),
    ("The Empress", "India", "nurturing, abundance, protective strength"),
    ("The Emperor", "Alpha", "leadership, structure, order"),
    ("The Hierophant", "Papa", "tradition, teaching, wisdom passed down"),
    ("The Lovers", "Romeo & Juliet", "love, choice, values"),
    ("The Chariot", "Foxtrot", "willpower, drive, control"),
    ("Strength", "November", "inner strength, courage, gentle power"),
    ("The Hermit", "Oscar", "reflection, solitude, inner guidance"),
    ("Wheel of Fortune", "Lima", "luck, cycles, turning points"),
    ("Justice", "Zulu", "truth, fairness, cause and effect"),
    ("The Hanged Man", "Sierra", "new perspective, pause, letting go"),
    ("Death", "Kilo", "transformation, endings, change"),
    ("Temperance", "X-ray", "balance, patience, blending"),
    ("The Devil", "Whiskey", "temptation, habits, feeling stuck"),
    ("The Tower", "Hotel", "sudden upheaval, shake-up, truth revealed"),
    ("The Star", "Quebec", "hope, kindness, renewal"),
    ("The Moon", "Oscar", "illusion, fear of the unknown, imagination"),
    ("The Sun", "Victor", "joy, success, warmth"),
    ("Judgement", "Yankee", "awakening, a calling, honest reckoning"),
    ("The World", "Golf", "completion, wholeness, journey finished"),
]

# Topics. Each topic lists the cards that fit it. Those cards get +1.6 weight.
TOPICS = {
    "school": ("School", [1, 4, 5, 7, 11, 14, 20, 21]),
    "friends": ("Friends", [2, 6, 8, 11, 17, 19]),
    "family": ("Family", [2, 3, 4, 5, 14, 17]),
    "project": ("A project", [0, 1, 4, 7, 12, 16, 21]),
    "change": ("A big change", [0, 6, 10, 12, 13, 16, 20]),
    "curious": ("Just curious", [2, 9, 10, 17, 18]),
}

# Feelings. Each one lists cards that fit (+1.0 weight)
# and the chance that a card lands upside down (a Reverse Bot).
FEELS = {
    "excited": ("Excited", [0, 1, 7, 19], 0.15),
    "worried": ("Worried", [2, 8, 17, 18], 0.35),
    "stuck": ("Stuck", [7, 12, 13, 15], 0.4),
    "curious": ("Curious", [0, 2, 9, 10], 0.2),
    "proud": ("Proud", [4, 7, 19, 21], 0.15),
}

# Spreads. How many cards you pick, and what each spot means.
SPREADS = {
    "one": ("One card", ["The heart of it"]),
    "three": ("Three cards", ["Past", "Present", "Path"]),
    "crew": ("Crew spread", ["The mission", "Lean on", "In the way", "Your crew", "Next step"]),
}

# Word clues. If your question matches the pattern, those cards get +1.3 weight.
# The pattern uses | to mean "or". So "test|quiz" matches "test" or "quiz".
WORDS = [
    (r"test|quiz|grade|exam|homework|class|teacher|school", [11, 20, 1, 5], "school words"),
    (r"friend|crush|team|lonely|like me", [6, 17, 19], "friend words"),
    (r"mom|dad|family|sister|brother|home|grand", [3, 4, 5], "family words"),
    (r"move|moving|new|start|first|begin", [0, 13, 10], "new-start words"),
    (r"game|build|code|make|art|draw|project|create", [1, 7, 21], "maker words"),
    (r"scared|afraid|nervous|fear|worry", [18, 8, 17], "worry words"),
    (r"win|tryout|compet|sport|race|match", [7, 19, 20], "winning words"),
    (r"stuck|habit|phone|can'?t stop|screen", [15, 12], "stuck words"),
    (r"choose|choice|decide|should i", [6, 11], "choice words"),
]

# How much extra weight each clue adds.
TOPIC_BONUS = 1.6
FEEL_BONUS = 1.0
WORD_BONUS = 1.3

# How many cards reach the fan.
FAN_SIZE = 9
