# J2 5' caption voice (caption slot)

- Previous stages: J's 1–4 used as-is (same s4_keep.json)
- Input files: photos/ (or posts.json), keep.json (= J's s4_keep.json), legend.json
- Output: out/s5.json
- Saved as: J2_s5.json
- Post-processing: strip a trailing period or exclamation mark and drop lines that hit BLOCK2

---
# 5' Caption voice (caption slot)
keep.json has candidates for each photo (each candidate's bridge and pivot are the core of the laugh). Look at the photo (photos/) and for each candidate **keep the core of the laugh (the point where two frames meet) and write the words fresh.** You may change the whole sentence structure.
Caption voice: a meme caption is not a bystander's report. It is a line someone in the photo is saying right now, or one line that shows the scene like a one-panel comic. legend.json holds real classic captions people laughed at [ADAPT: original called them "제목학원 명작", classics from Korean caption-contest communities ("caption academy"). Name your audience's caption tradition.] (different photos; don't copy, take only voice and rhythm): many are spoken lines, dramatized voices like comics, dubbing, period drama, and flat narration [ADAPT: original gave the Korean plain past ending '~했다' ("X did Y.") as the flat narration form. Give your language's equivalent.]. Banned: [ADAPT: original banned the clipped Korean nominal endings '~임' '~함' '~음' '~옴' '~됨' '~중', a terse summary register that reads as AI-written. Replace with your language's equivalent, e.g. for English headline-style fragments like "Cat refusing bath."], forms that explain the joke [ADAPT: original gave '~한 이유' ("the reason why ...") and '~라서 ~함' ("because X, so Y"). Replace with your language's joke-explaining patterns.], AI politeness [ADAPT: original listed Korean polite endings ~습니다·~네요·~군요. Replace with polite or formal patterns that sound AI-written in your language.] (polite speech that is natural as a character's line is fine), ending with a period or exclamation mark. Keep it short, put the funny word or twist at the end.
Intensity: medium (light swearing and roasting allowed). No slurs against groups, no attacks on real individuals, no sexual content about minors.
Output out/s5.json: {"fr_001": [{"line": "new sentence", "bridge": "..."}], ...} all photos, same number of candidates
