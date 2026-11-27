#!/usr/bin/env python3
"""Render the Doppio poster (1080x1080) with PIL.

Creative: dark plum poster, official Doppio logo on top (light variant, per
the brief: every #3B2C56 becomes #F3EEE9 on dark backgrounds), headline
"The meeting ends. Your notes are done.", a live-transcript mock showing a
mid-sentence Bangla -> English switch, the brief's facts only, and a
free-tier footer. The logo is drawn from the brief's SVG geometry exactly:
circle (42,46) r26, circle (62,58) r22, same circle in peach clipped to the
first, wordmark "Doppio" in Outfit 700 with the second "p" in orange. No
stretching. Outfit (OFL) lives in fonts/ next to this script; the poster is
written next to it as poster.png.
"""
import os

from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1080
CREAM = (243, 238, 233)
DARK = (59, 44, 86)
ORANGE = (240, 102, 74)
PEACH = (244, 164, 126)
PLUM_BG = (34, 22, 52)
PLUM_BG2 = (48, 30, 70)
CARD = (66, 44, 96)
CARD_EDGE = (122, 88, 158)
MUTED = (196, 182, 214)
SOFT_ORANGE = (255, 178, 150)

F = lambda name, size: ImageFont.truetype(
    os.path.join(HERE, "fonts", f"Outfit-{name}.ttf"), size)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def draw_logo(scale=3):
    """Render the official logo exactly per the SVG, light variant on dark.

    viewBox 330x100, drawn at `scale` px per unit, then returned as RGBA.
    """
    vw, vh = 330 * scale, 100 * scale
    logo = Image.new("RGBA", (vw, vh), (0, 0, 0, 0))
    d = ImageDraw.Draw(logo)
    # dark circle -> cream on dark background
    d.ellipse([(42 - 26) * scale, (46 - 26) * scale,
               (42 + 26) * scale, (46 + 26) * scale], fill=CREAM + (255,))
    # orange circle
    d.ellipse([(62 - 22) * scale, (58 - 22) * scale,
               (62 + 22) * scale, (58 + 22) * scale], fill=ORANGE + (255,))
    # peach circle clipped to the dark circle: draw peach on a layer masked
    # by the dark circle, then composite.
    layer = Image.new("RGBA", (vw, vh), (0, 0, 0, 0))
    dl = ImageDraw.Draw(layer)
    dl.ellipse([(62 - 22) * scale, (58 - 22) * scale,
                (62 + 22) * scale, (58 + 22) * scale], fill=PEACH + (255,))
    mask = Image.new("L", (vw, vh), 0)
    dm = ImageDraw.Draw(mask)
    dm.ellipse([(42 - 26) * scale, (46 - 26) * scale,
                (42 + 26) * scale, (46 + 26) * scale], fill=255)
    logo = Image.composite(layer, logo, mask)
    # wordmark: Outfit 700, 50 units; "Dop" cream, second "p" orange, "io" cream
    d = ImageDraw.Draw(logo)
    font = F("Bold", 50 * scale)
    x = 100 * scale
    y = 68 * scale  # SVG baseline
    for chunk, color in (("Dop", CREAM), ("p", ORANGE), ("io", CREAM)):
        d.text((x, y), chunk, font=font, fill=color + (255,), anchor="ls")
        x += d.textlength(chunk, font=font)
    return logo


def rounded_card(draw, box, radius, fill, outline=None, width=2):
    draw.rounded_rectangle(box, radius=radius, fill=fill,
                           outline=outline, width=width or 1)


def check(draw, cx, cy, r, color):
    """Orange ring + hand-drawn check tick."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=4)
    draw.line([(cx - r * 0.45, cy), (cx - r * 0.1, cy + r * 0.4),
               (cx + r * 0.5, cy - r * 0.45)], fill=color, width=5, joint="curve")


def main():
    # ---- background: vertical plum gradient + soft glows -------------------
    img = Image.new("RGB", (W, H), PLUM_BG)
    grad = Image.new("RGB", (1, H))
    gd = ImageDraw.Draw(grad)
    for y in range(H):
        gd.point((0, y), fill=lerp(PLUM_BG, PLUM_BG2, y / H))
    img = grad.resize((W, H))
    d = ImageDraw.Draw(img, "RGBA")
    # faint decorative rings, top-right and bottom-left (echo the logo mark)
    d.ellipse([820, -140, 1220, 260], outline=(240, 102, 74, 60), width=3)
    d.ellipse([880, -80, 1160, 200], outline=(244, 164, 126, 45), width=2)
    d.ellipse([-180, 880, 180, 1240], outline=(244, 164, 126, 40), width=3)
    # soft orange glow behind the headline area
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    g.ellipse([240, 180, 840, 480], fill=(240, 102, 74, 26))
    glow = glow.filter(ImageFilter.GaussianBlur(90))
    img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    # ---- official logo, centred -------------------------------------------
    logo = draw_logo(scale=3)  # 990 x 300
    lw = 600
    lh = int(logo.height * lw / logo.width)
    logo = logo.resize((lw, lh), Image.LANCZOS)
    img.paste(logo, ((W - lw) // 2, 52), logo)

    # ---- kicker + headline --------------------------------------------------
    kick = F("SemiBold", 30)
    kicker = "AI NOTE TAKER  •  MEETINGS, CLASSES & CALLS"
    tw = d.textlength(kicker, font=kick)
    d.text(((W - tw) / 2, 268), kicker, font=kick, fill=SOFT_ORANGE)
    hl = F("ExtraBold", 92)
    d.text((72, 312), "The meeting ends.", font=hl, fill=CREAM)
    d.text((72, 404), "Your notes are ", font=hl, fill=CREAM)
    w1 = d.textlength("Your notes are ", font=hl)
    d.text((72 + w1, 404), "done.", font=hl, fill=ORANGE)

    # ---- live transcript mock ----------------------------------------------
    card = (72, 530, 1008, 772)
    rounded_card(d, card, 28, CARD, outline=CARD_EDGE, width=2)
    # header row: red dot + LIVE TRANSCRIPT + language chips
    d.ellipse([104, 556, 120, 572], fill=ORANGE)
    hf = F("Bold", 26)
    d.text((132, 550), "LIVE TRANSCRIPT", font=hf, fill=CREAM)
    chip_f = F("Bold", 24)
    for i, lang in enumerate(("Bangla", "English", "60+ more")):
        cx0 = 640 + i * 122
        cw = 112 if i < 2 else 118
        rounded_card(d, (cx0, 548, cx0 + cw, 584), 18,
                     (240, 102, 74) if i == 2 else (88, 60, 122),
                     outline=None)
        t = lang
        tw = d.textlength(t, font=chip_f)
        d.text((cx0 + (cw - tw) / 2, 552), t, font=chip_f, fill=CREAM)
    # transcript lines with speaker labels + timestamps
    tf = F("Regular", 30)
    bf = F("Bold", 30)
    d.text((104, 600), "Aisha", font=bf, fill=ORANGE)
    d.text((196, 600), "00:12", font=F("Medium", 26), fill=MUTED)
    d.text((104, 636), "“Let's finalise the budget in Bangla, then —”",
           font=tf, fill=CREAM)
    d.text((104, 678), "Rahul", font=bf, fill=PEACH)
    d.text((196, 678), "00:14", font=F("Medium", 26), fill=MUTED)
    d.text((104, 712), "“— switch back to English for the action items.”",
           font=tf, fill=CREAM)

    # ---- fact checklist ------------------------------------------------------
    feats = [
        ("Summary + action items, right after the meeting", None),
        ("Speaker labels  •  Ask Doppio, answers with timestamps", None),
        ("No bot joins your call  •  Audio is never stored", None),
    ]
    y = 800
    ff = F("SemiBold", 32)
    for text, _ in feats:
        check(d, 96, y + 16, 15, ORANGE)
        d.text((132, y), text, font=ff, fill=CREAM)
        y += 52

    # ---- footer strip ---------------------------------------------------------
    d.line([(72, 972), (1008, 972)], fill=CARD_EDGE, width=2)
    d.text((72, 996), "FREE  2 hours a month — no card",
           font=F("Bold", 32), fill=ORANGE)
    d.text((72, 1036), "MCP for Claude, ChatGPT & Gemini — Pro and up",
           font=F("Medium", 26), fill=MUTED)
    site = F("Bold", 32)
    sw = d.textlength("heydoppio.com", font=site)
    d.text((1008 - sw, 996), "heydoppio.com", font=site, fill=CREAM)

    out = os.path.join(HERE, "poster.png")
    img.save(out)
    print("saved", out, img.size)


if __name__ == "__main__":
    main()
