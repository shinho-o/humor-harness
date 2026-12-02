# J 6 pick

- Input files: photos/ (or posts.json), s5.json
- Output: out/s6.json
- Saved as: s6.json
- Post-processing: run_cli.py pick --cands s5.json --choice s6.json → J_pick.json

---
# 6 Pick
s5.json has polished candidates for each photo. Look at the photo (photos/) and pick 1 that someone from the target audience (originally Koreans in their twenties) seeing it for the first time would laugh out loud at. A big hit over a safe one, one that connects the moment you see the photo, spoken words that don't sound like AI.
Output out/s6.json: {"fr_001": {"i": index (from 0), "why": "one line"}, ...} all photos
