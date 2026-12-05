"""Pixelgenaue Vorschau der CV-Pilot-OLED-Anzeige (SH1106 128x64).
Bildet die Display-Lambda aus cv-pilot.yaml 0.1.2 nach – inkl. der
ESPHome-Algorithmen für Kreis, gefüllten Kreis und Linie."""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 128, 64
ROBOTO = "/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf"


def font(size):
    f = ImageFont.truetype(ROBOTO, size)
    axes = f.get_variation_axes()
    vals = []
    for a in axes:
        name = a.get("name", b"")
        name = name.decode() if isinstance(name, bytes) else name
        vals.append(400 if "eight" in name else 100)   # Regular, normale Breite
    f.set_variation_by_axes(vals)
    return f


F_SMALL, F_MED, F_LARGE = font(10), font(14), font(24)


class Oled:
    def __init__(self, inverted=False):
        self.fg = 0 if inverted else 1
        self.img = Image.new("1", (W, H), 1 if inverted else 0)
        self.px = self.img.load()

    def pixel(self, x, y):
        if 0 <= x < W and 0 <= y < H:
            self.px[x, y] = self.fg

    def line(self, x1, y1, x2, y2):            # Bresenham wie ESPHome
        dx, dy = abs(x2 - x1), -abs(y2 - y1)
        sx, sy = (1 if x1 < x2 else -1), (1 if y1 < y2 else -1)
        err = dx + dy
        while True:
            self.pixel(x1, y1)
            if x1 == x2 and y1 == y2:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy; x1 += sx
            if e2 <= dx:
                err += dx; y1 += sy

    def _circle(self, cx, cy, r, fill):
        dx, dy, err = -r, 0, 2 - 2 * r
        while True:
            if fill:
                for hx in range(cx + dx, cx - dx + 1):
                    self.pixel(hx, cy + dy); self.pixel(hx, cy - dy)
            else:
                for px, py in ((cx - dx, cy + dy), (cx + dx, cy + dy),
                               (cx + dx, cy - dy), (cx - dx, cy - dy)):
                    self.pixel(px, py)
            e2 = err
            if e2 < dy:
                dy += 1; err += dy * 2 + 1
                if -dx == dy and e2 <= dx:
                    e2 = 0
            if e2 > dx:
                dx += 1; err += dx * 2 + 1
            if dx > 0:
                break

    def circle(self, cx, cy, r): self._circle(cx, cy, r, False)
    def filled_circle(self, cx, cy, r): self._circle(cx, cy, r, True)

    def text(self, x, y, f, align, s):
        anchor = {"TOP_LEFT": "la", "TOP_RIGHT": "ra", "TOP_CENTER": "ma",
                  "CENTER": "mm"}[align]
        layer = Image.new("1", (W, H), 0)
        d = ImageDraw.Draw(layer)
        d.fontmode = "1"                        # ESPHome-Fonts: 1 bit, keine Kantenglättung
        d.text((x, y), s, font=f, fill=1, anchor=anchor)
        lp = layer.load()
        for yy in range(H):
            for xx in range(W):
                if lp[xx, yy]:
                    self.px[xx, yy] = self.fg


# ---------------------------------------------------------------
# Bildschirme
# ---------------------------------------------------------------
def welcome(it):
    it.text(64, 2, F_MED, "TOP_CENTER", "Willkommen")
    it.text(64, 19, F_LARGE, "TOP_CENTER", "CV-Pilot")
    it.text(64, 50, F_SMALL, "TOP_CENTER", "CamperVan-Pilot V0.2.0")


def calibrated(it):
    it.text(64, 32, F_MED, "CENTER", "KALIBRIERT")


def overview(it, ax=None, ay=None, heading=None, sun_diff=None, sun_elev=30,
             elm_ready=True, ecu_awake=True, diesel=None, adblue=None, volt=None,
             dpf_regen=False, blink_on=True):
    it.line(45, 0, 45, 63)
    it.line(48, 28, 117, 28)

    lx, ly, lr = 21, 21, 20
    it.circle(lx, ly, lr)
    it.circle(lx, ly, 6)
    it.line(lx - lr + 3, ly, lx - 9, ly)
    it.line(lx + 9, ly, lx + lr - 3, ly)
    it.line(lx, ly - lr + 3, lx, ly - 9)
    it.line(lx, ly + 9, lx, ly + lr - 3)

    if ax is not None and ay is not None:
        bx, by = ax * 3.2, ay * 3.2
        d = math.hypot(bx, by)
        if d > 15:
            bx, by = bx * 15 / d, by * 15 / d
        it.circle(lx + int(round(bx)), ly + int(round(by)), 3)
        if abs(ax) < 0.8 and abs(ay) < 0.8:
            it.text(lx, 53, F_MED, "CENTER", "OK")
        else:
            it.text(lx, 43, F_SMALL, "TOP_CENTER", f"X{ax:+.1f}")
            it.text(lx, 53, F_SMALL, "TOP_CENTER", f"Y{ay:+.1f}")
    else:
        it.text(lx, 48, F_SMALL, "TOP_CENTER", "MPU...")

    if heading is not None:
        dirs = ["N", "NO", "O", "SO", "S", "SW", "W", "NW"]
        it.text(48, 0, F_MED, "TOP_LEFT", dirs[int((heading + 22.5) / 45) % 8])
        it.text(127, 0, F_MED, "TOP_RIGHT", f"{heading:.0f}°")
    else:
        it.text(48, 0, F_MED, "TOP_LEFT", "Kompass...")

    sun = "--"
    if sun_diff is not None:
        d = abs(sun_diff)
        sun = ("Nacht" if sun_elev <= 0 else "optimal" if d <= 15 else
               "sehr gut" if d <= 30 else "gut" if d <= 60 else
               "seitlich" if d <= 90 else "schlecht")
    it.text(48, 14, F_SMALL, "TOP_LEFT", f"Sonne {sun}")

    if not elm_ready:
        it.line(120, 25, 126, 31); it.line(120, 31, 126, 25)
    elif ecu_awake:
        it.filled_circle(123, 28, 3)
    else:
        it.circle(123, 28, 3)

    fmt = lambda v, f: "--" if v is None else f % v
    it.text(48, 30, F_SMALL, "TOP_LEFT", "Diesel")
    it.text(127, 30, F_SMALL, "TOP_RIGHT", fmt(diesel, "%.0f%%"))
    it.text(48, 41, F_SMALL, "TOP_LEFT", "AdBlue")
    it.text(127, 41, F_SMALL, "TOP_RIGHT", fmt(adblue, "%.0f%%"))
    if dpf_regen:
        if blink_on:
            it.text(48, 52, F_SMALL, "TOP_LEFT", "DPF-Regen!")
    else:
        it.text(48, 52, F_SMALL, "TOP_LEFT", "Bordnetz")
        it.text(127, 52, F_SMALL, "TOP_RIGHT", fmt(volt, "%.1fV"))


SCREENS = [
    ("1  Start (3 s)", lambda it: welcome(it), False),
    ("2  Fahrt – Motor läuft, Steuergerät aktiv",
     lambda it: overview(it, ax=1.2, ay=-0.4, heading=47, sun_diff=48,
                         diesel=63, adblue=80, volt=14.2), False),
    ("3  Stellplatz – waagerecht, Motor aus (Sparmodus)",
     lambda it: overview(it, ax=0.3, ay=-0.2, heading=212, sun_diff=8,
                         ecu_awake=False, diesel=61, adblue=79, volt=12.7), False),
    ("4  Kurz nach dem Start – noch keine Daten",
     lambda it: overview(it, elm_ready=False), False),
    ("5  Schief geparkt – Blase am Rand",
     lambda it: overview(it, ax=-4.1, ay=6.3, heading=95, sun_diff=75,
                         sun_elev=-5, ecu_awake=False, diesel=58, adblue=77,
                         volt=12.5), False),
    ("6  Wie 3, aber „OLED invertiert“",
     lambda it: overview(it, ax=0.3, ay=-0.2, heading=212, sun_diff=8,
                         ecu_awake=False, diesel=61, adblue=79, volt=12.7), True),
]


def render_sheet(path, scale=5, cols=2):
    pad, label_h, bezel = 28, 34, 10
    cell_w = W * scale + 2 * bezel
    cell_h = H * scale + 2 * bezel + label_h
    rows = math.ceil(len(SCREENS) / cols)
    sheet = Image.new("RGB", (cols * cell_w + (cols + 1) * pad,
                              rows * cell_h + (rows + 1) * pad + 40), (236, 236, 232))
    d = ImageDraw.Draw(sheet)
    title_f = font(24)
    label_f = font(17)
    d.text((pad, 18), "CV-Pilot 0.2.0 – OLED-Vorschau (SH1106 128×64, Maßstab 5:1)",
           font=title_f, fill=(30, 30, 30))
    on, off = (225, 240, 255), (14, 16, 20)
    for i, (label, fn, inv) in enumerate(SCREENS):
        it = Oled(inverted=inv)
        fn(it)
        c, r = i % cols, i // cols
        x0 = pad + c * (cell_w + pad)
        y0 = 40 + pad + r * (cell_h + pad)
        d.rounded_rectangle([x0, y0, x0 + cell_w, y0 + H * scale + 2 * bezel],
                            radius=8, fill=(4, 4, 6))
        px = it.img.load()
        for yy in range(H):
            for xx in range(W):
                col = on if px[xx, yy] else off
                sx, sy = x0 + bezel + xx * scale, y0 + bezel + yy * scale
                d.rectangle([sx, sy, sx + scale - 2, sy + scale - 2], fill=col)
        d.text((x0 + 2, y0 + H * scale + 2 * bezel + 8), label, font=label_f, fill=(40, 40, 40))
    sheet.save(path)


if __name__ == "__main__":
    import sys
    render_sheet(sys.argv[1] if len(sys.argv) > 1 else "oled-vorschau.png")
