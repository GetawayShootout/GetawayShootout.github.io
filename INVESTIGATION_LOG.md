# Getaway Shootout — Investigation Commands and Findings

Repository: https://github.com/Mahmoudk47/Getaway-mod  
Branch: `add-playable-maps`  
Game URL: https://mahmoudk47.github.io/Getaway-mod/

> **Accuracy note:** This file records the findings preserved from the earlier investigation and provides commands to reproduce/check them. The exact terminal transcript from the earlier Codespaces sessions (every command typed and its raw stdout/stderr) was not retained in the conversation or repository, so it cannot honestly be reconstructed. Commands below are marked as **recovery/reproduction commands**, not claimed to be the original commands that were run. Outputs below are known findings, not fabricated verbatim terminal captures.

## 1. Findings preserved from the investigation

- The repository is a compiled Unity WebGL game build, not a normal editable Unity project.
- Build information identified: Unity **2019.3.10f1**, **IL2CPP**, **WebGL**.
- The usual Unity source-project directories/files were not present in the inspected repository:
  - `Assets/`
  - `ProjectSettings/`
  - original editable `.unity` scenes
  - original C# source scripts
- A UnityFS bundle was extracted/inspected from the compressed WebGL `.data.unityweb` game data.
- The inspected bundle contained approximately **5,252 objects**.
- Existing environment/map names identified in the data:
  - `Map_Tower`
  - `Map_Train`
  - `Map_Town`
  - `Map_Street`
- Metadata strings suggested map-related and game-manager systems.
- MonoBehaviour type-tree information was stripped, making direct reconstruction/editing of original scene behaviours harder.
- These findings do **not** prove that an extracted map can be safely edited and reinserted into the original game. That must be tested.

## 2. Git and repository history

The branch `add-playable-maps` already existed during the earlier work.

Known commits related to the separate HTML prototype:
- `63e538d118e69c045065c543cf3283771576a766`
- `202d905ce65a048ede815be351c1e19828bca079`
- `26445ef5fa725008c613f2fd6938dfb6b95184b9`

The prototype file was `rooftop-prototype.html`. Its latest previously recorded blob SHA was `1587df8b0619c218f1551b0f1993ea493d157b0c`.

This HTML prototype is separate from the original Unity game and is **not** an integrated Unity map.

## 3. Recovery commands — run in GitHub Codespaces

Run these from the repository root to capture the current state. Save the actual output if you want a verbatim transcript.

### Confirm branch and working tree

```bash
pwd
git status --short --branch
git branch --show-current
git log --oneline --decorate -15
```

### Inventory repository files

```bash
find . -maxdepth 3 -type f -not -path './.git/*' | sort | head -300
```

### Find Unity/WebGL build files

```bash
find . -type f \( -iname '*.data.unityweb' -o -iname '*.wasm' -o -iname '*.framework.js' -o -iname '*.loader.js' -o -iname '*.js' -o -iname '*.unity3d' -o -iname '*.bundle' \) -not -path './.git/*' -print
```

### Check whether Unity source-project files exist

```bash
find . -type d \( -name Assets -o -name ProjectSettings \) -not -path './.git/*' -print
find . -type f \( -iname '*.unity' -o -iname '*.cs' -o -iname '*.prefab' -o -iname '*.asset' \) -not -path './.git/*' -print | head -300
```

### Identify file types and sizes

```bash
find . -type f -not -path './.git/*' -print0 | xargs -0 file | head -300
du -ah . --exclude=.git | sort -h | tail -40
```

### Search text metadata for map and Unity identifiers

```bash
grep -RInaE 'Map_Tower|Map_Train|Map_Town|Map_Street|UnityFS|UnityWeb|GameManager' . --exclude-dir=.git 2>/dev/null | head -300
```

Note: compressed or binary Unity data may not be searchable with ordinary `grep`. A lack of matches does not mean the strings/assets are absent.

## 4. Known investigation output summary

The earlier inspection yielded these results (summarized, not a verbatim terminal transcript):

```text
Unity build:       2019.3.10f1
Scripting backend: IL2CPP
Target platform:   WebGL
UnityFS objects:   approximately 5,252
Map identifiers:   Map_Tower
                   Map_Train
                   Map_Town
                   Map_Street
Source project:    Assets/ and ProjectSettings/ were not found
                   in the inspected repository
Behaviour data:    MonoBehaviour type-tree information stripped
```

## 5. Important constraints for the next investigation

1. Do not overwrite or delete original WebGL build files. Make backups before experiments.
2. Do not assume the HTML prototype is part of the Unity game.
3. Determine which exact file contains the UnityFS data and preserve its original copy.
4. Identify the extraction tool and exact version before attempting another extraction.
5. Record every command and its complete output from this point forward, including errors and tool versions.
6. Keep a reproducible log. For example:

```bash
mkdir -p investigation-logs
script -q -a investigation-logs/codespaces-session.txt
```

When finished recording, type `exit` to close the recording shell. Check that the log does not contain secrets, tokens, or private environment values before committing it.

## 6. What remains unknown

The preserved notes do not contain:
- the exact original terminal command sequence;
- raw stdout/stderr from those earlier commands;
- exact temporary extraction directory and filenames;
- exact extraction utility name/version and arguments;
- a verbatim dump of all 5,252 object records;
- proof that a modified UnityFS bundle can be rebuilt and loaded by this game.

Claude should recover any remaining details from the Codespaces workspace, shell history (if it still exists), installed tools, and repository files. If the shell history is unavailable, state that clearly rather than inventing a transcript.

---

# Session 2 - Claude's technical investigation and the new map (Map_Scrapyard)

Everything below was done by Claude in **its own sandbox** on a fresh clone of `add-playable-maps` (HEAD `7c2ccaa`),
not in the user's Codespace, so the Codespace shell history was not available. Commands that were run through the
logging helper are recorded verbatim with their full output in
`investigation-logs/claude-session-2026-11-27.md` (sandbox clock; one oversized `BuildSettings` dump was replaced by a
marked placeholder). Some runs were made through helper scripts (`tools/analysis/try.sh`, `play.py`) and a few quick
checks were typed directly; those are described here instead of transcribed. This is not a complete terminal transcript.

## 1. Verified against the repository
- Branch `add-playable-maps` = `main` (`904f445`) + 6 prototype commits + the investigation-log commit (`7c2ccaa`).
- No `Assets/`, `ProjectSettings/`, `.unity`, `.cs` or `.prefab` files: only the compiled `Build/` folder.
- Original build files were backed up with checksums (`backups/original-build/SHA256SUMS.txt`). `GetawayShootoutPoki.data.unityweb`
  = `1045b72d996bc01f8e40b8ff70cf45e51f037287af31e6c97aa72e2c0d95b6d7`, unchanged after all experiments.

## 2. Corrections / additions to the earlier findings
| earlier note | verified result |
|---|---|
| ".data.unityweb is compressed" | **Not compressed.** Magic bytes are `UnityWebData1.0`; the wasm is a raw module. Only `data.unity3d` inside is a (LZ4-style) UnityFS bundle. |
| 9 container entries | confirmed: unity_default_resources, machine.config, global-metadata.dat, boot.config, data.unity3d, resources.resource, sharedassets0/1/2.resource |
| ~5,252 objects | confirmed (UnityPy 1.25.4). It is a **2D** game (SpriteRenderer, BoxCollider2D, Rigidbody2D, effectors) |
| "MonoBehaviour type-tree info stripped" | confirmed, but class names come from `MonoScript`, and **field names** come from `global-metadata.dat` (metadata v24, typedef stride 92 B, field stride 12 B) |
| scenes unknown | `Menu` (level0), `Game` (level1), `Character Unlock` (level2) |
| `Map_Tower/Train/Town/Street` | prefab roots in `sharedassets1.assets` (GameObject ids 434 / 326 / 343 / 813); `Map_Tower` is additionally embedded in the Menu scene as backdrop |

## 3. How maps are loaded (new finding)
`Gamemanager` (MonoBehaviour pid 520 in level1, 460 bytes of field data) holds `Map[] maps` at byte offset 308:
`int count (=4)` followed by 4 x PPtr `{int fileID=3, int64 pathID}` -> Town, Street, Train, Tower.
Growing that array to 5 and adding a prefab is enough: the game rotated through all five maps in a test session
(Scrapyard, Town, Street, Train, Tower). The game's string literals contain no map names, so naming is free.
Other findings: map prefab scripts are `StartPlayers`, `WaypointManager`/`Waypoint` (AI chain + progress bar),
`PowerUpBox`, `Paralax` (backgrounds on layers 9/10 for the two split-screen cameras), `TransportationObj`, `Zipline`, `Elevator`.
Tags: 20001 = death trigger, 20002 = power-up, 20003 = zipline. Player = one `Rigidbody2D` (mass 1, gravity scale 1.5).

## 4. Technical pitfalls found (useful if you extend this)
- A cloned `ObjectReader` re-reads the **original** bytes on `.read()`; give each clone its own reader (see `Mod.set_data`).
  This caused a "clone destroyed during creation" crash in my first rename experiment (diagnosed by controlled A/B builds).
- Typetree round-trip was verified byte-identical for GameObject, Transform, SpriteRenderer, BoxCollider2D,
  SurfaceEffector2D, AreaEffector2D, Rigidbody2D, PhysicsMaterial2D, so editing those via typetree is safe.
- `MonoBehaviour` data can only be copied as raw bytes (PPtr remap by scan), never re-typed.
- The `--debug-start` experiment (moving StartSpot/Mid) did **not** move the spawn point.

## 5. Result
`tools/build_map.py` -> `Build/GetawayShootoutScrapyard.data.unityweb` (+ `.json`), played via `scrapyard.html`.
Design, mechanics, tuning values and the verified / not-verified list are in `docs/SCRAPYARD_LAUNCH.md`.
Not verified: visible trampoline bounce and roof-belt boost in isolation; any human play-test on a real GPU.

## 6. Reproduce
```bash
pip install UnityPy
python3 tools/build_map.py               # 5-map build
python3 tools/build_map.py --only-new    # test build: Scrapyard is the only map
python3 -m http.server 8000              # then open /scrapyard.html
```
