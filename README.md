# WEBCRAFT

Browser-based voxel sandbox game.

## Start

Requires Python 3 (no Python packages required).

\`\`\`bash
python3 server.py
\`\`\`

Open http://localhost:6004. Other devices on the same Wi-Fi can use http://YOUR-MAC-IP:6004.

Three.js is loaded from jsDelivr, so the first load needs an internet connection.

## Controls

- WASD: move
- Mouse: look around (click the game to capture the pointer)
- Left click: mine
- Right click: place selected block
- 1–9: select hotbar slot
- E: inventory and crafting
- B: crafting (near a placed workbench in Survival)
- Creative: Space to fly up, Shift to fly down / move faster
- Survival: Space to jump

## Crafting

Open inventory with E. Drag items between slots, or click two slots to swap them. Recipes:
- 1 log -> 4 planks
- 2 planks -> 4 sticks
- 4 planks -> 1 workbench
- 4 stone -> 4 stone bricks
- 8 leaves -> 1 apple

In Survival, place the workbench block and stand nearby to use B.
