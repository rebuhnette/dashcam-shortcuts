# dashcam-shortcuts

**Deutsch** · [English](#english)

iPhone-Kurzbefehle, um eine WLAN-Dashcam ohne Hersteller-App zu steuern: Status abfragen, Live-Bild ansehen, Clips laden, Einstellungen ändern. Die Kurzbefehle sprechen direkt mit der Kamera in ihrem eigenen WLAN. Es gibt keine Cloud, kein Konto und keine Telemetrie.

Entwickelt und getestet mit einer **CIEVIE 4K Dashcam vorne/hinten**, die sich als **D100** meldet und sonst mit der App **GKU GO** läuft. Andere Kameras mit derselben Schnittstelle (Kamera-Adresse `192.168.0.1`, Befehle unter `/app/`) funktionieren wahrscheinlich auch.

## Kurzbefehle

| Kurzbefehl | Funktion |
|---|---|
| [Dashcam Status](https://github.com/rebuhnette/dashcam-shortcuts/raw/main/shortcuts/Dashcam%20Status.shortcut) | Modell, Firmware und Belegung der SD-Karte |
| [Dashcam Live vorne](https://github.com/rebuhnette/dashcam-shortcuts/raw/main/shortcuts/Dashcam%20Live%20vorne.shortcut) | Live-Bild der Frontkamera in VLC (720p) |
| [Dashcam Live hinten](https://github.com/rebuhnette/dashcam-shortcuts/raw/main/shortcuts/Dashcam%20Live%20hinten.shortcut) | Live-Bild der Heckkamera in VLC (720p) |
| [Dashcam Clips laden](https://github.com/rebuhnette/dashcam-shortcuts/raw/main/shortcuts/Dashcam%20Clips%20laden.shortcut) | Ordner wählen (event, loop, emr), Clips auswählen und in iCloud Drive › Kurzbefehle › Dashcam speichern |
| [Dashcam Einstellungen](https://github.com/rebuhnette/dashcam-shortcuts/raw/main/shortcuts/Dashcam%20Einstellungen.shortcut) | Auflösung, Clip-Länge, Mikrofon, G-Sensor, Lautstärke u. a. ändern, mit Bestätigung ✓/✗ |
| [Dashcam Uhrzeit setzen](https://github.com/rebuhnette/dashcam-shortcuts/raw/main/shortcuts/Dashcam%20Uhrzeit%20setzen.shortcut) | Datum und Uhrzeit vom iPhone übernehmen |
| [Dashcam Befehl](https://github.com/rebuhnette/dashcam-shortcuts/raw/main/shortcuts/Dashcam%20Befehl.shortcut) | Beliebigen `/app/`-Befehl senden und die Antwort anzeigen (zum Erkunden) |

## Einrichtung

1. Auf dem iPhone einen Kurzbefehl aus der Tabelle antippen. Safari lädt die Datei herunter; in **Dateien › Downloads** öffnen und **Kurzbefehl hinzufügen** wählen.
2. Für das Live-Bild die kostenlose App [VLC](https://apps.apple.com/app/vlc-media-player/id650377962) installieren. Bleibt das Bild schwarz: in VLC unter **Einstellungen** „RTSP über TCP“ aktivieren.
3. Dashcam einschalten und das iPhone unter **Einstellungen › WLAN** mit dem WLAN der Kamera verbinden. Der Hinweis „Kein Internet“ ist normal.
4. Einen Kurzbefehl starten und beim ersten Mal den Zugriff auf das lokale Netzwerk erlauben.

## Kamera-Schnittstelle

Alle Befehle sind einfache HTTP-GET-Anfragen an `http://192.168.0.1/app/…`; die Antwort ist JSON mit `result` (0 = OK, -1 = Fehler) und `info`.

| Befehl | Zweck |
|---|---|
| `getproductinfo`, `getdeviceattr` | Modell, Firmware |
| `getsdinfo` | SD-Karte frei/gesamt in MiB |
| `getfilelist?folder=event&start=0&end=99` | Dateiliste (Ordner `loop`, `event`, `emr`) |
| `getparamitems?param=all` | alle Einstellungen mit erlaubten Werten |
| `getparamvalue?param=all` | aktuelle Werte |
| `setting?param=enter` / `setting?param=exit` | Einstellungsmodus öffnen/schließen |
| `setparamvalue?param=<name>&value=<index>` | Einstellung setzen |
| `setsystime?date=YYYYMMDDhhmmss` | Uhrzeit setzen |

Dateien liegen unter `http://192.168.0.1/sd//…` (Pfad aus der Dateiliste), das Live-Bild unter `rtsp://192.168.0.1:554/livestream/12` (vorne) und `/livestream/13` (hinten).

## Selbst bauen

`src/` enthält die unsignierten Kurzbefehle, `generate.py` erzeugt sie neu (`python3 generate.py`). iPhone und Mac importieren nur signierte Kurzbefehle; `signieren.command` signiert auf einem Mac alle Dateien aus `src/` nach `shortcuts/` (Befehl `shortcuts sign`, iCloud-Anmeldung nötig, keine Admin-Rechte).

## Hinweise

- Während Clips geladen oder Einstellungen geändert werden, kann die Kamera die Aufnahme kurz unterbrechen. Danach auf dem Kamera-Display prüfen, ob sie wieder aufnimmt.
- Große 4K-Clips brauchen Zeit; das iPhone beim Laden entsperrt lassen.
- Die Signatur der Dateien in `shortcuts/` läuft im Januar 2028 ab. Bereits installierte Kurzbefehle sind davon nicht betroffen. Falls ein Import danach fehlschlägt, mit `signieren.command` neu signieren.
- Die Befehle stammen aus eigenen Tests und dem Projekt [GKUview](https://github.com/pukikiko/GKUview). Kein Bezug zu CIEVIE oder GKU; Nutzung auf eigene Verantwortung.

---

## English

iPhone shortcuts to control a Wi-Fi dash cam without the vendor app: check status, watch the live view, download clips, change settings. The shortcuts talk directly to the camera on its own Wi-Fi network. No cloud, no account, no telemetry.

Built and tested with a **CIEVIE 4K front/rear dash cam** that reports itself as **D100** and normally uses the **GKU GO** app. Other cameras with the same interface (camera address `192.168.0.1`, commands under `/app/`) will probably work too.

### Shortcuts

The shortcut names and prompts are in German.

| Shortcut | What it does |
|---|---|
| [Dashcam Status](https://github.com/rebuhnette/dashcam-shortcuts/raw/main/shortcuts/Dashcam%20Status.shortcut) | Model, firmware and SD card usage |
| [Dashcam Live vorne](https://github.com/rebuhnette/dashcam-shortcuts/raw/main/shortcuts/Dashcam%20Live%20vorne.shortcut) | Front camera live view in VLC (720p) |
| [Dashcam Live hinten](https://github.com/rebuhnette/dashcam-shortcuts/raw/main/shortcuts/Dashcam%20Live%20hinten.shortcut) | Rear camera live view in VLC (720p) |
| [Dashcam Clips laden](https://github.com/rebuhnette/dashcam-shortcuts/raw/main/shortcuts/Dashcam%20Clips%20laden.shortcut) | Pick a folder (event, loop, emr), select clips and save them to iCloud Drive › Shortcuts › Dashcam |
| [Dashcam Einstellungen](https://github.com/rebuhnette/dashcam-shortcuts/raw/main/shortcuts/Dashcam%20Einstellungen.shortcut) | Change resolution, clip length, microphone, G-sensor, volume and more, with ✓/✗ confirmation |
| [Dashcam Uhrzeit setzen](https://github.com/rebuhnette/dashcam-shortcuts/raw/main/shortcuts/Dashcam%20Uhrzeit%20setzen.shortcut) | Copy date and time from the iPhone |
| [Dashcam Befehl](https://github.com/rebuhnette/dashcam-shortcuts/raw/main/shortcuts/Dashcam%20Befehl.shortcut) | Send any `/app/` command and show the reply (for exploring) |

### Setup

1. On the iPhone, tap a shortcut in the table. Safari downloads the file; open it in **Files › Downloads** and choose **Add Shortcut**.
2. For the live view, install the free [VLC](https://apps.apple.com/app/vlc-media-player/id650377962) app. If the picture stays black, enable “RTSP over TCP” in VLC’s **Settings**.
3. Turn on the dash cam and join its Wi-Fi under **Settings › Wi-Fi**. “No Internet Connection” is expected.
4. Run a shortcut and allow local network access the first time.

### Camera interface

All commands are plain HTTP GET requests to `http://192.168.0.1/app/…`; the reply is JSON with `result` (0 = OK, -1 = error) and `info`.

| Command | Purpose |
|---|---|
| `getproductinfo`, `getdeviceattr` | Model, firmware |
| `getsdinfo` | SD card free/total in MiB |
| `getfilelist?folder=event&start=0&end=99` | File list (folders `loop`, `event`, `emr`) |
| `getparamitems?param=all` | All settings with allowed values |
| `getparamvalue?param=all` | Current values |
| `setting?param=enter` / `setting?param=exit` | Enter/leave settings mode |
| `setparamvalue?param=<name>&value=<index>` | Change a setting |
| `setsystime?date=YYYYMMDDhhmmss` | Set the clock |

Files are served under `http://192.168.0.1/sd//…` (path from the file list); the live view is at `rtsp://192.168.0.1:554/livestream/12` (front) and `/livestream/13` (rear).

### Build it yourself

`src/` holds the unsigned shortcuts, `generate.py` rebuilds them (`python3 generate.py`). iPhone and Mac only import signed shortcuts; on a Mac, `signieren.command` signs everything from `src/` into `shortcuts/` (uses `shortcuts sign`, needs iCloud sign-in, no admin rights).

### Notes

- While clips are downloaded or settings change, the camera may pause recording briefly. Check the camera display afterwards to make sure it is recording again.
- Large 4K clips take time; keep the iPhone unlocked while downloading.
- The signatures of the files in `shortcuts/` expire in January 2028. Shortcuts that are already installed are not affected. If an import fails after that, re-sign them with `signieren.command`.
- Commands come from my own tests and the [GKUview](https://github.com/pukikiko/GKUview) project. Not affiliated with CIEVIE or GKU; use at your own risk.

---

Lizenz / License: [MIT](LICENSE)
