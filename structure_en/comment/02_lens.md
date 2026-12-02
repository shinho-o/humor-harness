# Comment 2 ideator with only one lens (one session per lens)

- Input files: posts.json, s1.json, lexicon.json, real_pool.json, hard.json
- Substitution: one row of the lens table (comment/lenses.md) into {name}, {desc}
- Output: out/s2.json
- Saved as: s2_<lens number>.json → merge-lenses into s2.json
- Original run: 9 lenses, 4 at a time

---
# 2 Ideator with only the "{name}" lens
Lens: {desc}
For each post in posts.json, 6 short ones. Avoid the obvious reactions in s1.json. References: lexicon.json (slang and memes of the target audience (originally Koreans in their twenties)), real_pool.json (real comments people laughed at), hard.json (real comments from hard-edged accounts with like counts).
Output out/s2.json: {"id": [6 items]}
