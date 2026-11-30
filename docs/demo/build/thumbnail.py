"""Video thumbnail (1920x1230, same shape as canary-demo-subtitled.mp4) -> docs/demo/thumbnail.png.
Usage: thumbnail.py <PressStart2P-Regular.ttf> <frame of the 2023 page, no cursor> <home frame>"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
PIX, F2023, FHOME = sys.argv[1:4]
OUT = os.path.expanduser("~/code/canary/docs/demo/thumbnail.png")
W, H = 1920, 1230; NAVY = (27, 30, 58); YEL = (255, 214, 10)
src = Image.open(F2023).convert("RGB"); home = Image.open(FHOME).convert("RGB")
bg = src.getpixel((1700, 250)); im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im)

# logo (bird + CANARY wordmark) from the home page, top left
logo = home.crop((600, 360, 1280, 680)); logo = logo.resize((logo.width // 2, logo.height // 2))
im.paste(logo, (80, 60))

# headline, pixel font with the site's yellow drop shadow
f = ImageFont.truetype(PIX, 72); y = 380
for line in ["COULD A", "MODEL HAVE", "CAUGHT SVB?"]:
    d.text((96, y + 6), line, font=f, fill=YEL); d.text((90, y), line, font=f, fill=NAVY); y += 112
HN = "/System/Library/Fonts/HelveticaNeue.ttc"
d.text((92, y + 50), "It caught 21 of 29 failing banks.", font=ImageFont.truetype(HN, 52, index=0), fill=NAVY)
d.text((92, y + 120), "Then it missed SVB.", font=ImageFont.truetype(HN, 52, index=1), fill=NAVY)

# right: SVB's real risk chart card from the dashboard, with the FAILED / NOT FLAGGED badge above it
card = src.crop((300, 415, 1192, 720)); s = 1.0
cx, cy = W - card.width - 60, 500
fn = ImageFont.truetype(PIX, 30)
d.text((cx + 4, cy - 76), "SILICON VALLEY BANK", font=fn, fill=YEL); d.text((cx, cy - 80), "SILICON VALLEY BANK", font=fn, fill=NAVY)
badge = src.crop((1368, 327, 1616, 370)); badge = badge.resize((int(badge.width * 1.4), int(badge.height * 1.4)), Image.LANCZOS)
d.rectangle([cx + 12, cy + 12, cx + card.width + 12, cy + card.height + 12], fill=NAVY)  # pixel shadow
im.paste(card, (cx, cy))
im.paste(badge, (cx + card.width - badge.width, cy + card.height + 40))

# footer
d.text((92, H - 120), "canarybank.streamlit.app", font=ImageFont.truetype(PIX, 28), fill=NAVY)
im.save(OUT); print(OUT)
