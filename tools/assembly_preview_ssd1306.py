"""Montage-Vorschau CV-Pilot-Gehäuse 1.5 (kompakt, Snap-in-Deckel).
Geometrie aus cv-pilot-gehaeuse.scad nachgebaut (Quader/Zylinder),
gerendert mit einem kleinen Z-Buffer-Rasterizer (numpy)."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

# ------------------------- Maße aus der .scad -------------------------
wall, floor_t = 2.5, 2.5
in_w, in_d, in_h = 66, 37, 18
out_w, out_d = in_w + 2 * wall, in_d + 2 * wall
top = floor_t + in_h
R = 3                                   # Außenradius Ecken
disp_pcb_w, disp_pcb_h, disp_stack = 38.0, 12.0, 3.6   # SSD1306 0,91"
win_w, win_h, win_cz = 24.0, 7.5, 6.0
win_cx = 21.0          # Fenstermitte ab linker Platinenkante (Stiftleiste links)
disp_x0 = in_w / 2 - win_cx   # Fenster mittig in der Front
esp_w, esp_l, esp_raise, esp_x, esp_over = 18.0, 22.6, 3.0, 3.5, 1.0
esp_y0 = in_d - esp_l - esp_over
usb_w, usb_h = 13.0, 8.0
mpu_w, mpu_d, mpu_hdx, mpu_hin, mpu_raise = 21.2, 16.4, 15.2, 2.5, 4
mpu_x0, mpu_y0 = 24.5, 11
mmc_w, mmc_d, mmc_hdy, mmc_raise = 17.8, 25.4, 20.3, 4
mmc_x0, mmc_y0 = in_w - mmc_w - 1.5, 11
lid_t = 2.5
snap_w, snap_t, snap_len, snap_engage, snap_clear, snap_hook_h = 10, 1.6, 10, 0.5, 0.3, 3.0
snap_y = [10, 27]

A = lambda x, y: (x + wall, y + wall)   # innen -> außen

# ------------------------- Farben -------------------------
CASE = (236, 196, 64)
CASE_IN = (222, 182, 52)
HOLE = (60, 50, 20)
PCB_DISP = (40, 90, 170)
GLASS = (18, 18, 22)
PCB_ESP = (55, 55, 60)
PCB_MPU = (120, 60, 150)
PCB_MMC = (30, 40, 110)
METAL = (200, 200, 205)
CHIP = (25, 25, 25)
GOLD = (215, 170, 60)

tris, cols, ids = [], [], []
_id = [0]


def new_id():
    _id[0] += 1
    return _id[0]


def add_quad(p, c, oid):
    tris.append((p[0], p[1], p[2])); cols.append(c); ids.append(oid)
    tris.append((p[0], p[2], p[3])); cols.append(c); ids.append(oid)


def box(x0, y0, z0, x1, y1, z1, c):
    oid = new_id()
    v = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
         (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
    for f in [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (3, 0, 4, 7)]:
        add_quad([v[i] for i in f], c, oid)


def cyl(cx, cy, z0, z1, r, c, n=40, cap=True, cap_col=None):
    oid = new_id()
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        p0 = (cx + r * math.cos(a0), cy + r * math.sin(a0))
        p1 = (cx + r * math.cos(a1), cy + r * math.sin(a1))
        add_quad([(p0[0], p0[1], z0), (p1[0], p1[1], z0), (p1[0], p1[1], z1), (p0[0], p0[1], z1)], c, oid)
        if cap:
            tris.append(((cx, cy, z1), p0 + (z1,), p1 + (z1,))); cols.append(cap_col or c); ids.append(oid)


def prism_xz(poly, y0, y1, c):
    """Prisma: Polygon in der x-z-Ebene, von y0 bis y1 extrudiert (konvex)."""
    oid = new_id()
    n = len(poly)
    a = [(x, y0, z) for x, z in poly]
    b = [(x, y1, z) for x, z in poly]
    for i in range(1, n - 1):
        tris.append((a[0], a[i + 1], a[i])); cols.append(c); ids.append(oid)
        tris.append((b[0], b[i], b[i + 1])); cols.append(c); ids.append(oid)
    for i in range(n):
        j = (i + 1) % n
        add_quad([a[i], a[j], b[j], b[i]], c, oid)


def box_in(x0, y0, z0, w, d, h, c):
    ax, ay = A(x0, y0)
    box(ax, ay, z0, ax + w, ay + d, z0 + h, c)


# ------------------------- Gehäuse-Unterteil -------------------------
# Boden
box(R, 0, 0, out_w - R, out_d, floor_t, CASE)
box(0, R, 0, out_w, out_d - R, floor_t, CASE)
for cx, cy in [(R, R), (out_w - R, R), (R, out_d - R), (out_w - R, out_d - R)]:
    cyl(cx, cy, 0, top, R, CASE)          # gerundete Außenecken (volle Höhe)

# Frontwand mit Display-Fenster
wx0 = wall + disp_x0 + win_cx - win_w / 2
wx1 = wx0 + win_w
wz0 = floor_t + win_cz - win_h / 2
wz1 = wz0 + win_h
box(R, 0, floor_t, wx0, wall, top, CASE)
box(wx1, 0, floor_t, out_w - R, wall, top, CASE)
box(wx0, 0, floor_t, wx1, wall, wz0, CASE)
box(wx0, 0, wz1, wx1, wall, top, CASE)

# Rückwand mit USB-Loch und Lüftungsschlitzen
ux = wall + esp_x + 0.3 + esp_w / 2
uz = floor_t + esp_raise + 1.0 + 1.6
ux0, ux1, uz0, uz1 = ux - usb_w / 2, ux + usb_w / 2, uz - usb_h / 2, uz + usb_h / 2
vz0, vz1 = floor_t + in_h - 6, floor_t + in_h - 2
vents = [(wall + 28 + i * 6, wall + 28 + i * 6 + 2.5) for i in range(5)]
yb0, yb1 = out_d - wall, out_d
box(R, yb0, floor_t, out_w - R, yb1, uz0, CASE)
box(R, yb0, uz0, ux0, yb1, uz1, CASE)
box(ux1, yb0, uz0, out_w - R, yb1, uz1, CASE)
box(R, yb0, uz1, out_w - R, yb1, vz0, CASE)
xs = [R] + [v for pair in vents for v in pair] + [out_w - R]
for i in range(0, len(xs), 2):
    box(xs[i], yb0, vz0, xs[i + 1], yb1, vz1, CASE)
box(R, yb0, vz1, out_w - R, yb1, top, CASE)

# Seitenwände mit Rastschlitzen
sz0, sz1 = top - snap_len - 0.2, top - snap_len - 0.2 + snap_hook_h + 0.3
for x0, x1 in ((0, wall), (out_w - wall, out_w)):
    box(x0, R, floor_t, x1, out_d - R, sz0, CASE)
    box(x0, R, sz1, x1, out_d - R, top, CASE)
    ys = [R] + [v for y in snap_y for v in (wall + y - (snap_w + 1) / 2, wall + y + (snap_w + 1) / 2)] + [out_d - R]
    for i in range(0, len(ys), 2):
        box(x0, ys[i], sz0, x1, ys[i + 1], sz1, CASE)


# Display-Halterung
gap, rib, rh = 0.3, 1.6, disp_pcb_h + 1
box_in(disp_x0 - gap - rib, 0, floor_t, rib, disp_stack + gap + rib, rh, CASE_IN)
box_in(disp_x0 + disp_pcb_w + gap, 0, floor_t, rib, disp_stack + gap + rib, rh, CASE_IN)
box_in(disp_x0 + 3.0, disp_stack + gap, floor_t, 3, rib, rh, CASE_IN)          # neben der Stiftleiste
box_in(disp_x0 + disp_pcb_w - 3, disp_stack + gap, floor_t, 3 + gap + rib, rib, rh, CASE_IN)

# ESP-Tasche
c, t = 0.3, 1.2
L = esp_l + esp_over + t
box_in(esp_x - t, esp_y0 - t, floor_t, t, L, esp_raise + 3, CASE_IN)
box_in(esp_x + esp_w + 2 * c, esp_y0 - t, floor_t, t, L, esp_raise + 3, CASE_IN)
box_in(esp_x, esp_y0 - t, floor_t, esp_w + 2 * c, t, esp_raise + 3, CASE_IN)
box_in(esp_x, esp_y0, floor_t, esp_w + 2 * c, 2, esp_raise, CASE_IN)
box_in(esp_x, esp_y0 + esp_l - 2, floor_t, esp_w + 2 * c, 2, esp_raise, CASE_IN)

# MPU-Halter
for dx in (-mpu_hdx / 2, mpu_hdx / 2):
    ax, ay = A(mpu_x0 + mpu_w / 2 + dx, mpu_y0 + mpu_d - mpu_hin)
    cyl(ax, ay, floor_t, floor_t + mpu_raise, 2.75, CASE_IN)
box_in(mpu_x0 + 2, mpu_y0 + 0.5, floor_t, mpu_w - 4, 2, mpu_raise, CASE_IN)

# MMC-Halter
for dy in (-mmc_hdy / 2, mmc_hdy / 2):
    ax, ay = A(mmc_x0 + mmc_w / 2, mmc_y0 + mmc_d / 2 + dy)
    cyl(ax, ay, floor_t, floor_t + mmc_raise, 2.75, CASE_IN)

# ------------------------- Platinen -------------------------
# Display
box_in(disp_x0, disp_stack - 1.6, floor_t, disp_pcb_w, 1.6, disp_pcb_h, PCB_DISP)
box_in(disp_x0 + 6, 0.02, floor_t + 0.3, 30, disp_stack - 1.6 - 0.02, 11.4, GLASS)
for i in range(4):     # Stiftleiste an der linken Schmalseite, Pins nach hinten
    box_in(disp_x0 + 1.0, disp_stack, floor_t + 1.8 + i * 2.54, 0.8, 6, 0.8, GOLD)

# ESP32-C3 SuperMini
ez = floor_t + esp_raise
box_in(esp_x + c, esp_y0, ez, esp_w, esp_l, 1.0, PCB_ESP)
box_in(esp_x + c + esp_w / 2 - 4.5, esp_y0 + esp_l - 6.5, ez + 1, 9, 6.5 + esp_over, 3.2, METAL)
box_in(esp_x + c + esp_w / 2 - 2.5, esp_y0 + 8, ez + 1, 5, 5, 0.9, CHIP)
box_in(esp_x + c + 3, esp_y0 + 1, ez + 1, 12, 2.5, 0.8, CHIP)       # Antenne
for side in (0, 1):
    for i in range(8):
        x = esp_x + c + (1.2 if side == 0 else esp_w - 1.2)
        ax, ay = A(x, esp_y0 + 3 + i * 2.54)
        cyl(ax, ay, ez + 1, ez + 1.05, 0.7, GOLD, n=12)

# MPU6050
mz = floor_t + mpu_raise
box_in(mpu_x0, mpu_y0, mz, mpu_w, mpu_d, 1.6, PCB_MPU)
box_in(mpu_x0 + mpu_w / 2 - 2, mpu_y0 + mpu_d / 2 - 1, mz + 1.6, 4, 4, 0.9, CHIP)
for i in range(8):
    ax, ay = A(mpu_x0 + 1.7 + i * 2.54, mpu_y0 + 1.3)
    cyl(ax, ay, mz + 1.6, mz + 1.65, 0.7, GOLD, n=12)

# MMC5603
kz = floor_t + mmc_raise
box_in(mmc_x0, mmc_y0, kz, mmc_w, mmc_d, 1.6, PCB_MMC)
box_in(mmc_x0 + mmc_w / 2 - 1, mmc_y0 + mmc_d / 2 - 1, kz + 1.6, 2, 2, 0.6, CHIP)
for dy in (3, mmc_d - 3 - 3):
    box_in(mmc_x0 + mmc_w / 2 - 3, mmc_y0 + dy, kz + 1.6, 6, 3, 2.8, (230, 230, 230))  # STEMMA-QT

BASE_N = len(tris)
LID = (150, 200, 235)


def build_lid(z0=top, flip=False):
    """Deckel; z0 = Höhe der Deckelunterseite. flip = Druckorientierung."""
    start = len(tris)
    c = snap_clear
    box(R, 0, 0, out_w - R, out_d, lid_t, LID)
    box(0, R, 0, out_w, out_d - R, lid_t, LID)
    for cx, cy in [(R, R), (out_w - R, R), (R, out_d - R), (out_w - R, out_d - R)]:
        cyl(cx, cy, 0, lid_t, R, LID)
    # Zentrierrand vorne/hinten
    rx0, rx1, ry0, ry1 = wall + c, out_w - wall - c, wall + c, out_d - wall - c
    box(rx0, ry0, -3, rx1, ry0 + 1.5, 0, LID)
    box(rx0, ry1 - 1.5, -3, rx1, ry1, 0, LID)
    # Zentrierrand links/rechts mit Lücken
    gaps = [(wall + y - snap_w / 2 - 1, wall + y + snap_w / 2 + 1) for y in snap_y]
    ys = [ry0 + 1.5] + [v for g in gaps for v in g] + [ry1 - 1.5]
    for xa, xb in ((rx0, rx0 + 1.5), (rx1 - 1.5, rx1)):
        for i in range(0, len(ys), 2):
            box(xa, ys[i], -3, xb, ys[i + 1], 0, LID)
    # Andruckklötze Display
    press = in_h - disp_pcb_h - 0.3
    for x in (disp_x0, disp_x0 + disp_pcb_w - 6):
        box(wall + x, wall + 0.5, -press, wall + x + 6, wall + disp_stack, 0, LID)
    # Schnapphaken
    f, e = wall + c, c + snap_engage
    for y in snap_y:
        y0, y1 = wall + y - snap_w / 2, wall + y + snap_w / 2
        for mir in (False, True):
            X = (lambda x: out_w - x) if mir else (lambda x: x)
            xa, xb = sorted((X(f), X(f + snap_t)))
            box(xa, y0, -snap_len, xb, y1, 0, LID)
            poly = [(X(f + 0.5), -snap_len), (X(f), -snap_len),
                    (X(f - e), -snap_len + snap_hook_h - 1.2), (X(f - e), -snap_len + snap_hook_h),
                    (X(f + 0.5), -snap_len + snap_hook_h)]
            if mir:
                poly = poly[::-1]
            prism_xz(poly, y0, y1, (120, 175, 215))
    # verschieben / drehen
    for k in range(start, len(tris)):
        pts = []
        for (x, y, z) in tris[k]:
            if flip:
                pts.append((x, out_d - y, -z + lid_t))
            else:
                pts.append((x, y, z + z0))
        tris[k] = tuple(pts)


SCENES = {}
SCENES["open"] = list(range(BASE_N))
build_lid(top + 0.0)
SCENES["closed"] = list(range(len(tris)))
n0 = len(tris)
build_lid(flip=True)
SCENES["lid"] = list(range(n0, len(tris)))

# ------------------------- Renderer -------------------------
TA = np.array(tris, dtype=float)
CA = np.array(cols, dtype=float)
IA = np.array(ids)


def render(az, el, size=(1400, 1000), ss=2, margin=60, scene="open"):
    sel = SCENES[scene]
    T, C, I = TA[sel], CA[sel], IA[sel]
    W, H = size[0] * ss, size[1] * ss
    a, e = math.radians(az), math.radians(el)
    fwd = np.array([math.cos(e) * math.sin(a), math.cos(e) * math.cos(a), -math.sin(e)])  # Blickrichtung
    right = np.cross(fwd, [0, 0, 1]); right /= np.linalg.norm(right)
    up = np.cross(right, fwd)
    P = T.reshape(-1, 3) - T.reshape(-1, 3).mean(axis=0)
    sx, sy, sz = P @ right, P @ up, P @ fwd
    span = max(sx.max() - sx.min(), (sy.max() - sy.min()) * W / H)
    scale = (W - 2 * margin * ss) / span
    cx_, cy_ = (sx.max() + sx.min()) / 2, (sy.max() + sy.min()) / 2
    X = (W / 2 + (sx - cx_) * scale).reshape(-1, 3)
    Y = (H / 2 - (sy - cy_) * scale).reshape(-1, 3)
    Z = sz.reshape(-1, 3)

    n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
    nl = np.linalg.norm(n, axis=1); nl[nl == 0] = 1
    n /= nl[:, None]
    light = np.array([-0.45, -0.6, 0.66]); light /= np.linalg.norm(light)
    shade = 0.42 + 0.58 * np.clip(np.abs(n @ light), 0, 1)
    shade *= np.where(n @ fwd < 0, 1.0, 0.85)

    zbuf = np.full((H, W), np.inf)
    img = np.empty((H, W, 3)); img[:] = (250, 249, 245)
    idb = np.zeros((H, W), dtype=int)
    for k in range(len(T)):
        xs, ys, zs = X[k], Y[k], Z[k]
        x0, x1 = int(max(0, math.floor(xs.min()))), int(min(W - 1, math.ceil(xs.max())))
        y0, y1 = int(max(0, math.floor(ys.min()))), int(min(H - 1, math.ceil(ys.max())))
        if x0 > x1 or y0 > y1:
            continue
        den = (ys[1] - ys[2]) * (xs[0] - xs[2]) + (xs[2] - xs[1]) * (ys[0] - ys[2])
        if abs(den) < 1e-9:
            continue
        gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + .5, np.arange(y0, y1 + 1) + .5)
        w0 = ((ys[1] - ys[2]) * (gx - xs[2]) + (xs[2] - xs[1]) * (gy - ys[2])) / den
        w1 = ((ys[2] - ys[0]) * (gx - xs[2]) + (xs[0] - xs[2]) * (gy - ys[2])) / den
        w2 = 1 - w0 - w1
        m = (w0 >= -1e-6) & (w1 >= -1e-6) & (w2 >= -1e-6)
        if not m.any():
            continue
        z = w0 * zs[0] + w1 * zs[1] + w2 * zs[2]
        sub = zbuf[y0:y1 + 1, x0:x1 + 1]
        upd = m & (z < sub - 1e-4)
        sub[upd] = z[upd]
        img[y0:y1 + 1, x0:x1 + 1][upd] = C[k] * shade[k]
        idb[y0:y1 + 1, x0:x1 + 1][upd] = I[k]

    # Kantenlinien: Objektwechsel und Tiefensprünge
    edge = np.zeros((H, W), bool)
    zf = np.where(np.isinf(zbuf), 1e6, zbuf)
    for dy, dx in ((0, 1), (1, 0)):
        a_ = idb[:H - dy, :W - dx] != idb[dy:, dx:]
        b_ = np.abs(zf[:H - dy, :W - dx] - zf[dy:, dx:]) > 1.5
        e_ = a_ | b_
        edge[:H - dy, :W - dx] |= e_
    img[edge] = img[edge] * 0.35
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    return im.resize(size, Image.LANCZOS)


if __name__ == "__main__":
    f_t = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 30)
    f_l = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 22)
    views = [
        (30, 56, "open", "Ohne Deckel von vorne links – alle Platinen montiert, Rastschlitze in den Seitenwänden"),
        (0.01, 89, "open", "Draufsicht ohne Deckel (vorne = unten)"),
        (35, 30, "closed", "Geschlossen – nur noch 23 mm hoch (bisher 40 mm)"),
        (25, 40, "lid", "Deckel in Druckorientierung – 4 kürzere Schnapphaken (10 mm)"),
    ]
    imgs = [render(az, el, scene=sc) for az, el, sc, _ in views]
    w, h = imgs[0].size
    sheet = Image.new("RGB", (w, 70 + len(imgs) * (h + 50)), (250, 249, 245))
    d = ImageDraw.Draw(sheet)
    d.text((40, 22), "Gehäuse SSD1306 0,91\" – Version 1.0 (außen 71 × 42 × 23 mm)",
           font=f_t, fill=(30, 30, 30))
    y = 70
    for im, (_, _, _, lbl) in zip(imgs, views):
        sheet.paste(im, (0, y))
        d.text((40, y + h + 8), lbl, font=f_l, fill=(60, 60, 60))
        y += h + 50
    # Legende
    leg = [("Display SSD1306 0,91\"", PCB_DISP), ("ESP32-C3 SuperMini", PCB_ESP),
           ("MPU6050", PCB_MPU), ("MMC5603", PCB_MMC)]
    lx = w - 330
    for i, (t_, c_) in enumerate(leg):
        d.rectangle([lx, 100 + i * 34, lx + 22, 122 + i * 34], fill=c_, outline=(0, 0, 0))
        d.text((lx + 32, 98 + i * 34), t_, font=f_l, fill=(40, 40, 40))
    sheet.save("gehaeuse-ssd1306-entwurf.png")
    print("ok", len(TA), "Dreiecke")
