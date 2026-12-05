"""Animiertes GIF von Variante B (128x32, drei Seiten im Wechsel)."""
import math
from PIL import Image, ImageDraw
import oled32_preview as v

SCALE, BEZEL = 5, 12
FPS = 10
PAGE_S = 4.0
on, off = (225, 240, 255), (14, 16, 20)


def to_img(it, label):
    w, h = v.W * SCALE + 2 * BEZEL, v.H * SCALE + 2 * BEZEL
    im = Image.new("RGB", (w, h + 34), (236, 236, 232))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=8, fill=(4, 4, 6))
    px = it.img.load()
    for yy in range(v.H):
        for xx in range(v.W):
            sx, sy = BEZEL + xx * SCALE, BEZEL + yy * SCALE
            d.rectangle([sx, sy, sx + SCALE - 2, sy + SCALE - 2], fill=on if px[xx, yy] else off)
    d.text((4, h + 7), label, font=v.op.font(17), fill=(50, 50, 50))
    return im


frames = []
total = 2 * 4 * PAGE_S                 # zwei Durchläufe à 4 Seiten
n = int(total * FPS)
for f in range(n):
    t = f / FPS
    page = int(t // PAGE_S) % 4
    cycle = int(t // (4 * PAGE_S))
    it = v.O()
    if page == 0:
        v.var_b_title(it)
        label = "Seite 1 – Titel und Firmware-Version"
    elif page == 1:
        # Durchlauf 1: Fahrzeug fährt auf Auffahrkeile -> wird waagerecht
        k = (t % PAGE_S) / PAGE_S
        if cycle == 0:
            ax = 2.6 * (1 - k) + 0.3 * k
            ay = -1.5 * (1 - k) - 0.2 * k
        else:
            ax, ay = 0.3 + 0.05 * math.sin(t * 7), -0.2 + 0.05 * math.cos(t * 5)
        v.var_b_level(it, round(ax, 1), round(ay, 1))
        label = "Seite 2 – Libelle" + (" (Fahrzeug wird ausgerichtet)" if cycle == 0 else "")
    elif page == 2:
        hd = 47 + 3 * math.sin(t * 0.8)
        v.var_b_compass(it, round(hd), 48 if cycle == 0 else 12)
        label = "Seite 3 – Kompass / Sonne"
    else:
        v.var_b_vehicle(it, 63, 80, 14.2 if cycle == 0 else 12.7, "on" if cycle == 0 else "off")
        label = "Seite 4 – Fahrzeug" + (" (Motor aus)" if cycle == 1 else "")
    frames.append(to_img(it, label))

# Duplikate zusammenfassen -> kleinere Datei
out, durs = [], []
for fr in frames:
    if out and fr.tobytes() == out[-1].tobytes():
        durs[-1] += 1000 // FPS
    else:
        out.append(fr); durs.append(1000 // FPS)
pal = [fr.convert("P", palette=Image.ADAPTIVE, colors=16) for fr in out]
pal[0].save("oled-128x32-variante-b.gif", save_all=True, append_images=pal[1:],
            duration=durs, loop=0, optimize=True)
print(len(out), "Einzelbilder")
