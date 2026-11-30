"""Video thumbnail v2: less text, more Canary (1920x1230) -> docs/demo/thumbnail-v2.png.
Usage: thumbnail_v2.py <PressStart2P-Regular.ttf> <frame of the 2023 page> <home frame>"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
PIX, F2023, FHOME = sys.argv[1:4]
OUT = os.path.expanduser("~/code/canary/docs/demo/thumbnail-v2.png")
W, H = 1920, 1230; NAVY = (30, 34, 64); YEL = (255, 214, 10)  # NAVY is the theme navy #1e2240
src = Image.open(F2023).convert("RGB"); home = Image.open(FHOME).convert("RGB")
bg = src.getpixel((1700, 250)); im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im)

# big logo (bird + CANARY + tagline), pixel-sharp
logo = home.crop((600, 360, 1280, 680)); k = 1.7
logo = logo.resize((int(logo.width * k), int(logo.height * k)), Image.NEAREST)
im.paste(logo, ((W - logo.width) // 2, 165))

# one line: the question, centred, with the site's yellow shadow
f = ImageFont.truetype(PIX, 60); q = "COULD IT HAVE CAUGHT SVB?"
x = (W - d.textlength(q, font=f)) / 2; y = 165 + logo.height + 120
d.text((x + 6, y + 6), q, font=f, fill=YEL); d.text((x, y), q, font=f, fill=NAVY)

# the answer, as the dashboard's own badge
badge = src.crop((1368, 327, 1616, 370)); badge = badge.resize((badge.width * 2, badge.height * 2), Image.LANCZOS)
im.paste(badge, ((W - badge.width) // 2, int(y + 130)))
d.rectangle([0, 0, W - 1, H - 1], outline=NAVY, width=16)  # thin border in the theme navy
im.save(OUT); print(OUT)
