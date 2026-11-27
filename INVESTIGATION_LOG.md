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
