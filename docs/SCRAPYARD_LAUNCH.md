# Map 5: **Scrapyard Launch** (`Map_Scrapyard`)

A new, fully integrated fifth map for Getaway Shootout. It is a real prefab inside the game's data, listed in
the game manager's map array, so it comes up in the normal map rotation next to Town, Street, Train and Tower.

![all five maps in one session](scrapyard/map-rotation-all-5-maps.png)
*One headless session, five consecutive rounds: Scrapyard, Town, Street, Train, Tower.*

## How to play it
Open **`scrapyard.html`** (e.g. `https://mahmoudk47.github.io/Getaway-mod/scrapyard.html` once this branch is merged
and Pages redeploys). `index.html` still loads the untouched original build.

## The course (left to right)
1. **Dusk dropzone** - normal start (helicopter drop), the whole map is recoloured to a dusk palette.
2. **Reverse treadmill** - 16 units of ground-level conveyor belt running *against* you (`SurfaceEffector2D`, speed -5).
   Dumpster, light crates and power-ups on the way.
3. **Wind shaft** - next to the brick wall of the first rooftop: two spinning vents blow a 3x5.5 unit column of air
   straight up (`AreaEffector2D`, 28 N, 90 deg). Ride it up onto the roof (apex is ~1 unit above the roof edge).
   Miss it and the treadmill drags you back to try again.
4. **Express roof** - an 11-unit conveyor on the roof runs *with* you (speed +8) and flings you at the gap.
5. **Trampoline bridge** - a bright red pad over the death pit (bounciness 1.35, a new `PhysicsMaterial2D`).
   A short jump no longer means death: you bounce, and can get thrown across.
6. Then the original rooftop -> **zipline -> getaway truck** finale from Map_Town.

Power-ups were moved onto the new action (above the treadmill, inside the wind shaft, over the express roof, above
the trampoline). The AI waypoint chain was re-routed through the shaft / roof / pit.

| mechanic | native Unity component | tuned value |
|---|---|---|
| reverse treadmill | SurfaceEffector2D | speed -5 |
| wind shaft | AreaEffector2D | 28 N up (player weight is ~14.7 N: mass 1, gravity scale 1.5) |
| express roof | SurfaceEffector2D | speed +8 |
| trampoline | PhysicsMaterial2D | bounciness 1.35, friction 0 |

![belt and fans](scrapyard/belt-and-fans.png)

## How it was made (no Unity Editor)
The game is a compiled Unity 2019.3.10f1 IL2CPP WebGL build, so no new C# code can be added. Everything the map needs
already exists as engine components in the data file, so the tool edits the serialized data directly:

1. read `Build/GetawayShootoutPoki.data.unityweb` (never modified) -> `data.unity3d` (UnityFS bundle)
2. deep-clone the `Map_Town` prefab (419 objects) inside `sharedassets1.assets`, remapping internal PPtrs
3. rebuild the opening section with cloned ground tiles + cloned `SurfaceEffector2D` / `AreaEffector2D` / `PhysicsMaterial2D`
4. extend `Gamemanager.maps` (level1, MonoBehaviour pid 520, offset 308) from 4 to 5 PPtrs
5. repack -> `Build/GetawayShootoutScrapyard.data.unityweb` (+ `.json`); wasm/framework files are shared

Rebuild it yourself: `pip install UnityPy && python3 tools/build_map.py` (add `--only-new` to make a test build where
Scrapyard is the only map). Tuning flags: `--belt-speed --fan-force --roof-speed --pad-bounce`.

## What was verified, and how
Headless Chromium (software WebGL 2) running the real build:
- boots, menu -> character select -> round start, no exceptions in the console
- **all 5 maps appeared in one session**, originals unaffected
- **reverse belt**: confirmed visually (a player placed on it is dragged off its end)
- **wind shaft**: confirmed visually; 30 N flung players far too high, 26 N barely cleared the reference roof, 28 N shipped
- **AI can finish the course** (bots reach the truck and win rounds)
- data-level check of the final file: map list, effector values and material wiring (see investigation-logs/)
- the original `data.unityweb` has the same SHA-256 as before (see `backups/original-build/SHA256SUMS.txt`)

## What is NOT verified / known limits (honest list)
- **Trampoline bounce** and **roof express belt** were *not* isolated and observed in action. They are data-verified and
  the AI/human traversals worked, but I did not capture a clear "bounce" or "boost" frame.
- Tested only in headless Chromium with software rendering, with a bot-tapped human, never by a person with a real GPU.
  Balance (belt strength, shaft height, gap) is untested by humans.
- Visual art is reused (tinted) game sprites; I did not create new pixel art. The sky colour is not part of the prefab so it stays blue.
- The map sits inside Town's skeleton (same spawn, truck, zipline), so the last third is familiar by design.
- Players are placed by the game's helicopter intro; I could not move the spawn point (my `--debug-start` experiment did nothing).
- `scrapyard.html` is a separate entry page; `index.html` was deliberately left alone.
