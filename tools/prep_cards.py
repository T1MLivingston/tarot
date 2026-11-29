"""Turn Tim's card art into the web files the site uses.

Usage:
    python tools/prep_cards.py 08_Strength.png 12_The_Hanged_Man.png
    python tools/prep_cards.py 8:strength-new.webp      (number:path when the name has no number)

For each image: trim the white margin to the card edge, fit to 480x800 (3:5,
the same shape as every card on the site), round the corners, and save as
art/cards/NN.webp. Needs Pillow (pip install pillow).
"""
import pathlib
import re
import sys

from PIL import Image, ImageChops, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parent.parent
W, H, RADIUS = 480, 800, 24


def card_number(arg):
    if ":" in arg and arg.split(":", 1)[0].isdigit():
        n, path = arg.split(":", 1)
        return int(n), pathlib.Path(path)
    m = re.match(r"(\d{1,2})", pathlib.Path(arg).name)
    if not m:
        sys.exit("Can't tell the card number for " + arg + ". Use NN:path.")
    return int(m.group(1)), pathlib.Path(arg)


def prep(n, path):
    im = Image.open(path).convert("RGB")
    bg = Image.new("RGB", im.size, (254, 254, 254))
    box = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > 24 else 0).getbbox()
    im = im.crop(box).resize((W, H), Image.LANCZOS)
    mask = Image.new("L", (W * 4, H * 4), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, W * 4 - 1, H * 4 - 1), radius=RADIUS * 4, fill=255)
    im.putalpha(mask.resize((W, H), Image.LANCZOS))
    out = ROOT / "art" / "cards" / ("%02d.webp" % n)
    im.save(out, quality=84, method=6)
    print("%02d  %s  ->  %s  (%d KB)" % (n, path.name, out.relative_to(ROOT), out.stat().st_size // 1024))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for a in sys.argv[1:]:
        n, p = card_number(a)
        if not 0 <= n <= 21:
            sys.exit("Card number must be 0 to 21: " + a)
        prep(n, p)
