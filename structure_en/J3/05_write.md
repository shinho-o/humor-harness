# J3 5 first wording (caption slot)

- Input files: photos/ (or posts.json), memo.json (= J3_memo.json), legend.json
- Output: out/s5.json
- Saved as: J3_s5.json
- Post-processing: rule filter: strip period/exclamation mark, BLOCK2, and drop lines with character overlap 0.5 or more against s1's obvious reactions or existing → J3_keep.json

---
# 5 First wording (caption slot)
memo.json has laugh design memos for each photo (frames A and B, meeting point, speaker). Look at the photo (photos/) and for each memo write one meme caption line for the first time. Don't explain the meeting point; show it as what the speaker would say in that moment, or as one line like a one-panel comic.
Caption voice: a meme caption is not a bystander's report. It is a line someone in the photo is saying right now, or one line that shows the scene like a one-panel comic. legend.json holds real classic captions people laughed at [ADAPT: original called them "제목학원 명작", classics from Korean caption-contest communities ("caption academy"). Name your audience's caption tradition.] (different photos; don't copy, take only voice and rhythm): many are spoken lines, dramatized voices like comics, dubbing, period drama, and flat narration [ADAPT: original gave the Korean plain past ending '~했다' ("X did Y.") as the flat narration form. Give your language's equivalent.]. Banned: [ADAPT: original banned the clipped Korean nominal endings '~임' '~함' '~음' '~옴' '~됨' '~중', a terse summary register that reads as AI-written. Replace with your language's equivalent, e.g. for English headline-style fragments like "Cat refusing bath."], forms that explain the joke [ADAPT: original gave '~한 이유' ("the reason why ...") and '~라서 ~함' ("because X, so Y"). Replace with your language's joke-explaining patterns.], AI politeness [ADAPT: original listed Korean polite endings ~습니다·~네요·~군요. Replace with polite or formal patterns that sound AI-written in your language.] (polite speech that is natural as a character's line is fine), ending with a period or exclamation mark. Keep it short, put the funny word or twist at the end.
Intensity: medium (light swearing and roasting allowed). No slurs against groups, no attacks on real individuals, no sexual content about minors.
Output out/s5.json: {"fr_001": [{"line": "caption", "bridge": "..."}], ...} all photos, same number as the memos
