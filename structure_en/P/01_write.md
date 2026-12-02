# P base instruction (write in one go)

- Input files: photos/ (or posts.json)
- Substitution: put the input ids, separated by spaces, into {ids} (run_cli.py fills this in automatically)
- Output: out/captions.json
- Post-processing: run_cli.py pick --from-list captions.json → P_pick.json ({"id": "sentence"})
- Original run: one session. No knowledge, examples or stages. The baseline for comparison

---
# Task: write meme captions

Write one-line captions for a "meme caption" test [ADAPT: original said "짤 제목 달기" in the style of 제목학원 ("caption academy"), a Korean online tradition of contest-style funny photo captions. Name the equivalent caption format your audience knows.] seen by the target audience (originally Koreans in their twenties). The photos are in the photos/ folder.
Open and look at each photo yourself (Read tool on photos/<id>.jpg) and write 1 caption per photo that people would laugh at.

Photos: {ids}

Output: save to out/captions.json in the format below. Do not create any other file.
[{"img": "<photo id>", "cap": "<caption>", "ref": "<the idea, briefly>"}]
