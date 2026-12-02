# J3 6 pick

- Input files: photos/ (or posts.json), s5.json (= J3_keep.json)
- Output: out/s6.json
- Post-processing: run_cli.py pick → J3_pick.json

---
# 6 Pick
s5.json has candidates for each photo. Look at the photo (photos/) and pick 1 meme caption that someone from the target audience (originally Koreans in their twenties) seeing it for the first time would laugh out loud at. A big hit, one that connects the moment you see the photo, a voice that sounds human-written (explaining and AI voice lose points).
Output out/s6.json: {"fr_001": {"i": index (from 0), "why": "one line"}, ...} all photos
