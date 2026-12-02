> English translation of structure/. This is not the condition that was tested: the original runs used the Korean prompts. Lines marked [ADAPT: ...] were Korean-specific and must be rewritten for your language and audience before a run. Record any run with these prompts as a different condition in runs/<run>/NOTES.md.

# structure/: humor structure prompts

One file per condition and per stage. The strings were taken as-is from the original project's Python code (`joker_pipeline.py`, `joker_J2.py`, `joker_J3.py`, `comment_pipeline.py`) and the condition prompts (P, K). Nothing is tied to a specific model. Any agent that can read `TASK.md` in an empty folder and write JSON to `out/` can run them.

## File shape

```
# Stage name
- Input files: files to put in the temporary folder
- Output: out/xxx.json
- Saved as: name kept in the runs/ folder
- Post-processing: rule filter or merging the pick
---
(everything from here to the end is the TASK.md text given to the agent)
```

`run/run_cli.py stage` writes only the part below `---` as `TASK.md`. The Korean prompt text was kept exactly as it was at run time, which is why it mixes in clipped Korean endings such as "~함" and "~음". It is a record of the instructions given to the model; changing it makes a different condition from the original run. This English version smooths those into plain imperative English.

## Five conditions and the comment structure

| Condition | What it gets | Stages | Prompts |
|---|---|---|---|
| P | No knowledge, just "write a funny caption" | Write in one go | `P/01_write.md` |
| K | The same knowledge as J (slang/meme lexicon, real funny comment examples, tone criteria, bridge types, lens descriptions) all at once | Write in one go | `K/01_write.md` |
| J | The same knowledge split into stages | 1 obvious reactions → 2 seven lenses in parallel → 3 bridge → 4 filter out the obvious (rule) → 5 polish → filter → 6 pick | `J/01`–`06` |
| J2 | Reuses J's 1–4 and replaces only the tone stage: caption voice (character lines, dramatized voice), human-written classic captions as examples, nominal endings blocked | 5' caption voice → BLOCK2 → 6 | `J2/05`, `J2/06` |
| J3 | Separates thinking from wording: adds a register switch lens, bridges are memos with no sentences, wording is written only at the end | 1, 2 + register lens → 3 memo bridge → 5 first wording → rule filter → 6 | `J/01`, `J/02`, `J3/02b`–`06` |
| Comment | J3's layout moved to the comment slot. 9 lenses, comment voice, spicy intensity | 1 → 2 → 3 memo → 5 → filter → 6 (top 3) | `comment/01`–`06` |

Shared material is in `common/`: the lens list (`lenses.md`), the original tone criteria (`tone.md`), the rule filters (`filters.md`).

```mermaid
flowchart LR
  A[1 obvious reactions] --> B[2 lenses 7-9<br/>isolated, in parallel]
  B --> C[3 bridge<br/>J: sentence / J3: memo]
  C --> D[4 overlap filter]
  D --> E[5 tone layer<br/>J: polish / J2: caption voice / J3: first wording]
  E --> F[rule filter]
  F --> G[6 pick]
```

## Differences from the original run (read this)

1. **Example files**: the original run used real examples the researcher collected separately and keeps private: `real_pool.json` (100 comments people laughed at in communities, with a situation summary), `legend.json` (80 meme captions people laughed at), `hard.json` (9 posts from humor accounts with comments and like counts). They are other people's writing, so they are not published. To rerun, build your own examples in the shape of `examples/`. The shapes:

   ```json
   // real_pool.json
   [{"s": "one-line situation summary", "c": "comment people laughed at"}]
   // legend.json
   ["meme caption people laughed at", "..."]
   // hard.json
   [{"src": "kind of source", "caption": "post text", "likes": 0, "content": "what the post shows",
     "comments": [{"t": "comment", "likes": 0}]}]
   ```

2. **Comment lens examples**: the three new lenses of the comment structure (Poke the premise, Push the logic once more, Drop a meme) originally had real comment examples in parentheses. They were other people's writing and were removed. The description sentences are unchanged.
3. **Input**: the original run fed photos (`photos/<id>.jpg`). So it can run without photos, from scene descriptions (`posts.json`), the runner adds one line at the top of `TASK.md`: "read posts.json instead of photos". With that line added it is not the same condition as the original run.
4. **existing.json**: for photo set 1, AI captions already written by earlier conditions were passed in as "already used". For a first run, an empty object `{}` is fine.
5. **Model**: the original run ran every stage as separate sessions of the same model (Claude Opus family). A fresh session per stage; the previous stage's conversation is not passed on, only files.
6. **Chunking**: the original run split the inputs into 3 chunks for stages 1, 3, 5, 6, and 2 chunks for K, using several sessions. `--chunks` reproduces this.

## Output shape per stage

| File | Shape |
|---|---|
| s1.json | `{"id": {"odd": "one line on what is odd", "obvious": [8 obvious reactions]}}` |
| s2.json | `{"id": [{"lens": "lens name", "x": "idea"}]}` |
| s3.json (J) | `{"id": [{"bridge": "bridge type", "pivot": "meeting point", "line": "sentence"}]}` |
| J3_memo.json | `{"id": [{"A", "B", "pivot", "speaker", "bridge", "seed"}]}` |
| s5.json, J2_s5.json, J3_s5.json | `{"id": [{"line": "sentence", "bridge": "bridge type"}]}` |
| s6.json | `{"id": {"i": picked index, "why": "one line"}}` |
| *_pick.json | `{"id": {"cap": "final sentence", "bridge": "...", "why": "..."}}` (P, K: `{"id": "sentence"}`) |

The actual outputs are in `data/outputs/`.
