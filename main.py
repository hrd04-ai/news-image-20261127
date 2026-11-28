#!/usr/bin/env python3
"""The World in One Day — Friday 27 November 2026.

make.fun news-image-20261127 entry. Draws a single 1024x1024 newspaper-style
summary image from the verified 27 Nov brief. Standard library only.
Run: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from raster import Sheet

PAPER = bytes((247, 240, 220))
INK = bytes((17, 17, 17))
NAVY = bytes((15, 27, 45))
RED = bytes((193, 39, 45))
BLUE = bytes((27, 79, 114))
TEAL = bytes((14, 107, 107))
GOLD = bytes((184, 134, 11))
WHITE = bytes((255, 255, 255))
CREAM = bytes((255, 248, 231))
GREY = bytes((90, 90, 90))
LIGHT = bytes((232, 222, 198))


def draw_ship(s, x, y):
    # simple merchant-ship silhouette for the lead panel
    s.rect(x, y + 60, 220, 26, NAVY)
    s.rect(x + 20, y + 86, 180, 10, NAVY)
    s.rect(x + 150, y + 10, 44, 50, NAVY)
    s.rect(x + 158, y + 18, 12, 12, CREAM)
    s.rect(x + 176, y + 18, 12, 12, CREAM)
    s.rect(x + 30, y + 30, 100, 30, RED)
    s.rect(x + 30, y + 30, 100, 6, INK)
    for i in range(5):
        s.rect(x + 40 + i * 18, y + 40, 10, 12, CREAM)
    # waves
    for wx in range(x - 10, x + 240, 26):
        s.rect(wx, y + 104, 16, 4, BLUE)
        s.rect(wx + 8, y + 112, 16, 4, BLUE)


def panel(s, x, y, w, h, kicker, head_lines, body, accent):
    s.rect(x, y, w, h, CREAM)
    s.frame(x, y, w, h, INK, 3)
    s.rect(x, y, w, 34, accent)
    s.write(x + 14, y + 8, kicker, 2, WHITE)
    yy = y + 46
    for ln in head_lines:
        s.write(x + 14, yy, ln, 3, INK)
        yy += 30
    s.rect(x + 14, yy + 2, 60, 4, accent)
    s.paragraph(x + 14, yy + 14, body, 2, INK, w - 28, leading=20)


def main():
    s = Sheet(1024, 1024, PAPER)

    # --- masthead ---
    s.rect(0, 0, 1024, 138, NAVY)
    s.rect(0, 138, 1024, 6, RED)
    s.write_centred(512, 14, "THE WORLD IN ONE DAY", 5, CREAM)
    s.write_centred(512, 58, "FRIDAY 27 NOVEMBER 2026", 4, WHITE)
    s.write_centred(512, 98, "WORLD NEWS SUMMED UP IN ONE IMAGE", 2, bytes((180, 200, 220)))

    # --- lead: Gulf ---
    s.rect(28, 160, 968, 216, CREAM)
    s.frame(28, 160, 968, 216, INK, 3)
    s.rect(28, 160, 968, 36, RED)
    s.write(44, 168, "LEAD STORY  •  GULF / ENERGY", 2, WHITE)
    s.write(44, 206, "GULF ON EDGE:", 4, INK)
    s.write(44, 240, "US DISABLES 2ND SHIP", 4, INK)
    s.write(44, 274, "AT IRAN BLOCKADE", 4, INK)
    s.paragraph(44, 312,
                "US MILITARY SAYS IT DISABLED A 2ND MERCHANT SHIP BREACHING ITS IRAN-PORT BLOCKADE. HORMUZ MINE REPORTS ARE CLAIMS, NOT ESTABLISHED.",
                2, INK, 560, leading=20)
    draw_ship(s, 660, 200)
    # Brent box
    s.rect(660, 320, 320, 44, NAVY)
    s.write_centred(820, 330, "BRENT $90.84  +0.22%", 2, WHITE)

    # --- 2x2 grid ---
    panel(s, 28, 392, 476, 188, "EUROPEAN UNION",
          ["EU LOAN STALLED"],
          "€45BN UKRAINE LOAN BACKED BY 24 OF 27. CZECHIA, HUNGARY, SLOVAKIA OUT. SUMMIT ENDS WITH NO DEAL. DECISION 17-18 DEC.",
          BLUE)
    panel(s, 520, 392, 476, 188, "GAZA",
          ["STRIKES KILL 10"],
          "ISRAELI STRIKES KILL 10 INCL. DEPUTY EDUCATION MINISTER ABU NADA AND HIS WIFE. HAMAS WEIGHS REPLY.",
          RED)
    panel(s, 28, 596, 476, 188, "UKRAINE",
          ["155 DRONES OVERNIGHT"],
          "RUSSIA FIRES 155 DRONES, 110 DOWNED, 27 SITES HIT, 1 KILLED IN ZAPORIZHZHIA. ZELENSKYY WARNS ON POWER GRID.",
          TEAL)
    panel(s, 520, 596, 476, 188, "SPAIN",
          ["SPAIN VOTES SUNDAY"],
          "SNAP ELECTION SUNDAY. CONSERVATIVES LEAD, SANCHEZ BEHIND IN POLLS. PP MAY NEED VOX TO GOVERN.",
          GOLD)

    # --- markets / weather strip ---
    s.rect(28, 800, 968, 110, NAVY)
    s.frame(28, 800, 968, 110, INK, 3)
    s.write(44, 812, "MARKETS RALLY", 3, bytes((120, 220, 140)))
    s.paragraph(44, 842, "S&P 500 7,297 +1.6%  •  SHANGHAI +3.74%  •  FTSE 10,699", 2, WHITE, 560, leading=20)
    s.rect(620, 814, 3, 82, bytes((80, 100, 130)))
    s.write(640, 812, "US STORMS", 3, bytes((255, 200, 110)))
    s.paragraph(640, 842, "THANKSGIVING STORMS LEAVE 100K+ HOMES DARK ON BLACK FRIDAY", 2, WHITE, 340, leading=20)

    # --- footer ---
    s.rect(0, 926, 1024, 98, INK)
    s.write_centred(512, 938, "EBOLA 12,021 / 5,904 DEAD  •  UN: 16 HOTSPOTS  •  NZ 65/130", 2, CREAM)
    s.write_centred(512, 964, "CLAIMS LABELLED  •  BRENT $90.84 ONLY  •  SOURCES: 27 NOV WIRE ROUND-UPS", 2, bytes((170, 170, 170)))
    s.write_centred(512, 990, "MAKE.FUN NEWS-IMAGE-20261127", 2, bytes((120, 120, 120)))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if os.path.isdir("/output") else "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    size = s.save_png(path)
    print(f"wrote {path} ({size} bytes)")


if __name__ == "__main__":
    main()
