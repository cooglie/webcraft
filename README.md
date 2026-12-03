# WEBCRAFT – selbst hosten

WEBCRAFT ist eine kleine Browser-Blockwelt, die du **auf deinem eigenen Mac, PC oder Server hostest**. Es gibt keinen zentralen WEBCRAFT-Server und du musst keinem fremden Spiel beitreten. Jeder kann eine eigene Instanz starten.

## Schnellstart (ohne Git)

1. Öffne [den ZIP-Download](https://github.com/cooglie/webcraft/archive/refs/heads/main.zip).
2. Entpacke die ZIP-Datei.
3. Starte den Server:
   - **macOS / Linux:** Doppelklick auf `start.command` (macOS ggf. Rechtsklick → Öffnen) oder im Ordner `python3 server.py`.
   - **Windows:** Doppelklick auf `start.bat` oder im Ordner `py server.py`.
4. Öffne auf dem Host-Gerät: http://localhost:6004

## Andere Geräte im eigenen WLAN

Der Server bindet standardmäßig an `0.0.0.0`. Öffne auf einem anderen Gerät im selben Netzwerk:

`http://IP-DES-HOSTS:6004`

Die IP-Adresse wird beim Start im Terminal angezeigt. Falls die Seite nicht erreichbar ist, erlaube Python eingehende Verbindungen in der Firewall.

## Einstellungen

Standard-Port: `6004`. Du kannst Host und Port über Umgebungsvariablen ändern:

```bash
WEBCRAFT_HOST=0.0.0.0 WEBCRAFT_PORT=7000 python3 server.py
```

## Voraussetzungen

- Python 3
- Keine zusätzlichen Python-Pakete
- Beim ersten Laden Internet für Three.js von jsDelivr

## Steuerung

- WASD: bewegen
- Maus: umsehen (ins Spiel klicken)
- Linksklick: abbauen
- Rechtsklick: Block platzieren
- 1–9: Hotbar
- E: Inventar und Crafting
- B: Crafting an der platzierten Werkbank
- Creative: Leertaste hoch, Shift runter / schneller bewegen
- Survival: Leertaste springen

## Crafting

- 1 Holzstamm → 4 Bretter
- 2 Bretter → 4 Stöcke
- 4 Bretter → 1 Werkbank
- 4 Stein → 4 Steinziegel
- 8 Blätter → 1 Apfel

**Hinweis:** Das ist aktuell eine selbst gehostete Einzelspieler-Spielinstanz. Der Zugriff von mehreren Geräten auf dieselbe URL stellt noch keinen gemeinsamen Multiplayer her.
