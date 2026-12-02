# J 5 polish

- Input files: photos/ (or posts.json), keep.json (= s4_keep.json), real_pool.json
- Output: out/s5.json
- Saved as: s5.json
- Post-processing: strip a trailing period or exclamation mark and drop lines that hit BLOCK in filters.md (run_cli.py filter --block BLOCK)

---
# 5 Polish
keep.json has candidates for each photo. Look at the photo (photos/) and polish each candidate: funny word or twist at the very end of the sentence, cut the filler, as short as possible (around 25 characters), the spoken words of someone in the photo (or a bystander's comeback). Do not change the meaning or the bridge. For voice, use the real human comments people laughed at in real_pool.json (their feel only; don't copy) and the criteria below.
Tone criteria (stats from real conversations of the target audience (originally Koreans in their twenties)): short (mostly around 10 characters), no period, tossed off like a reaction, no explanation. [ADAPT: original listed the most frequent Korean casual sentence endings (~는데 ~니까 ~겠다 ~던데 ~하네 ~거지 ~거임 ~할듯 ~구나 ~더라 ~아님) and said lines that got laughs mostly end in evaluation or guess endings (~겠다 "must be", ~하네 "huh, it does", ~할듯 "probably"). Replace with the casual endings and tags your audience uses in chat, and name the evaluating/guessing ones.] No AI tells: [ADAPT: original listed Korean endings that sound AI-like (formal ~습니다, ~네요, ~군요). Replace with patterns that sound AI-written in your language, e.g. for English "It's like...", "Talk about...", "Classic ...".], ending with a period or exclamation mark, [ADAPT: original banned the Korean words '결국' ("in the end"), '~라는 것' ("the fact that"), '~것 같다' ("it seems like"). Replace with the summarizing and hedging words that sound AI-written in your language.], explaining. [ADAPT: original said not to force in "relatable twenties topics" like college, part-time jobs, assignments (it reads like an older man trying too hard). Replace with the stock "relatable" topics that feel forced for your audience.] Intensity: medium (light swearing and roasting allowed). No slurs against groups, no attacks on real individuals, no sexual content about minors.
Output out/s5.json: {"fr_001": [{"line": "polished sentence", "bridge": "..."}], ...} all photos
