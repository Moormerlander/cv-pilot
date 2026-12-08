# CV-Pilot – CamperVan-Pilot

Selbstgebaute Wohnmobil-Zentrale auf einem **ESP32-C3 SuperMini** mit **ESPHome** und **Home Assistant**:
digitale Libelle, Kompass mit Sonnenstand zur Markise und OBD2-Fahrzeugdaten über Bluetooth LE –
in einem kleinen Gehäuse aus dem 3D-Drucker mit 0,91"-OLED.

![CV-Pilot in Aktion](docs/bilder/cv-pilot-in-aktion.gif)

| | |
|---|---|
| 📐 **Libelle** | MPU6050 – Neigung horizontal/vertikal, Dosenlibelle auf dem Display, Kalibrieren per Knopf in Home Assistant |
| 🧭 **Kompass** | MMC5603 – Fahrtrichtung, Markisenrichtung (Markise rechts = Fahrtrichtung + 90°), wie die Sonne zur Markise steht (aus `sun.sun`) |
| ⛽ **OBD2** | ELM327-Adapter mit Bluetooth LE (z. B. Vgate iCar Pro BLE) – Drehzahl, Tempo, Motorlast, Ladedruck, Temperaturen, Bordspannung, Diesel, AdBlue, Verbrauch, Partikelfilter, Kilometer, **Motorkontrollleuchte und Fehlercodes** |
| 🖥️ **Display** | SSD1306 0,91" 128×32 (4 Seiten im Wechsel) oder SH1106 1,3" 128×64 (Übersicht) |
| 🏠 **Home Assistant** | alle Werte als Entitäten, aufgeteilt in die Unter-Geräte *Libelle*, *Kompass* und *OBD2* |

Entwickelt für einen Fiat Ducato (CAN 29 bit). Libelle und Kompass funktionieren in jedem Fahrzeug,
die OBD-Abfragen sind auf den Ducato abgestimmt (Header für AdBlue und Kilometerzähler in `substitutions`).

---

## Inhalt

```
firmware/
  cv-pilot.yaml               ESPHome-Konfiguration (Version 0.2.14)
  secrets.yaml.example        Vorlage für WLAN-Zugangsdaten
gehaeuse/
  cv-pilot-gehaeuse-ssd1306.scad   Gehäuse für 0,91"-Display + Halterung (Version 2.2)
  cv-pilot-gehaeuse.scad           Gehäuse für 1,3"-Display (Version 1.8)
docs/bilder/                  Fotos und Vorschauen
tools/                        Python-Skripte für die Vorschaubilder (optional)
```

## Hardware

| Bauteil | Hinweis |
|---|---|
| ESP32-C3 SuperMini (USB-C) | |
| MPU6050 (GY-521) | I²C 0x68 – auch Nachbau-Chips mit anderer WHO_AM_I-Kennung laufen (eigene Auslese) |
| MMC5603 Magnetometer (z. B. Adafruit MMC56x3) | I²C 0x30 |
| OLED SSD1306 0,91" 128×32 **oder** SH1106 1,3" 128×64 | I²C 0x3C |
| OBD2-Adapter mit **Bluetooth LE** | kein „klassischer“ Bluetooth-ELM327 – der ESP32-C3 kann nur BLE |
| 12-V-USB-Adapter + USB-C-Kabel | |

### Verkabelung

Alle Module hängen parallel am selben I²C-Bus:

```
ESP32-C3     MPU6050   OLED   MMC5603
3V3    ───── VCC ───── VCC ── VIN
GND    ───── GND ───── GND ── GND
GPIO4  ───── SDA ───── SDA ── SDA
GPIO5  ───── SCL ───── SCL ── SCL
```

- nur 3,3 V verwenden, Leitungen kurz halten (< 30 cm)
- MMC5603 mit Abstand zu ESP und USB-Kabel, kein Metall in der Nähe
- Pin-Reihenfolge am OLED nach Aufdruck prüfen (manche Module: GND–VCC–SCL–SDA)

## Firmware installieren

1. `firmware/cv-pilot.yaml` ins ESPHome-Dashboard übernehmen (z. B. „New Device“ → „Skip“ → Name `cv-pilot` → Inhalt einfügen).
2. `secrets.yaml` mit `wifi_ssid` und `wifi_password` anlegen (Vorlage: `firmware/secrets.yaml.example`).
3. In `substitutions` anpassen:
   - `display_model`: `"SSD1306 128x32"` (Standard) oder `"SH1106 128x64"`
   - `fallback_mac`: MAC-Adresse des eigenen OBD-Adapters – oder `"00:00:00:00:00:00"` für automatische Suche
4. Benötigt ESPHome mit Unterstützung für Unter-Geräte inklusive `relation` (aktuelle Version).
5. Erstes Flashen per USB, danach per OTA.

Bewusst ohne API-Verschlüsselung, OTA-Passwort und Hotspot-Passwort. Wer das möchte, ergänzt
`api: encryption`, `ota: password` und `wifi: ap: password` selbst.

Ohne WLAN oder Home Assistant startet der ESP **nicht** neu – Display, Libelle, Kompass und OBD laufen unterwegs weiter
(nur die Sonnendaten fehlen dann).

## Display

**0,91" (Standard):** 4 Seiten im 4-Sekunden-Wechsel – Titel und Version · Libelle · Kompass mit Sonne · Fahrzeug (Diesel, AdBlue, Bordspannung, OBD-Status).

![Display-Seiten](docs/bilder/oled-128x32-variante-b.gif)

**1,3":** eine Übersichtsseite mit Libelle, Fahrtrichtung, Sonne und Fahrzeugwerten.

OBD-Symbol: ● Steuergerät aktiv · ○ Sparmodus · ✕ Adapter nicht verbunden

## Gehäuse und Halterung (OpenSCAD)

`gehaeuse/cv-pilot-gehaeuse-ssd1306.scad` – außen ca. 71 × 42 × 23 mm, Display zeigt nach vorne, USB-C hinten.
Teil über die Variable `part` wählen und einzeln als STL exportieren:

| `part` | Inhalt | Druck |
|---|---|---|
| `base` | Unterteil | Boden unten |
| `lid` | Snap-in-Deckel mit 4 Schnapphaken und Niederhalter für den ESP | liegt schon richtig |
| `pins` | Steckstifte zum Einkleben (MPU6050 und MMC5603, keine Schrauben) | Kopf unten |
| `mount` | Halterung zum Aufhängen unter einem Regalbrett | Platte unten, ohne Stützen |
| `preview` | nur Ansicht (F5), nicht exportieren | – |

**Halterung:** Platte mit doppelseitigem Klebeband (z. B. 3M) unter das Brett kleben, Gehäuse von unten
hineindrücken – zwei Federarme greifen unter die Unterkante. Zum Abnehmen die Arme leicht spreizen.
Zu fest oder zu locker: `hook_h` bzw. `arm_t` um 0,2 mm ändern. PETG oder ASA empfohlen.

![Halterung](docs/bilder/halterung-ssd1306-entwurf.png)

Alle wichtigen Maße stehen als Parameter oben in den .scad-Dateien, z. B. Lage des Display-Fensters
(`win_center_x`, `win_center_z`) – die sichtbare Fläche ist nicht bei jedem OLED-Modul gleich.

## Home Assistant

Das Gerät **CV-Pilot** erscheint mit drei Unter-Geräten:

- **Libelle** – Horizontal, Vertikal, Status, Kalibrieren, Simulation, MPU6050 erreichbar
- **Kompass** – Fahrt- und Markisenrichtung (Grad und Himmelsrichtung), Sonne zur Markise, Drehung zur Sonne, Nordkorrektur, Status, MMC5603 erreichbar
- **OBD2** – alle Fahrzeugwerte, Motorkontrollleuchte, Anzahl und Text der Fehlercodes (z. B. „P2002“), Vgate-Verbindung, Motorsteuergerät aktiv, Partikelfilter-Regeneration, Kilometerstand setzen, Diagnose (eigener OBD-Befehl, PID-Scan)

![Entitäten](docs/bilder/cv-pilot-entitaeten.png)

Die Bordspannung kommt aus dem Motorsteuergerät (PID `0142`), weil viele OBD-Adapter mit `ATRV` deutlich daneben liegen. Der Adapterwert steht zum Vergleich als Diagnose-Entität „Bordspannung Adapter“ bereit; im Sparmodus wird er automatisch um die gelernte Abweichung korrigiert. Zusätzlich hält „Startspannung“ den tiefsten Wert beim Anlassen fest – ein guter Frühindikator für eine schwächelnde Starterbatterie.

### Einrichten im Fahrzeug

1. **Libelle kalibrieren**, wenn das Fahrzeug wirklich waagerecht steht (vorher mit einer Wasserwaage prüfen).
2. **Kompass-Nordkorrektur** einstellen: Fahrtrichtung mit einer bekannten Richtung vergleichen, Differenz unter „Kompass Nordkorrektur“ eintragen.
3. **Kilometerstand** einmal unter „Kilometerstand setzen“ eintragen – danach zählt der ESP aus PID `0131` weiter.
4. **Tankgrößen** unter „Tankgröße Diesel“ und „Tankgröße AdBlue“ eintragen (Standard 90 l / 19 l, Fiat Ducato mit großem Tank). Daraus werden Liter im Tank und die Reichweite berechnet; der Durchschnittsverbrauch lernt sich während der Fahrt selbst.

## Versionen

| Teil | Version |
|---|---|
| Firmware `cv-pilot.yaml` | 0.2.14 |
| Gehäuse 0,91" | 2.2 |
| Gehäuse 1,3" | 1.8 |

Die vollständigen Änderungslisten stehen jeweils am Anfang der Dateien.

## Herkunft

CV-Pilot fasst drei frühere ESPHome-Projekte auf einem ESP32 zusammen:
die digitale Libelle *CaLi*, den *Wohnmobil-Kompass* und *Ducato OBD BLE*.

## Lizenz

CV-Pilot steht unter der **GNU General Public License v3.0** (siehe [LICENSE](LICENSE)).
Du darfst Firmware und Gehäuse nutzen, nachbauen, verändern und weitergeben – auch veränderte Versionen
müssen dann wieder unter der GPL-3.0 mit Quelltext veröffentlicht werden.
