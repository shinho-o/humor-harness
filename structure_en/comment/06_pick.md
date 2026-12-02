# Comment 6 pick

- Input files: posts.json, cands.json (= keep.json), hard.json
- Output: out/s6.json
- Saved as: pick.json

---
# 6 Pick
For each post in cands.json, the 3 candidates that would get the most likes in this comment section, in order. Criteria: short, lands the instant you read it, doesn't overlap existing comments, no AI voice. If none hits hard, an empty array.
Output out/s6.json: {"id": ["1st","2nd","3rd"]}
