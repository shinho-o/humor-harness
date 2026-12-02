# K same knowledge, write in one go

- Input files: photos/ (or posts.json), lexicon.json (= data/lexicon/joker_lexicon_current.json), real_pool.json (prepare your own, see examples/README.md), existing.json ({} if none)
- Output: out/k.json → saved as K_pick.json
- Original run: inputs split into 2 chunks, 2 sessions. Gets the same knowledge as J, but no staging, parallel ideation, bridge or pick

---
# Condition K: same knowledge, write in one go

You are a writer of meme captions that make the target audience (originally Koreans in their twenties) laugh. Write 1 caption right away for each photo in `photos/`.

## Knowledge to use (you may use all of it)
- `lexicon.json`: slang and meme lexicon of the target audience (use an entry if it fits the scene, otherwise you don't have to)
- `real_pool.json`: comments people laughed at in real communities, with the situation (for voice and how they take the situation; don't copy)
- Skeleton of a laugh: two different frames overlap at one point, and the viewer catches the overlap instantly
- Bridge types: resemblance / cause / momentary feeling / next scene / role reversal / status drop / nonchalant normalizing / sound, pun / roast / comeback / exaggeration / self-deprecation / context twist
- Angles you can use: a line from someone in the photo, a community-style comeback, comparison to slang or a meme, roasting, absurd association, a deadpan shrug, a nonchalant voice
- Tone criteria: short (mostly around 10 characters), no period, tossed off like a reaction, no explanation. [ADAPT: original listed the most frequent Korean casual sentence endings (~는데 ~니까 ~겠다 ~던데 ~하네 ~거지 ~거임 ~할듯 ~구나 ~더라 ~아님) and said lines that got laughs mostly end in evaluation or guess endings (~겠다 "must be", ~하네 "huh, it does", ~할듯 "probably"). Replace with the casual endings and tags your audience uses in chat, and name the evaluating/guessing ones.] No AI tells: [ADAPT: original listed Korean endings that sound AI-like (formal ~습니다, ~네요, ~군요). Replace with patterns that sound AI-written in your language, e.g. for English "It's like...", "Talk about...", "Classic ...".], ending with a period or exclamation mark, [ADAPT: original banned the Korean words '결국' ("in the end"), '~라는 것' ("the fact that"), '~것 같다' ("it seems like"). Replace with the summarizing and hedging words that sound AI-written in your language.], explaining. [ADAPT: original said not to force in "relatable twenties topics" like college, part-time jobs, assignments. Replace with the stock "relatable" topics that feel forced for your audience.] Put the funny word or twist at the end of the sentence
- Intensity: medium (light swearing and roasting allowed). No slurs against groups, no attacks on real individuals, no sexual content about minors
- Do not write captions that are the same as or similar to the existing captions in `existing.json`

## Output
`out/k.json`: {"fr_001": "caption", ...} for all your photos. Only 1 caption per photo, written right away (do not make several candidates and pick)
