#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news poster (1024x1024 PNG).

Stories verified from reporting dated Friday 4 December 2026:
  lead  - WMO: strongest El Nino on record, to last into 2027
  1     - White House: Trump issues 63 pardons and commutations
  2     - UBS: billionaires' combined wealth hits record near $20 trillion
  3     - Nvidia chief Jensen Huang grilled in US Senate hearing
  4     - India parliament passes women's reservation bills
  5     - UAE withdraws from the Quad group on Sudan
  6     - Magnitude 5.5 earthquake strikes Corum province, Turkey
Ticker: UN seeks $2.8bn for Horn of Africa; Gukesh draws chess game 7;
  Philippine inflation eases to 7.4%.
Deterministic: fixed layout, no time, network or random input.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 247, 238)
INK = (18, 18, 18)
RED = (178, 34, 34)
GREY = (90, 88, 82)
BLUE = (38, 84, 124)

SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap by pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, fnt, max_width, max_lines):
    """Wrap text, truncating the last line with an ellipsis if needed."""
    lines = wrap(draw, text, fnt, max_width)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        while lines and draw.textlength(lines[-1] + "...", font=fnt) > max_width:
            lines[-1] = lines[-1][:-1]
        lines[-1] = lines[-1] + "..."
    return lines


def draw_icon(draw, kind, x, y, s):
    """Small abstract geometric icon inside a s x s box at (x, y)."""
    if kind == "sun":
        # red sun over blue waves
        draw.ellipse([x + s * 0.22, y + s * 0.08, x + s * 0.78, y + s * 0.64],
                     fill=RED)
        for i, yy in enumerate((0.68, 0.80, 0.92)):
            draw.arc([x, y + s * yy - s * 0.10, x + s, y + s * yy + s * 0.10],
                     start=200, end=340, fill=BLUE, width=4)
    elif kind == "columns":
        draw.rectangle([x + s * 0.08, y + s * 0.10, x + s * 0.92, y + s * 0.22],
                       fill=INK)
        for i in range(3):
            bx = x + s * (0.14 + i * 0.30)
            draw.rectangle([bx, y + s * 0.28, bx + s * 0.16, y + s * 0.80],
                           fill=INK)
        draw.rectangle([x + s * 0.08, y + s * 0.84, x + s * 0.92, y + s * 0.94],
                       fill=INK)
    elif kind == "bars":
        heights = (0.35, 0.60, 0.85)
        for i, hh in enumerate(heights):
            bx = x + s * (0.10 + i * 0.30)
            draw.rectangle([bx, y + s * (0.95 - hh), bx + s * 0.20, y + s * 0.95],
                           fill=RED if i == 2 else INK)
        draw.line([x + s * 0.05, y + s * 0.95, x + s * 0.95, y + s * 0.95],
                  fill=INK, width=3)
    elif kind == "chip":
        draw.rectangle([x + s * 0.28, y + s * 0.28, x + s * 0.72, y + s * 0.72],
                       outline=INK, width=4)
        draw.rectangle([x + s * 0.42, y + s * 0.42, x + s * 0.58, y + s * 0.58],
                       fill=RED)
        for i in range(3):
            px = x + s * (0.36 + i * 0.14)
            py = y + s * (0.36 + i * 0.14)
            draw.line([px, y + s * 0.10, px, y + s * 0.28], fill=INK, width=3)
            draw.line([px, y + s * 0.72, px, y + s * 0.90], fill=INK, width=3)
            draw.line([x + s * 0.10, py, x + s * 0.28, py], fill=INK, width=3)
            draw.line([x + s * 0.72, py, x + s * 0.90, py], fill=INK, width=3)
    elif kind == "ballot":
        draw.rectangle([x + s * 0.12, y + s * 0.30, x + s * 0.88, y + s * 0.92],
                       outline=INK, width=4)
        draw.line([x + s * 0.30, y + s * 0.30, x + s * 0.70, y + s * 0.30],
                  fill=RED, width=6)
        draw.line([x + s * 0.28, y + s * 0.62, x + s * 0.45, y + s * 0.78,
                   x + s * 0.74, y + s * 0.44], fill=RED, width=5)
    elif kind == "globe":
        draw.ellipse([x + s * 0.08, y + s * 0.08, x + s * 0.92, y + s * 0.92],
                     outline=INK, width=4)
        draw.ellipse([x + s * 0.38, y + s * 0.08, x + s * 0.62, y + s * 0.92],
                     outline=INK, width=3)
        draw.line([x + s * 0.08, y + s * 0.50, x + s * 0.92, y + s * 0.50],
                  fill=INK, width=3)
        draw.arc([x + s * 0.08, y + s * 0.22, x + s * 0.92, y + s * 0.78],
                 start=0, end=180, fill=INK, width=3)
    elif kind == "quake":
        pts = [(0.05, 0.55), (0.22, 0.55), (0.30, 0.30), (0.38, 0.80),
               (0.46, 0.40), (0.54, 0.70), (0.62, 0.55), (0.80, 0.55),
               (0.88, 0.35), (0.95, 0.55)]
        xy = [(x + s * px, y + s * py) for px, py in pts]
        draw.line(xy, fill=RED, width=5, joint="curve")
        draw.line([x + s * 0.05, y + s * 0.90, x + s * 0.95, y + s * 0.90],
                  fill=INK, width=3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 36                      # side margin
    CW = W - 2 * MX              # content width

    f_mast = font(SERIF, 60)
    f_date = font(SANS_BOLD, 40)
    f_kick = font(SANS_BOLD, 20)
    f_lead = font(SERIF, 46)
    f_head = font(SERIF, 27)
    f_body = font(SANS, 22)
    f_sum = font(SANS, 20)
    f_tick = font(SANS_BOLD, 19)

    # ---- Masthead ----
    title = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(title, font=f_mast)) / 2, 24), title,
           font=f_mast, fill=INK)
    d.rectangle([MX, 104, W - MX, 108], fill=RED)
    d.rectangle([MX, 112, W - MX, 114], fill=INK)
    date = "FRIDAY, 4 DECEMBER 2026"
    d.text(((W - d.textlength(date, font=f_date)) / 2, 124), date,
           font=f_date, fill=INK)
    d.rectangle([MX, 182, W - MX, 185], fill=INK)

    # ---- Lead story: El Nino ----
    y = 200
    d.text((MX, y), "CLIMATE  —  LEAD STORY", font=f_kick, fill=RED)
    y += 30
    lead_head = "STRONGEST EL NIÑO ON RECORD TO LAST INTO 2027"
    lead_lines = fit_lines(d, lead_head, f_lead, 730, 2)
    for line in lead_lines:
        d.text((MX, y), line, font=f_lead, fill=INK)
        y += 54
    y += 4
    lead_sum = ("The WMO says Pacific seas will run 3.6°C above normal and "
                "the record El Niño is near-certain to persist through March.")
    for line in fit_lines(d, lead_sum, f_body, 730, 2):
        d.text((MX, y), line, font=f_body, fill=INK)
        y += 30
    # abstract motif: sun over waves, right of the lead text
    draw_icon(d, "sun", 800, 205, 180)
    d.rectangle([MX, 420, W - MX, 423], fill=INK)

    # ---- Grid: 6 stories, 2 columns x 3 rows ----
    stories = [
        ("US POLITICS", "columns",
         "TRUMP ISSUES 63 PARDONS AND COMMUTATIONS",
         "White House confirms 63 acts of clemency."),
        ("WEALTH", "bars",
         "BILLIONAIRES HIT RECORD NEAR $20 TRILLION",
         "UBS: the world's richest hit a record high."),
        ("TECH", "chip",
         "NVIDIA CHIEF GRILLED IN US SENATE HEARING",
         "Jensen Huang pressed on China chip rules."),
        ("INDIA", "ballot",
         "INDIA PASSES WOMEN'S RESERVATION BILLS",
         "Parliament clears laws to reserve seats."),
        ("SUDAN", "globe",
         "UAE QUITS SUDAN PEACE GROUP",
         "Emirates leaves the Quad over peace approach."),
        ("TURKEY", "quake",
         "QUAKE SHAKES CENTRAL TURKEY",
         "Magnitude 5.5 tremor strikes Çorum province."),
    ]
    col_w = (CW - 24) // 2
    row_h = 168
    top = 438
    for i, (kicker, icon, head, summ) in enumerate(stories):
        cx = MX + (i % 2) * (col_w + 24)
        cy = top + (i // 2) * row_h
        draw_icon(d, icon, cx, cy + 2, 56)
        tx = cx + 68
        d.text((tx, cy + 2), kicker, font=f_kick, fill=RED)
        hy = cy + 30
        for line in fit_lines(d, head, f_head, col_w - 68, 2):
            d.text((tx, hy), line, font=f_head, fill=INK)
            hy += 33
        for line in fit_lines(d, summ, f_sum, col_w, 1):
            d.text((cx, cy + 112), line, font=f_sum, fill=GREY)
        if i % 2 == 0:
            d.line([cx + col_w + 12, cy + 4, cx + col_w + 12,
                    cy + row_h - 16], fill=(200, 196, 186), width=2)
        if i < 4:
            d.line([cx, cy + row_h - 6, cx + col_w, cy + row_h - 6],
                   fill=(200, 196, 186), width=2)

    # ---- Footer ticker ----
    tick_y = 966
    d.rectangle([0, tick_y, W, tick_y + 46], fill=RED)
    ticker = ("UN seeks $2.8bn for Horn of Africa  •  Gukesh draws chess "
              "game 7  •  Philippine inflation eases to 7.4%")
    tw = d.textlength(ticker, font=f_tick)
    d.text(((W - tw) / 2, tick_y + 11), ticker, font=f_tick,
           fill=(255, 255, 255))

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
