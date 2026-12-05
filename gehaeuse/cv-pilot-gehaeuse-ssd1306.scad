// =================================================================
// CV-Pilot (CamperVan-Pilot) – Gehäuse "Oberschrank flach" für
// SSD1306 0,91" 128x32 – Version 2.2
// abgeleitet von cv-pilot-gehaeuse.scad 1.5 (1,3"-Display)
//
// Änderungen:
//  2.2 – Halterung: Haken greifen weiter unter das Gehäuse (hook_h
//        1,2 -> 2,0 mm) und haben eine fast flache Haltefläche (20° statt
//        45°), damit sie nicht mehr von der Unterkante abspringen.
//        Federarme steifer (arm_t 2,0 -> 2,4 mm), seitliches Spiel kleiner
//        (mnt_clear 0,3 -> 0,2 mm). Herausnehmen jetzt durch Auseinander-
//        drücken der Arme. Nur die Halterung neu drucken
//  2.1 – Halterung ohne Schraublöcher (mnt_screws = false): Montage mit
//        3M-Doppelklebeband über die ganze Platte. Löcher bei Bedarf mit
//        mnt_screws = true wieder einschalten. Nur Halterung neu drucken
//  2.0 – Halterung: Schraublöcher je eines links und rechts, mittig in
//        der Tiefe (vorher beide links). Nur die Halterung neu drucken
//  1.9 – Halterung neu: wird UNTER ein Regalbrett geschraubt, das
//        Gehäuse hängt darunter (Deckel oben am Brett). Gehäuse von unten
//        hineindrücken, zwei Federarme greifen mit Haken unter die
//        Unterkante des Unterteils. Anschläge vorne/hinten. Zum
//        Herausnehmen kräftig nach unten ziehen. Gehäuse unverändert
//  1.8 – Neue Snap-in-Halterung (part "mount"): wird im Schrank fest
//        montiert (Schrauben oder Klebeband), das Gehäuse wird von vorne
//        eingeschoben und rastet ein. Zum Herausnehmen kräftig nach vorne
//        ziehen. Zwei Federarme greifen mit einer Nase in die vorderen
//        Rastschlitze des Gehäuses – Unterteil und Deckel bleiben
//        unverändert, nur die Halterung drucken
//  1.7 – ESP-Niederhalter drückt weniger (esp_press 0,3 -> 0,1 mm), der
//        Steg wird dadurch 0,2 mm kürzer. Nur den Deckel neu drucken
//  1.6 – Fenster 1,5 mm höher (win_center_z 6,0 -> 7,5 mm): die sichtbare
//        Fläche sitzt auf dem Modul nicht mittig. Nur das Unterteil neu
//        drucken
//  1.5 – Niederhalter für den ESP32-C3 am Deckel: drückt von oben auf die
//        USB-C-Buchse, damit der ESP nicht mehr in der Tasche wackelt.
//        Nur den Deckel neu drucken
//  1.4 – Platinen ohne Schrauben: Steckstifte zum Einkleben (part "pins").
//        Schaft passt durch das Platinenloch in den Halter, der Kopf
//        liegt oben auf der Platine. Halterlöcher passend vergrößert
//        (MPU 2,9 mm, MMC 2,4 mm). Unterteil + Stifte neu drucken
//  1.3 – MMC5603: 4 Halter in den Ecken statt 2 in der Mittellinie
//        (Adafruit-Board hat 4 Löcher, je 2,54 mm vom Rand -> Lochabstand
//        12,7 x 20,3 mm). Nur das Unterteil neu drucken
//  1.2 – Korrektur von 1.1 (falsche Richtung): win_center_x 23 -> 19 mm,
//        also 4 mm zurück bzw. 2 mm gegenüber 1.0. Die Display-Halterung
//        rückt dafür im Gehäuse 2 mm nach rechts (gegenüber 1.0).
//        Nur das Unterteil neu drucken, der Deckel bleibt gleich
//  1.1 – (falsche Richtung) Fenster sitzt 2 mm weiter rechts auf der Platine (win_center_x
//        21 -> 23 mm, am echten Modul gemessen): links war die Anzeige
//        angeschnitten. Fenster bleibt mittig in der Front, die
//        Display-Halterung rückt dafür 2 mm nach links. Nur das
//        Unterteil neu drucken, der Deckel bleibt gleich
//  1.0 – erste Version für das 0,91"-Display: außen ca. 71 x 42 x 23 mm
//        (1,3"-Version: 71 x 39 x 40 mm). Display 38 x 12 mm, Stiftleiste
//        links, Fenster mittig in der Front. Abstandshalter 4 mm, Haken
//        10 mm, Gehäuse 3 mm tiefer (Platz für die Display-Pins)
//
// ACHTUNG Firmware: für dieses Display muss cv-pilot.yaml angepasst
// werden (model "SSD1306 128x32" und neues Layout) – das ist noch offen.
//
// Montage: steht auf einem waagerechten Boden (Oberschrank-Boden,
// Regal), glatter Gehäuseboden ohne Schraublöcher. Display zeigt
// senkrecht nach vorne, USB-C-Kabel geht hinten raus.
// Ab 1.9 optional hängend unter einem Regalbrett mit Halterung
// (part "mount", siehe unten).
//
// Teile (part):
//   "base"    – Unterteil mit Display-Fenster und Halterungen
//   "lid"     – Deckel (zum Drucken bereits umgedreht)
//   "pins"    – Steckstifte für MPU6050 (3 Stück) und MMC5603 (5 Stück),
//               je einer Reserve; Kopf nach unten drucken
//   "mount"   – Snap-in-Halterung unter dem Regalbrett (ab 1.9)
//   "preview" – Zusammenbau, Platzhalter der Platinen grau-transparent
//               (nur zum Anschauen mit F5 – NICHT als STL exportieren)
//
// Drucken: PETG oder ASA (Wohnmobil wird im Sommer heiß, PLA verzieht),
//   0,2 mm Schicht, 3 Perimeter, keine Stützen nötig.
//   Unterteil mit dem Boden nach unten, Deckel so wie ausgegeben
//   (Haken zeigen nach oben). Deckel mit 100 % Füllung drucken,
//   dann brechen die Schnapphaken nicht.
//
// Deckel (Snap-in):
//   Gerade von oben aufdrücken, bis alle 4 Haken hörbar einrasten.
//   Öffnen: durch die Schlitze links und rechts die Haken mit einem
//   kleinen Schraubendreher nach innen drücken und Deckel abheben.
//   Sitzt er zu stramm/zu locker: snap_engage um 0,1 mm ändern.
//
// Halterung (part "mount"), ab 1.9:
//   Wird mit der Platte unter ein Regalbrett geschraubt, das Gehäuse
//   hängt darunter – Deckel oben an der Platte, Display vorne, USB-C
//   hinten (gleiche Lage wie stehend, Libelle und Kompass passen also).
//   Drucken: Platte auf dem Druckbett, Arme nach oben, keine Stützen,
//   PETG/ASA (federt besser als PLA, verträgt Hitze im Sommer).
//   Befestigen (Standard ab 2.1): 3M-Doppelklebeband über die ganze
//   Platte – Seite vom Druckbett ans Brett, beide Flächen mit
//   Isopropanol entfetten, 30 s fest andrücken, volle Haftung nach 24 h.
//   Alternativ mit mnt_screws = true:
//   2 Senkkopfschrauben 3–3,5 mm (Holzschrauben), je eine
//   links und rechts mittig. Die rechte sitzt über dem Kompass (MMC5603):
//   unbedingt nicht magnetische Schrauben nehmen (Messing oder
//   Edelstahl A2/A4 – mit einem Magneten prüfen), sonst ist der Kompass
//   verfälscht.
//   Einsetzen: Gehäuse von unten gerade hineindrücken, bis beide Haken
//   unter der Unterkante einrasten.
//   Herausnehmen (ab 2.2): beide Arme unten mit Daumen und Zeigefinger
//   leicht nach außen ziehen und das Gehäuse nach unten abnehmen.
//   Hält zu fest/zu locker: hook_h um 0,2–0,3 mm oder arm_t um 0,2 mm
//   ändern; hook_angle größer (z. B. 30°) = lässt sich wieder durch
//   kräftiges Ziehen lösen, hält aber weniger.
//   Druck: die fast flache Unterseite der Haken ist ein kleiner Überhang
//   (2 mm) – druckt ohne Stützen, evtl. mit Lüfter auf 100 %.
//   Libelle nach der Montage mit eingesetztem Gehäuse kalibrieren.
//
// Platinen: Steckstifte (part "pins") von oben durch die Platine in die
//   Halter stecken und mit einem Tropfen Sekundenkleber oder 2K-Kleber
//   im Halterloch verkleben – ganz aus Kunststoff, stört den Kompass nicht
//
// Alle Platinenmaße unten bitte einmal mit dem Messschieber an den
// eigenen Modulen prüfen – die Boards gibt es in leichten Varianten.
// =================================================================

part = "preview";     // [base, lid, pins, mount, preview]

$fn = 48;

// ------------------------- Gehäuse -------------------------------
wall     = 2.5;       // Wandstärke
floor_t  = 2.5;       // Bodenstärke
in_w     = 66;        // Innenbreite  (x, links -> rechts)
in_d     = 37;        // Innentiefe   (y, vorne -> hinten)
in_h     = 18;        // Innenhöhe    (z, Boden -> Deckel)
lid_t    = 2.5;       // Deckelstärke
corner_r = 3;         // Außenradius der Kanten

// ------------------------- Snap-in-Deckel ------------------------
snap_w      = 10;     // Breite eines Hakens
snap_t      = 1.6;    // Dicke der Federzunge
snap_len    = 10;     // Länge der Federzunge unter dem Deckel
snap_engage = 0.5;    // wie weit der Haken in die Wand greift
snap_clear  = 0.3;    // Spiel Deckelrand <-> Innenwand
snap_hook_h = 3.0;    // Hakenhöhe (davon 1,8 mm Einführschräge)
snap_y      = [10, 27];  // Hakenpositionen (Innen-y) links und rechts

// ------------------------- Display SSD1306 0,91" -----------------
disp_pcb_w   = 38.0;  // Platinenbreite (Stiftleiste an der linken Schmalseite)
disp_pcb_h   = 12.0;  // Platinenhöhe (steht senkrecht)
disp_stack   = 3.6;   // Dicke Glas-Vorderseite bis Platinen-Rückseite
disp_pins    = 3.0;   // links von der Kante: Bereich der Stiftleiste (frei halten)
win_w        = 24.0;  // sichtbares Fenster (aktive Fläche ca. 22,4 x 5,6)
win_h        = 7.5;
win_center_x = 19.0;  // Fenstermitte ab LINKER Platinenkante (am Modul ermittelt)
win_center_z = 7.5;   // Fenstermitte über Platinen-UNTERKANTE (am Modul ermittelt)
win_chamfer  = 1.5;   // Fase außen, damit man auch schräg gut sieht

// ------------------------- ESP32-C3 SuperMini --------------------
esp_w     = 18.0;     // Breite
esp_l     = 22.6;     // Länge (USB-C an der Hinterkante)
esp_raise = 3.0;      // Platine liegt 3 mm hoch (Lötstellen darunter)
esp_x     = 3.5;      // Abstand Platine von der linken Innenwand
esp_usb_over = 1.0;   // USB-C-Buchse steht über die Platinenkante (messen!)
usb_shell_h  = 3.2;   // Höhe der USB-C-Buchse über der Platine
esp_press    = 0.1;   // so viel drückt der Niederhalter (Deckel federt leicht)
usb_w     = 13.0;     // Ausschnitt hinten für USB-C-Stecker
usb_h     = 8.0;

// ------------------------- MPU6050 (GY-521) ----------------------
mpu_w      = 21.2;    // entlang x
mpu_d      = 16.4;    // entlang y
mpu_hole_dx = 15.2;   // Lochabstand (Löcher an der Kante OHNE Stiftleiste)
mpu_hole_in = 2.5;    // Lochmitte vom Platinenrand
mpu_raise  = 4;       // Höhe der Abstandshalter
mpu_pin_d  = 2.7;     // Stiftschaft MPU (Platinenloch GY-521 ca. 3,0 mm)
mpu_hole   = mpu_pin_d + 0.2;   // Halterloch: Schaft + Klebespalt

// ------------------------- MMC5603 (Adafruit) --------------------
mmc_w      = 17.8;    // entlang x
mmc_d      = 25.4;    // entlang y
mmc_hole_dx = 12.7;   // Lochabstand quer (4 Löcher in den Ecken,
mmc_hole_dy = 20.3;   //   je 2,54 mm vom Rand) – längs
mmc_raise  = 4;
mmc_pin_d  = 2.2;     // Stiftschaft MMC (Platinenloch Adafruit 2,5 mm)
mmc_hole   = mmc_pin_d + 0.2;

// ------------------------- Steckstifte ---------------------------
pin_head_d = 5.0;     // Kopf, liegt auf der Platine auf
pin_head_h = 1.2;
pcb_t      = 1.6;     // Platinendicke
pin_depth  = mpu_raise - 1.5;   // wie tief der Schaft im Halter steckt

// ------------------------- Halterung (part "mount") -------------
mnt_plate   = 3.0;    // Plattenstärke (wird unter das Brett geschraubt)
mnt_clear   = 0.2;    // Spiel seitlich und vorne/hinten
arm_t       = 2.4;    // Dicke der Federarme (dicker = strammer)
arm_w       = 16;     // Breite der Federarme (mittig an den Seiten)
hook_h      = 2.0;    // wie weit der Haken unter die Unterkante greift
hook_angle  = 20;     // Neigung der Haltefläche (0 = flach, hält am besten)
hook_pre    = 0.15;   // Vorspannung: zieht das Gehäuse an die Platte
stop_w      = 24;     // Breite der Anschläge vorne/hinten
stop_t      = 2.0;    // Dicke der Anschläge
stop_h      = 3.0;    // Höhe der Anschläge (Fenster/USB bleiben frei)
mnt_screws  = false;  // true = 2 Senklöcher für Schrauben (Standard: Klebeband)
screw_d     = 3.6;
screw_head  = 7.2;
screw_x     = 8;      // Abstand der Schraublöcher von der linken/rechten Gehäusekante

// =================================================================
// abgeleitete Maße
// =================================================================
out_w  = in_w + 2 * wall;
out_d  = in_d + 2 * wall;
base_h = floor_t + in_h;


disp_x0 = in_w / 2 - win_center_x;          // Fenster mittig in der Front
esp_y0  = in_d - esp_l - esp_usb_over;       // ESP hinten, USB-Buchse an der Wand
mpu_x0  = 24.5;                              // zwischen ESP-Tasche und MMC
mpu_y0  = 11;                                // hinter dem Display
mmc_x0  = in_w - mmc_w - 1.5;                // rechts, weit weg vom ESP
mmc_y0  = 11;
vent_x0 = 28;                                // Lüftungsschlitze hinten

// Innenkoordinate -> Außenkoordinate
module at_in(x, y, z = floor_t) { translate([wall + x, wall + y, z]) children(); }

module rbox(w, d, h, r) {
    hull() for (x = [r, w - r], y = [r, d - r])
        translate([x, y, 0]) cylinder(r = r, h = h);
}

// =================================================================
// UNTERTEIL
// =================================================================
module base() {
    difference() {
        union() {
            // Schale
            difference() {
                rbox(out_w, out_d, base_h, corner_r);
                at_in(0, 0) cube([in_w, in_d, in_h + 1]);
            }
            display_holder();
            esp_cradle();
            mpu_mount();
            mmc_mount();
        }

        // Display-Fenster mit Fase nach außen
        translate([wall + disp_x0 + win_center_x, 0,
                   floor_t + win_center_z])
            hull() {
                translate([0, wall + 0.01, 0])
                    cube([win_w, 0.02, win_h], center = true);
                translate([0, -0.01, 0])
                    cube([win_w + 2 * win_chamfer, 0.02, win_h + 2 * win_chamfer], center = true);
            }

        // USB-C hinten
        translate([wall + esp_x + 0.3 + esp_w / 2, out_d - wall - 1,
                   floor_t + esp_raise + 1.0 + 1.6])
            rotate([-90, 0, 0])
                hull() for (dx = [-(usb_w - usb_h) / 2, (usb_w - usb_h) / 2])
                    translate([dx, 0, 0]) cylinder(d = usb_h, h = wall + 2);

        // Lüftungsschlitze hinten rechts (weit weg vom Kompass oben)
        for (i = [0 : 4])
            translate([wall + vent_x0 + i * 6, out_d - wall - 1, floor_t + in_h - 6])
                cube([2.5, wall + 2, 4]);

        // Rastschlitze für die Schnapphaken (durchgehend = Entriegelung)
        for (x = [-1, out_w - wall - 1], y = snap_y)
            translate([x, wall + y - (snap_w + 1) / 2, base_h - snap_len - 0.2])
                cube([wall + 2, snap_w + 1, snap_hook_h + 0.3]);

        // Pfeil "vorne" in die Unterseite (Ausrichtung beim Einbau)
        translate([out_w / 2, 10, -0.01]) linear_extrude(0.6)
            mirror([1, 0, 0]) polygon([[-5, 0], [5, 0], [0, -6]]);
    }
}

// Display: Platine wird von oben zwischen Rippen eingeschoben,
// Glas liegt innen an der Frontwand an, Deckel drückt von oben
module display_holder() {
    gap = 0.3;
    rib = 1.6;
    h   = disp_pcb_h + 1;                 // unter dem Zentrierrand des Deckels
    // seitliche Anschläge
    at_in(disp_x0 - gap - rib, 0) cube([rib, disp_stack + gap + rib, h]);
    at_in(disp_x0 + disp_pcb_w + gap, 0) cube([rib, disp_stack + gap + rib, h]);
    // hintere Rippen (halten die Platine an der Frontwand)
    // links NEBEN der Stiftleiste, damit die Pins frei bleiben
    at_in(disp_x0 + disp_pins, disp_stack + gap) cube([3, rib, h]);
    at_in(disp_x0 + disp_pcb_w - 3, disp_stack + gap) cube([3 + gap + rib, rib, h]);
}

// ESP32-C3 SuperMini: Tasche, Platine liegt auf den kurzen Enden auf
// (an den langen Seiten sind die Lötpads)
module esp_cradle() {
    c = 0.3; t = 1.2;
    at_in(esp_x - t, esp_y0 - t)
        difference() {
            cube([esp_w + 2 * (c + t), esp_l + esp_usb_over + t, esp_raise + 3]);
            translate([t, t, -1]) cube([esp_w + 2 * c, esp_l + esp_usb_over + 1, esp_raise + 5]);
        }
    // Auflagen vorne und hinten
    at_in(esp_x, esp_y0) cube([esp_w + 2 * c, 2, esp_raise]);
    at_in(esp_x, esp_y0 + esp_l - 2) cube([esp_w + 2 * c, 2, esp_raise]);
}

// Steckstift, Kopf unten (Druckorientierung). Schaftlänge = Platine +
// Einstecktiefe, Spitze leicht angefast zum leichteren Einführen
module pin(d) {
    L = pcb_t + pin_depth;
    cylinder(d = pin_head_d, h = pin_head_h);
    translate([0, 0, pin_head_h - 0.01]) {
        cylinder(d = d, h = L - 0.4);
        translate([0, 0, L - 0.4]) cylinder(d1 = d, d2 = d - 0.6, h = 0.4);
    }
}

module pins_plate() {
    for (i = [0 : 2]) translate([i * 8, 0, 0]) pin(mpu_pin_d);
    for (i = [0 : 4]) translate([i * 8, 9, 0]) pin(mmc_pin_d);
}

// eingebaute Stifte (nur Vorschau): Kopf liegt auf der Platine
module pins_installed() {
    for (dx = [-mpu_hole_dx / 2, mpu_hole_dx / 2])
        at_in(mpu_x0 + mpu_w / 2 + dx, mpu_y0 + mpu_d - mpu_hole_in,
              floor_t + mpu_raise + pcb_t + pin_head_h)
            rotate([180, 0, 0]) pin(mpu_pin_d);
    for (dx = [-mmc_hole_dx / 2, mmc_hole_dx / 2],
         dy = [-mmc_hole_dy / 2, mmc_hole_dy / 2])
        at_in(mmc_x0 + mmc_w / 2 + dx, mmc_y0 + mmc_d / 2 + dy,
              floor_t + mmc_raise + pcb_t + pin_head_h)
            rotate([180, 0, 0]) pin(mmc_pin_d);
}

module standoff(h, hole) {
    difference() {
        cylinder(d = 5.5, h = h);
        translate([0, 0, 1]) cylinder(d = hole, h = h);
    }
}

// MPU6050 flach auf dem Boden – Libelle braucht eine plane Auflage
module mpu_mount() {
    for (dx = [-mpu_hole_dx / 2, mpu_hole_dx / 2])
        at_in(mpu_x0 + mpu_w / 2 + dx, mpu_y0 + mpu_d - mpu_hole_in)
            standoff(mpu_raise, mpu_hole);
    // Auflage an der Stiftleisten-Kante
    at_in(mpu_x0 + 2, mpu_y0 + 0.5) cube([mpu_w - 4, 2, mpu_raise]);
}

// MMC5603 rechts, möglichst weit weg von ESP und USB-Kabel
module mmc_mount() {
    for (dx = [-mmc_hole_dx / 2, mmc_hole_dx / 2],
         dy = [-mmc_hole_dy / 2, mmc_hole_dy / 2])
        at_in(mmc_x0 + mmc_w / 2 + dx, mmc_y0 + mmc_d / 2 + dy)
            standoff(mmc_raise, mmc_hole);
}

// =================================================================
// DECKEL
// =================================================================
module lid() {
    c = 0.3;
    difference() {
        union() {
            rbox(out_w, out_d, lid_t, corner_r);
            // Zentrierrand
            translate([wall + c, wall + c, -3])
                difference() {
                    cube([in_w - 2 * c, in_d - 2 * c, 3]);
                    translate([1.5, 1.5, -1]) cube([in_w - 2 * c - 3, in_d - 2 * c - 3, 5]);
                    // Lücken im Rand neben den Haken, damit sie federn
                    for (x = [-1, in_w - 2 * c - 2], y = snap_y)
                        translate([x, y - c - snap_w / 2 - 1, -1])
                            cube([3, snap_w + 2, 5]);
                }
            // Andruckklötze über dem Display (links/rechts, nicht über der Stiftleiste)
            press = in_h - disp_pcb_h - 0.3;
            for (x = [disp_x0, disp_x0 + disp_pcb_w - 6])
                translate([wall + x, wall + 0.5, -press])
                    cube([6, disp_stack - 0.5, press]);
            // Niederhalter ESP: Steg auf die USB-C-Buchse (Mitte der Platine,
            // weg von den Lötpads an den Längsseiten und vom Zentrierrand)
            esp_hold = in_h - (esp_raise + 1.0 + usb_shell_h) + esp_press;
            translate([wall + esp_x + 0.3 + esp_w / 2 - 3.5, wall + in_d - 5.5, -esp_hold])
                cube([7, 3.5, esp_hold]);
        }
    }
    // Schnapphaken links und rechts
    for (y = snap_y) {
        snap_hook(y);
        translate([out_w, 0, 0]) mirror([1, 0, 0]) snap_hook(y);
    }
}

// Ein Schnapphaken an der linken Innenwand (Deckel-Koordinaten,
// Deckelunterseite = z 0). Einführschräge unten, Rastkante oben.
module snap_hook(y) {
    f = wall + snap_clear;              // Außenfläche der Federzunge
    e = snap_clear + snap_engage;       // Überstand des Hakens
    translate([0, wall + y, 0]) {
        translate([f, -snap_w / 2, -snap_len]) cube([snap_t, snap_w, snap_len + 0.01]);
        rotate([90, 0, 0])
            linear_extrude(snap_w, center = true)
                polygon([[f + 0.5, -snap_len],
                         [f,       -snap_len],
                         [f - e,   -snap_len + snap_hook_h - 1.2],
                         [f - e,   -snap_len + snap_hook_h],
                         [f + 0.5, -snap_len + snap_hook_h]]);
    }
}

// =================================================================
// SNAP-IN-HALTERUNG (hängend unter einem Regalbrett)
// Ausgabe in Druckorientierung: Platte unten (z 0..mnt_plate), die
// Seite mit den Armen zeigt nach oben = im Einbau nach UNTEN zum
// Gehäuse. Das Gehäuse liegt (auf dem Kopf gedacht) mit dem Deckel auf
// der Platte: x 0..out_w, y 0..out_d, Unterkante bei z = mnt_plate +
// case_h. Die Haken greifen dort mit einer fast flachen Fläche
// (hook_angle) unter die Kante und ziehen das Gehäuse mit hook_pre an die
// Platte (klappert nicht).
// =================================================================
case_h  = base_h + lid_t;                         // Gehäusehöhe (23 mm)
mnt_x0  = -mnt_clear - arm_t;                     // Außenkante links
mnt_w   = out_w + 2 * (mnt_clear + arm_t);
hook_rise = hook_h * tan(hook_angle);                 // Höhe der Haltefläche
// Ansatz der Haltefläche: an der Gehäusekante (x = 0) liegt sie hook_pre
// innerhalb des Gehäuses -> Arm wird leicht aufgebogen, zieht nach oben
hook_z  = mnt_plate + case_h - hook_pre - mnt_clear * tan(hook_angle);
arm_len = hook_z + hook_rise + 0.8 + 1.5 * hook_h;    // Armlänge ab Druckbett

module mount() {
    difference() {
        union() {
            // Platte
            translate([mnt_x0, -mnt_clear - stop_t, 0])
                rbox(mnt_w, out_d + 2 * (mnt_clear + stop_t), mnt_plate, corner_r);
            // Anschläge vorne und hinten (mittig, nur 3 mm hoch)
            for (y = [-mnt_clear - stop_t, out_d + mnt_clear])
                translate([out_w / 2 - stop_w / 2, y, 0])
                    cube([stop_w, stop_t, mnt_plate + stop_h]);
            // Federarme links und rechts
            mount_arm();
            translate([out_w, 0, 0]) mirror([1, 0, 0]) mount_arm();
        }
        // Senklöcher (Kopf auf der Gehäuseseite, also oben im Druck)
        if (mnt_screws)
            for (x = [screw_x, out_w - screw_x])
                translate([x, out_d / 2, 0]) {
                    translate([0, 0, -1]) cylinder(d = screw_d, h = mnt_plate + 2);
                    translate([0, 0, mnt_plate - (screw_head - screw_d) / 2])
                        cylinder(d1 = screw_d, d2 = screw_head, h = (screw_head - screw_d) / 2 + 0.01);
                }
    }
}

// linker Federarm mit Haken (Innenfläche bei x = -mnt_clear)
module mount_arm() {
    xi = -mnt_clear;
    y0 = out_d / 2 - arm_w / 2;
    // Arm
    translate([xi - arm_t, y0, 0]) cube([arm_t, arm_w, arm_len]);
    // Haken: fast flache Haltefläche, gerades Stück, Einführschräge
    // an der Spitze
    translate([0, y0 + arm_w, 0]) rotate([90, 0, 0])
        linear_extrude(arm_w)
            polygon([[xi - 0.01, hook_z],
                     [xi + hook_h, hook_z + hook_rise],
                     [xi + hook_h, hook_z + hook_rise + 0.8],
                     [xi - 0.01, arm_len]]);
}

// =================================================================
// PLATZHALTER (nur Vorschau)
// =================================================================
module dummies() {
    // Display
    color("royalblue") at_in(disp_x0, disp_stack - 1.6) cube([disp_pcb_w, 1.6, disp_pcb_h]);
    color("black") at_in(disp_x0 + 6, 0, floor_t + 0.3) cube([30, disp_stack - 1.6, 11.4]);
    for (i = [0 : 3])        // Stiftleiste links, Pins nach hinten
        color("gold") at_in(disp_x0 + 1, disp_stack, floor_t + 1.8 + i * 2.54) cube([0.8, 6, 0.8]);
    // ESP
    color("dimgray") at_in(esp_x + 0.3, esp_y0, esp_raise + floor_t) cube([esp_w, esp_l, 1.0]);
    color("silver") at_in(esp_x + 0.3 + esp_w / 2 - 4.5, esp_y0 + esp_l - 7 + esp_usb_over, esp_raise + floor_t + 1)
        cube([9, 7.5, 3.2]);
    // MPU
    color("purple") at_in(mpu_x0, mpu_y0, mpu_raise + floor_t) cube([mpu_w, mpu_d, 1.6]);
    // MMC
    color("darkblue") at_in(mmc_x0, mmc_y0, mmc_raise + floor_t) cube([mmc_w, mmc_d, 1.6]);
}

// =================================================================
if (part == "base") base();
else if (part == "lid") translate([0, out_d, lid_t]) rotate([180, 0, 0]) lid();
else if (part == "pins") pins_plate();
else if (part == "mount") mount();
else {
    // Platzhalter mit % = nur Anzeige (F5), werden bei F6/STL-Export
    // NICHT mitgerechnet und verschmelzen nicht mit dem Gehäuse
    base();
    // Halterung darüber (wie unter dem Regalbrett), Arme zeigen nach unten
    translate([0, out_d, case_h + mnt_plate]) rotate([180, 0, 0])
        color("lightgray") mount();
    %dummies();
    %pins_installed();
    translate([0, 0, base_h + 25]) lid();
}
