"""Entwurf: CV-Pilot-Anzeige auf einem 128x32-OLED (nur Vorschau).
Nutzt nur Grundformen, die ESPHome auch kann (Linie, Rechteck, Kreis,
gefüllter Kreis/Rechteck, Text, kleine Bitmaps als image:)."""
import math
from PIL import Image, ImageDraw
import oled_preview as op

op.H = 32
W, H = 128, 32
F10, F14, F24 = op.F_SMALL, op.F_MED, op.F_LARGE


class O(op.Oled):
    def rect(self, x, y, w, h):
        self.line(x, y, x + w - 1, y); self.line(x, y + h - 1, x + w - 1, y + h - 1)
        self.line(x, y, x, y + h - 1); self.line(x + w - 1, y, x + w - 1, y + h - 1)

    def frect(self, x, y, w, h):
        for yy in range(y, y + h):
            self.line(x, yy, x + w - 1, yy)

    def bmp(self, x, y, rows):
        for dy, r in enumerate(rows):
            for dx, ch in enumerate(r):
                if ch == "X":
                    self.pixel(x + dx, y + dy)


PUMP = [".XXXX..", ".X..X..", ".X..XX.", ".XXXX.X", ".XXXX.X", ".XXXX.X", ".XXXX..", "XXXXXX."]
DROP = ["...X...", "...X...", "..XXX..", ".XXXXX.", ".XXXXX.", "XXXXXXX", ".XXXXX.", "..XXX.."]
BATT = [".X.....X.", "XXXXXXXXX", "X.......X", "X.......X", "X.......X", "XXXXXXXXX"]
SUN = ["X..X..X", ".X.X.X.", "..XXX..", "XXXXXXX", "..XXX..", ".X.X.X.", "X..X..X"]
DIRS = ["N", "NO", "O", "SO", "S", "SW", "W", "NW"]


def sun_word(diff, elev=30):
    d = abs(diff)
    return ("Nacht" if elev <= 0 else "optimal" if d <= 15 else "sehr gut" if d <= 30
            else "gut" if d <= 60 else "seitlich" if d <= 90 else "schlecht")


def obd_symbol(it, x, y, state):
    if state == "x":
        it.line(x - 3, y - 3, x + 3, y + 3); it.line(x - 3, y + 3, x + 3, y - 3)
    elif state == "on":
        it.filled_circle(x, y, 3)
    else:
        it.circle(x, y, 3)


def mini_level(it, ax, ay, cx=15, cy=15, r=15, px_per_deg=2.2, clamp=10):
    it.circle(cx, cy, r)
    it.circle(cx, cy, 4)
    it.line(cx - r + 2, cy, cx - 7, cy); it.line(cx + 7, cy, cx + r - 2, cy)
    it.line(cx, cy - r + 2, cx, cy - 7); it.line(cx, cy + 7, cx, cy + r - 2)
    bx, by = ax * px_per_deg, ay * px_per_deg
    d = math.hypot(bx, by)
    if d > clamp:
        bx, by = bx * clamp / d, by * clamp / d
    it.circle(cx + int(round(bx)), cy + int(round(by)), 2)


# ------------------------------------------------------------------
# Variante A – alles auf einen Blick
# ------------------------------------------------------------------
def var_a(it, ax, ay, heading, sun_diff, diesel, adblue, volt, obd="on", elev=30):
    mini_level(it, ax, ay)
    it.line(32, 0, 32, 31)
    it.text(36, -1, F10, "TOP_LEFT", f"{DIRS[int((heading + 22.5) / 45) % 8]} {heading:.0f}°")
    word = sun_word(sun_diff, elev)
    it.text(127, -1, F10, "TOP_RIGHT", word)
    it.bmp(127 - int(F10.getlength(word)) - 10, 2, SUN)
    it.bmp(36, 12, PUMP); it.text(45, 10, F10, "TOP_LEFT", f"{diesel:.0f}%")
    it.bmp(70, 12, DROP); it.text(79, 10, F10, "TOP_LEFT", f"{adblue:.0f}%")
    it.text(127, 10, F10, "TOP_RIGHT", f"{volt:.1f}V")
    if abs(ax) < 0.8 and abs(ay) < 0.8:
        it.text(36, 21, F10, "TOP_LEFT", "waagerecht")
    else:
        it.text(36, 21, F10, "TOP_LEFT", f"X{ax:+.1f} Y{ay:+.1f}")
    obd_symbol(it, 123, 27, obd)


# ------------------------------------------------------------------
# Variante B – drei Seiten, wechseln alle 4 s
# ------------------------------------------------------------------
PAGES = 4   # Titel + Libelle + Kompass + Fahrzeug


def page_dots(it, page):
    # Seitenanzeige: aktive Seite = 3x3-Punkt, andere = 1 Pixel
    for i in range(PAGES):
        y = 4 + i * 7
        if i == page:
            it.frect(124, y - 1, 3, 3)
        else:
            it.pixel(125, y)


def var_b_title(it, fw="0.2.0"):
    it.text(60, 1, F14, "TOP_CENTER", "CV-Pilot")
    it.text(60, 18, F10, "TOP_CENTER", f"Version {fw}")
    page_dots(it, 0)


def var_b_level(it, ax, ay):
    mini_level(it, ax, ay, px_per_deg=2.2)
    if abs(ax) < 0.8 and abs(ay) < 0.8:
        it.text(76, 16, F14, "CENTER", "waagerecht")
    else:
        it.text(38, 0, F14, "TOP_LEFT", "X"); it.text(118, 0, F14, "TOP_RIGHT", f"{ax:+.1f}°")
        it.text(38, 16, F14, "TOP_LEFT", "Y"); it.text(118, 16, F14, "TOP_RIGHT", f"{ay:+.1f}°")
    page_dots(it, 1)


def var_b_compass(it, heading, sun_diff, elev=30):
    cx, cy, r = 15, 15, 14
    it.circle(cx, cy, r)
    it.frect(cx - 1, cy - r - 0, 3, 3)          # Markierung = Fahrzeugfront
    a = math.radians(-heading)                 # Nordpfeil relativ zum Fahrzeug
    tx, ty = cx + (r - 3) * math.sin(a), cy - (r - 3) * math.cos(a)
    it.line(cx, cy, int(round(tx)), int(round(ty)))
    it.filled_circle(int(round(tx)), int(round(ty)), 2)
    it.text(38, -1, F14, "TOP_LEFT", DIRS[int((heading + 22.5) / 45) % 8])
    it.text(118, -1, F14, "TOP_RIGHT", f"{heading:.0f}°")
    it.bmp(38, 20, SUN)
    it.text(48, 17, F10, "TOP_LEFT", f"Sonne {sun_word(sun_diff, elev)}")
    page_dots(it, 2)


def var_b_vehicle(it, diesel, adblue, volt, obd="on"):
    cols = [(PUMP, f"{diesel:.0f}%", 18), (DROP, f"{adblue:.0f}%", 56), (BATT, f"{volt:.1f}V", 96)]
    for bmp, txt, cx in cols:
        it.bmp(cx - len(bmp[0]) // 2, 1, bmp)
        it.text(cx, 12, F14, "TOP_CENTER", txt)
    obd_symbol(it, 117, 4, obd)
    page_dots(it, 3)


# ------------------------------------------------------------------
# Variante C – zwei Röhrenlibellen wie an der Wasserwaage
# ------------------------------------------------------------------
def vial(it, x, y, w, h, deg, px_per_deg=4.0):
    it.rect(x, y, w, h)
    cx = x + w // 2
    it.line(cx - 6, y, cx - 6, y + h - 1); it.line(cx + 6, y, cx + 6, y + h - 1)
    off = max(-(w // 2 - 7), min(w // 2 - 7, deg * px_per_deg))
    bx = cx + int(round(off))
    # Blase als "Pille": 2 Kreise + Rechteck (ESPHome-Grundformen)
    it.filled_circle(bx - 2, y + h // 2, 2); it.filled_circle(bx + 2, y + h // 2, 2)
    it.frect(bx - 2, y + h // 2 - 2, 5, 5)


def var_c(it, ax, ay, heading, diesel, adblue, volt, obd="on"):
    it.text(0, -1, F10, "TOP_LEFT", "H")
    vial(it, 8, 1, 52, 11, ax)
    it.text(0, 15, F10, "TOP_LEFT", "V")
    vial(it, 8, 17, 52, 11, ay)
    it.line(63, 0, 63, 31)
    it.text(67, -1, F10, "TOP_LEFT", DIRS[int((heading + 22.5) / 45) % 8])
    it.text(118, -1, F10, "TOP_RIGHT", f"{heading:.0f}°")
    it.bmp(67, 12, PUMP); it.text(76, 10, F10, "TOP_LEFT", f"{diesel:.0f}%")
    it.bmp(98, 12, DROP); it.text(127, 10, F10, "TOP_RIGHT", f"{adblue:.0f}%")
    it.bmp(67, 23, BATT); it.text(79, 21, F10, "TOP_LEFT", f"{volt:.1f}V")
    obd_symbol(it, 123, 4, obd)


SCREENS = [
    ("A1  Alles auf einen Blick – Fahrt",
     lambda it: var_a(it, 1.2, -0.4, 47, 48, 63, 80, 14.2, "on")),
    ("A2  Alles auf einen Blick – Stellplatz waagerecht",
     lambda it: var_a(it, 0.3, -0.2, 212, 8, 61, 79, 12.7, "off")),
    ("B1  Wechselseiten – Seite 1 Libelle",
     lambda it: var_b_level(it, 1.2, -0.4)),
    ("B2  Wechselseiten – Seite 2 Kompass/Sonne",
     lambda it: var_b_compass(it, 47, 48)),
    ("B3  Wechselseiten – Seite 3 Fahrzeug",
     lambda it: var_b_vehicle(it, 63, 80, 14.2, "on")),
    ("B1  Wechselseiten – Libelle waagerecht",
     lambda it: var_b_level(it, 0.3, -0.2)),
    ("C1  Röhrenlibellen – schief",
     lambda it: var_c(it, 2.5, -1.4, 47, 63, 80, 14.2, "on")),
    ("C2  Röhrenlibellen – waagerecht, Motor aus",
     lambda it: var_c(it, 0.2, -0.1, 212, 61, 79, 12.7, "off")),
]


def render_sheet(path, scale=6, cols=2):
    pad, label_h, bezel = 28, 36, 10
    cell_w = W * scale + 2 * bezel
    cell_h = H * scale + 2 * bezel + label_h
    rows = math.ceil(len(SCREENS) / cols)
    sheet = Image.new("RGB", (cols * cell_w + (cols + 1) * pad,
                              rows * cell_h + (rows + 1) * pad + 90), (236, 236, 232))
    d = ImageDraw.Draw(sheet)
    d.text((pad, 16), "CV-Pilot – Entwurf für 128×32-OLED (Maßstab 6:1)", font=op.font(24), fill=(30, 30, 30))
    d.text((pad, 50), "A: alles auf einer Seite · B: 3 Seiten im Wechsel · C: Röhrenlibellen",
           font=op.font(17), fill=(80, 80, 80))
    on, off = (225, 240, 255), (14, 16, 20)
    lf = op.font(17)
    for i, (label, fn) in enumerate(SCREENS):
        it = O()
        fn(it)
        c, r = i % cols, i // cols
        x0 = pad + c * (cell_w + pad)
        y0 = 90 + pad + r * (cell_h + pad)
        d.rounded_rectangle([x0, y0, x0 + cell_w, y0 + H * scale + 2 * bezel], radius=8, fill=(4, 4, 6))
        px = it.img.load()
        for yy in range(H):
            for xx in range(W):
                sx, sy = x0 + bezel + xx * scale, y0 + bezel + yy * scale
                d.rectangle([sx, sy, sx + scale - 2, sy + scale - 2], fill=on if px[xx, yy] else off)
        d.text((x0 + 2, y0 + H * scale + 2 * bezel + 8), label, font=lf, fill=(40, 40, 40))
    sheet.save(path)


if __name__ == "__main__":
    render_sheet("oled-128x32-entwurf.png")
