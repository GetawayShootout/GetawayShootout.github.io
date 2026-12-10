Scripts used during the investigation, copied **as they were run** in Claude's sandbox.
They contain hard-coded paths such as `/home/claude/work/...` and are kept for transparency and
as a starting point, not as polished tools. The supported tool is `../build_map.py`.

- `unpack_data.py`  - splits the `UnityWebData1.0` container (the `.data.unityweb` file) into its 9 files
- `meta.py`         - parses `global-metadata.dat` (IL2CPP v24) -> class/field names (e.g. `python3 meta.py Waypoint`)
- `scripts2.py`, `mbscan.py` - decode raw MonoBehaviour headers / scan raw field bytes for PPtrs
- `prefab_dump.py`, `catalog.py` - dump the four `Map_*` prefab hierarchies / build a catalog of sprites+colliders
- `play.py`, `try.sh`, `mksite.sh` - headless-Chromium (Playwright) harness that boots the WebGL build, clicks through the menu and screenshots
