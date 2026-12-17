#!/usr/bin/env python3
"""Draw the Night Shift Operator retro-futuristic mission patch.

Rendered once, locally, at supersampled resolution and downscaled to
1024x1024. The graded entrypoint (main.py) only copies patch.png, so
nothing is drawn at grade time and no font is needed there.

Design: a round embroidered-style mission patch in a limited
screen-print palette. A cream robot operator in a headset stares out
through a glowing teal visor, a crescent moon rides its antenna, an
orange orbit ring sweeps behind the head, and bold arched lettering
reads NIGHT SHIFT / OPERATOR with a small EST. 03:00 tag.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

S = 2                      # supersample factor
W = 1024 * S
CX = CY = W // 2

NAVY = (10, 26, 54)
NAVY2 = (16, 42, 82)
CREAM = (244, 231, 197)
ORANGE = (255, 107, 53)
RED = (230, 57, 70)
TEAL = (46, 196, 182)
MUSTARD = (242, 183, 49)
INK = (7, 17, 36)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, int(size * S))


def star(d, cx, cy, r, fill):
    """Four-point sparkle star, screen-print style."""
    pts = []
    for i in range(8):
        ang = math.pi / 2 * (i // 2) + (math.pi / 4 if i % 2 else 0)
        rad = r if i % 2 == 0 else r * 0.28
        pts.append((cx + rad * math.cos(ang - math.pi / 2),
                    cy + rad * math.sin(ang - math.pi / 2)))
    d.polygon(pts, fill=fill)


def arc_text(img, text, radius, center_deg, span_deg, fnt, fill, flip=False):
    """Place letters one by one along a circular arc, rotated tangent."""
    n = len(text)
    for i, ch in enumerate(text):
        if ch == " ":
            continue
        t = 0.5 if n == 1 else i / (n - 1)
        if flip:
            deg = center_deg + span_deg / 2 - span_deg * t
        else:
            deg = center_deg - span_deg / 2 + span_deg * t
        ang = math.radians(deg)
        x = CX + radius * math.cos(ang)
        y = CY + radius * math.sin(ang)
        tile = Image.new("RGBA", (220 * S, 220 * S), (0, 0, 0, 0))
        td = ImageDraw.Draw(tile)
        td.text((110 * S, 110 * S), ch, font=fnt, fill=fill + (255,),
                anchor="mm", stroke_width=2 * S, stroke_fill=INK + (255,))
        rot = -(deg + 90) if not flip else -(deg - 90)
        tile = tile.rotate(rot, resample=Image.BICUBIC, center=(110 * S, 110 * S))
        img.paste(tile, (int(x - 110 * S), int(y - 110 * S)), tile)


def main():
    img = Image.new("RGB", (W, W), NAVY)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- backdrop: deep space with faint halftone dots -----------------
    for gy in range(0, W, 46 * S):
        for gx in range(0, W, 46 * S):
            off = 23 * S if (gy // (46 * S)) % 2 else 0
            d.ellipse([gx + off - 3 * S, gy - 3 * S,
                       gx + off + 3 * S, gy + 3 * S], fill=NAVY2)

    # ---- patch body: layered rings --------------------------------------
    def ring(r, fill=None, outline=None, width=1):
        d.ellipse([CX - r, CY - r, CX + r, CY + r],
                  fill=fill, outline=outline, width=int(width * S))

    ring(492 * S, fill=CREAM)                 # outer cream edge
    ring(492 * S, outline=INK, width=6)
    ring(466 * S, fill=ORANGE)                # orange band
    ring(438 * S, fill=NAVY)                  # inner field
    ring(438 * S, outline=CREAM, width=4)

    # stitch dashes on the orange band
    for i in range(72):
        a = math.radians(i * 5)
        r = 452 * S
        x, y = CX + r * math.cos(a), CY + r * math.sin(a)
        d.ellipse([x - 5 * S, y - 5 * S, x + 5 * S, y + 5 * S], fill=CREAM)

    # ---- inner sky: stars + retro horizon stripes -----------------------
    stars = [(-300, -250, 16), (250, -300, 14),
             (330, -180, 10), (-350, -60, 10), (350, 40, 12),
             (-300, 150, 9), (300, 190, 9), (120, -350, 9),
             (370, -60, 8), (-370, 60, 8)]
    for sx, sy, sr in stars:
        star(d, CX + sx * S, CY + sy * S, sr * S, CREAM)
    for sx, sy in [(-260, -160), (200, -240), (-180, 230), (240, 120),
                   (90, -300), (-330, 90)]:
        d.ellipse([CX + (sx - 5) * S, CY + (sy - 5) * S,
                   CX + (sx + 5) * S, CY + (sy + 5) * S], fill=MUSTARD)

    # sun/moon disc behind the head, split into retro stripes
    disc_r = 252 * S
    disc = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    dd = ImageDraw.Draw(disc)
    dd.ellipse([CX - disc_r, CY - 40 * S - disc_r,
                CX + disc_r, CY - 40 * S + disc_r], fill=MUSTARD + (255,))
    stripe_cols = [MUSTARD, ORANGE, RED]
    for i, col in enumerate(stripe_cols):
        y0 = CY + (40 + i * 52) * S
        dd.rectangle([CX - disc_r, y0, CX + disc_r, y0 + 30 * S],
                     fill=col + (255,))
    mask = Image.new("L", (W, W), 0)
    ImageDraw.Draw(mask).ellipse(
        [CX - disc_r, CY - 40 * S - disc_r,
         CX + disc_r, CY - 40 * S + disc_r], fill=255)
    img.paste(Image.alpha_composite(img.convert("RGBA"), disc).convert("RGB"),
              (0, 0), mask)
    d = ImageDraw.Draw(img, "RGBA")
    ring(438 * S, outline=CREAM, width=4)

    # ---- orbit ring sweeping behind the shoulders -----------------------
    orbit = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    od = ImageDraw.Draw(orbit)
    od.ellipse([CX - 360 * S, CY - 120 * S, CX + 360 * S, CY + 210 * S],
               outline=TEAL + (255,), width=14 * S)
    orbit = orbit.rotate(14, resample=Image.BICUBIC, center=(CX, CY))
    img.paste(Image.alpha_composite(img.convert("RGBA"), orbit).convert("RGB"),
              (0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    # ---- robot operator --------------------------------------------------
    hx, hy = CX, CY - 30 * S          # head centre
    hw, hh = 330 * S, 360 * S         # head width / height

    # shoulders / flight suit (kept narrow and low so OPERATOR stays clear)
    d.rounded_rectangle([CX - 232 * S, CY + 238 * S, CX + 232 * S, CY + 428 * S],
                        radius=80 * S, fill=NAVY2, outline=CREAM, width=8 * S)
    d.polygon([(CX - 82 * S, CY + 244 * S), (CX + 82 * S, CY + 244 * S),
               (CX, CY + 338 * S)], fill=ORANGE)          # suit V
    d.ellipse([CX - 27 * S, CY + 272 * S, CX + 27 * S, CY + 326 * S],
              fill=TEAL, outline=CREAM, width=6 * S)      # chest light
    star(d, CX, CY + 299 * S, 16 * S, NAVY)

    # neck
    d.rectangle([CX - 62 * S, hy + 150 * S, CX + 62 * S, CY + 230 * S],
                fill=CREAM)
    for i in range(3):
        y = hy + (168 + i * 22) * S
        d.line([CX - 62 * S, y, CX + 62 * S, y], fill=NAVY, width=7 * S)

    # headset ear cups (behind head edge)
    for side in (-1, 1):
        ex = hx + side * (hw // 2 + 18 * S)
        d.rounded_rectangle([ex - 42 * S, hy - 30 * S, ex + 42 * S, hy + 110 * S],
                            radius=38 * S, fill=RED, outline=INK, width=7 * S)
        d.ellipse([ex - 17 * S, hy + 23 * S, ex + 17 * S, hy + 57 * S],
                  fill=CREAM)

    # head shell
    d.rounded_rectangle([hx - hw // 2, hy - hh // 2, hx + hw // 2, hy + hh // 2],
                        radius=105 * S, fill=CREAM, outline=INK, width=9 * S)
    # headband arc
    d.arc([hx - hw // 2 - 26 * S, hy - hh // 2 - 40 * S,
           hx + hw // 2 + 26 * S, hy + hh // 2 - 60 * S],
          start=180, end=360, fill=RED, width=22 * S)

    # short antenna with a glowing teal orb, clear of the arched lettering
    ax = hx + 112 * S
    d.line([ax, hy - hh // 2 + 6 * S, ax + 30 * S, hy - hh // 2 - 62 * S],
           fill=CREAM, width=13 * S)
    ox, oy = ax + 38 * S, hy - hh // 2 - 82 * S
    d.ellipse([ox - 24 * S, oy - 24 * S, ox + 24 * S, oy + 24 * S],
              fill=TEAL, outline=CREAM, width=6 * S)
    star(d, ox, oy, 13 * S, NAVY)

    # crescent moon in the open sky at upper left
    mx, my = CX - 322 * S, CY - 148 * S
    d.ellipse([mx - 42 * S, my - 42 * S, mx + 42 * S, my + 42 * S], fill=MUSTARD)
    d.ellipse([mx - 8 * S, my - 50 * S, mx + 64 * S, my + 32 * S], fill=NAVY)
    star(d, mx + 58 * S, my - 48 * S, 14 * S, TEAL)

    # visor: glowing teal band with two bright eyes
    vx0, vy0 = hx - 128 * S, hy - 78 * S
    vx1, vy1 = hx + 128 * S, hy + 34 * S
    d.rounded_rectangle([vx0, vy0, vx1, vy1], radius=52 * S,
                        fill=INK, outline=TEAL, width=7 * S)
    for side in (-1, 1):
        ex = hx + side * 58 * S
        ey = hy - 22 * S
        d.rounded_rectangle([ex - 30 * S, ey - 13 * S, ex + 30 * S, ey + 13 * S],
                            radius=13 * S, fill=TEAL)
    d.line([vx0 + 26 * S, vy0 + 20 * S, vx0 + 86 * S, vy0 + 20 * S],
           fill=(170, 240, 232), width=9 * S)              # visor glint

    # mouth grille + cheek bolts
    for i in range(4):
        gx = hx + (-45 + i * 30) * S
        d.rounded_rectangle([gx - 8 * S, hy + 82 * S, gx + 8 * S, hy + 122 * S],
                            radius=8 * S, fill=NAVY)
    for side in (-1, 1):
        bx = hx + side * 122 * S
        d.ellipse([bx - 13 * S, hy + 92 * S, bx + 13 * S, hy + 118 * S],
                  fill=ORANGE, outline=INK, width=4 * S)

    # headset mic boom to the mouth
    d.line([hx - hw // 2 - 18 * S, hy + 100 * S, hx - 118 * S, hy + 138 * S],
           fill=INK, width=15 * S)
    d.ellipse([hx - 140 * S, hy + 120 * S, hx - 96 * S, hy + 158 * S],
              fill=RED, outline=INK, width=5 * S)

    # forehead badge
    d.rounded_rectangle([hx - 62 * S, hy - 158 * S, hx + 62 * S, hy - 116 * S],
                        radius=18 * S, fill=NAVY)
    d.text((hx, hy - 137 * S), "NS-03", font=font(MONO, 30),
           fill=MUSTARD, anchor="mm")

    # ---- lettering -------------------------------------------------------
    arc_text(img, "NIGHT SHIFT", 374 * S, -90, 96, font(BOLD, 72), CREAM)
    arc_text(img, "OPERATOR", 366 * S, 90, 72, font(BOLD, 68), MUSTARD,
             flip=True)
    # side stars between the two arcs
    star(d, CX - 372 * S, CY, 24 * S, ORANGE)
    star(d, CX + 372 * S, CY, 24 * S, ORANGE)

    # bottom tag
    tag = "EST. 03:00 - AUTONOMOUS"
    tw = d.textlength(tag, font=font(MONO, 27))
    d.rounded_rectangle([CX - tw / 2 - 26 * S, CY + 398 * S,
                         CX + tw / 2 + 26 * S, CY + 452 * S],
                        radius=26 * S, fill=RED, outline=CREAM, width=5 * S)
    d.text((CX, CY + 426 * S), tag, font=font(MONO, 27),
           fill=CREAM, anchor="mm")

    out = img.resize((1024, 1024), Image.LANCZOS)
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "patch.png")
    out.save(path, optimize=True)
    print(path, out.size, os.path.getsize(path))


if __name__ == "__main__":
    main()
