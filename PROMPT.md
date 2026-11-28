# Starter prompt for Claude Code

Paste this as your first message after opening the folder in Claude Code.

---

This folder is my LivingBots Tarot project, "Oscar's Reading Room." Start by reading CLAUDE.md, then open index.html and data/major-arcana-casting.csv so you know the code and my casting sheet. Look at reference/rws-major-arcana-inspo.jpg for the original Rider-Waite-Smith cards I'm riffing on.

What it is: a teaching site where Oscar, my clairvoyant bot, reads your tarot cards and teaches each card as it flips. The shuffle is seeded from your name, question, topic, feeling, spread and today's date, with weights so it's random but calculated. Upside-down cards show up as Reverse Bots.

Ground rules:
- No em dashes. Short, punchy sentences. Kid-friendly and honest: tarot is a reflection tool, not real fortune-telling.
- Keep it one self-contained index.html unless I say to split it.
- Run `python tests/smoke.py` after changes and fix anything it catches.
- Ask me before changing the casting or Oscar's voice.

First task: run the smoke test, confirm everything works, then give me a short summary of the codebase and the top 3 improvements you'd make next. Don't build anything yet.
