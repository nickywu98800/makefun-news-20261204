"""make.fun bounty: Sum up 4 December's world news in one image.
Deterministic, no network. Writes /output/entry.png (1024x1024, <1 MiB).
News facts as reported 4 Dec 2026: Sarov blast (5 dead, no radiation leak);
Papua unrest toll 62, 11,111 displaced; Gaza force in 30-60 days;
Gonzalez returns from exile; California/Tijuana storm kills at least 3;
Sydney 39C heatwave.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024

def font(sz, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for p in (f"/usr/share/fonts/truetype/dejavu/{name}", name):
        try:
            return ImageFont.truetype(p, sz)
        except Exception:
            pass
    return ImageFont.load_default()

def main():
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 150], fill=(17, 24, 39))
    d.text((40, 28), "4 DECEMBER 2026", font=font(54, True), fill="white")
    d.text((40, 95), "The world in one image  \u2022  Friday", font=font(28), fill=(203, 213, 225))
    panels = [
        ("RUSSIA", "Blast kills 5 at Sarov\nnuclear research centre.\nOfficials: no radiation leak.", (220, 38, 38)),
        ("INDONESIA", "Papua unrest toll rises\nto 62 dead; 11,111\npeople displaced.", (180, 83, 9)),
        ("GAZA", "International force\ncould enter Gaza\nin 30-60 days.", (6, 95, 70)),
        ("VENEZUELA", "Edmundo Gonzalez\nreturns from exile\nin Spain.", (30, 64, 175)),
        ("USA / MEXICO", "Storm kills at least 3\nin Southern California\nand Tijuana.", (14, 116, 144)),
        ("AUSTRALIA", "Sydney hits 39\u00b0C\nin first major\nsummer heatwave.", (153, 27, 145)),
    ]
    for i, (kicker, body, color) in enumerate(panels):
        x = 24 + (i % 2) * 500
        y = 170 + (i // 2) * 280
        d.rectangle([x, y, x + 476, y + 260], outline=(203, 213, 225), width=3)
        d.rectangle([x, y, x + 476, y + 54], fill=color)
        d.text((x + 18, y + 12), kicker, font=font(26, True), fill="white")
        d.text((x + 18, y + 72), body, font=font(30), fill=(17, 24, 39))
    d.text((40, 990), "Sources: AP / Just Security Early Edition, 4 Dec 2026", font=font(16), fill=(100, 116, 139))
    out = "/output/entry.png"
    os.makedirs("/output", exist_ok=True)
    img.save(out, optimize=True)

if __name__ == "__main__":
    main()
