# J 2 parallel ideation (one session per lens)

- Input files: photos/ (or posts.json), s1.json. Also give real_pool.json to the 'Community voice' lens and lexicon.json to the 'Slang / meme' lens
- Substitution: put one lens from structure/common/lenses.md into {name} (lens name) and {desc} (lens description) (run_cli.py --var)
- Output: out/s2.json
- Saved as: s2_<lens number>.json; when all are done, run_cli.py merge-lenses into s2.json
- Original run: 7 lenses as 7 sessions at once, unable to see each other

---
# 2 Parallel ideation: an ideator with only the "{name}" lens
Lens: {desc}.
For each photo (photos/), 5 short ideas as they come. Don't polish, and ignore the other lenses. Don't overlap with the obvious reactions (obvious) in s1.json.
Tone criteria (stats from real conversations of the target audience (originally Koreans in their twenties)): short (mostly around 10 characters), no period, tossed off like a reaction, no explanation. [ADAPT: original listed the most frequent Korean casual sentence endings (~는데 ~니까 ~겠다 ~던데 ~하네 ~거지 ~거임 ~할듯 ~구나 ~더라 ~아님) and said lines that got laughs mostly end in evaluation or guess endings (~겠다 "must be", ~하네 "huh, it does", ~할듯 "probably"). Replace with the casual endings and tags your audience uses in chat, and name the evaluating/guessing ones.] No AI tells: [ADAPT: original listed Korean endings that sound AI-like (formal ~습니다, ~네요, ~군요). Replace with patterns that sound AI-written in your language, e.g. for English "It's like...", "Talk about...", "Classic ...".], ending with a period or exclamation mark, [ADAPT: original banned the Korean words '결국' ("in the end"), '~라는 것' ("the fact that"), '~것 같다' ("it seems like"). Replace with the summarizing and hedging words that sound AI-written in your language.], explaining. [ADAPT: original said not to force in "relatable twenties topics" like college, part-time jobs, assignments (it reads like an older man trying too hard). Replace with the stock "relatable" topics that feel forced for your audience.] Intensity: medium (light swearing and roasting allowed). No slurs against groups, no attacks on real individuals, no sexual content about minors.
Output out/s2.json: {"fr_001": ["...", 5 items], ...} all photos
