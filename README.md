# WEBCRAFT

WEBCRAFT ist eine selbst gehostete Browser-Blockwelt. Du startest deinen eigenen Server auf deinem Mac/PC/NAS. Es gibt keinen fremden Spielserver, dem du beitreten musst.

## Ordnerstruktur

```text
webcraft/
└── Server/
    ├── start.py
    └── Website/
        └── index.html
```

**Wichtig:** Alles, was zur Website gehört (HTML, CSS, JavaScript, Bilder, Sounds und weitere Assets), liegt in `Server/Website/`. Der Server startet ausschließlich aus diesem Website-Ordner.

## Starten

Python 3 wird benötigt. Zusätzliche Python-Pakete sind nicht erforderlich.

```bash
cd Server
python3 start.py
```

Dann auf dem Host öffnen: http://localhost:6004

Andere Geräte im selben WLAN öffnen die im Terminal angezeigte LAN-Adresse, z. B. `http://192.168.x.x:6004`.

Der Server bindet an `0.0.0.0`, damit Geräte im lokalen Netzwerk darauf zugreifen können. Falls nötig, Python in der Firewall freigeben.

## Website-Abhängigkeiten

Three.js wird aktuell von jsDelivr geladen. Deshalb benötigt der erste Seitenaufruf eine Internetverbindung. Die Spielwebsite selbst wird von deinem eigenen Server ausgeliefert.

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

**Hinweis:** Das ist eine selbst gehostete Einzelspieler-Instanz. Mehrere Geräte können die Website erreichen; gemeinsamer Multiplayer ist derzeit nicht enthalten.
