# Passes (idea stage)

Story idea: the same passes in Israel were held by forts and cities in every era. Pitch in the project files (`passes/pitch.md`).

3D look test, 8 Dec 2026:
1. SRTM tiles N31-N33, E034-E035 (download as in `src/streams/README.md`).
2. `python3 -I dem.py <tiles> <work>` writes `dem.bin`, `dem.json`, `tex.png`.
3. Copy `draft3d.html`, `sites.json` and three.js r128 `three.min.js` into the work folder.
4. `NODE_PATH=$(npm root -g) node shot.js <work> <out>` renders the views.

`sites.json` positions are typed from memory for the look test. Not sourced yet. No roads are drawn: there is no road data yet.
