# Rule filters (no LLM)

`run/run_cli.py` contains the same regexes.

[ADAPT: the BLOCK and BLOCK2 regexes below match Korean sentence endings and phrases and were kept verbatim because they are what `run/run_cli.py` applies. For another language, write your own list of AI-sounding patterns (in `run/run_cli.py` and here), or run with `--block none`.]

## BLOCK (after J 5, comment structure)

Strip a trailing `.` or `!`, then drop the line if any of the following match.

```
습니다$
세요$
네요$
군요$
\.$
!$
중이다$
것 같다$
^결국
라는 것
```

[ADAPT: what these match: formal ~습니다 and polite ~세요 endings, the AI-sounding ~네요 / ~군요 ("I see", "how ..."), a final period or exclamation mark, ~중이다 ("is currently ...ing"), ~것 같다 ("it seems"), a sentence starting with 결국 ("in the end"), and 라는 것 ("the fact that"). Replace with the equivalent patterns in your language.]

## BLOCK2 (after J2 5', after J3 5) = BLOCK + the following

```
(임|함|됨|옴|음|중)$
이유\b
한 이유
라서 .*(함|임)$
```

[ADAPT: what these match: clipped nominal endings ~임/~함/~됨/~옴/~음/~중 (a terse "summary" register that reads as AI-written), the word 이유 ("reason") and "~한 이유" ("the reason why ..."), and "~라서 ... 함/임" ("because X, so Y"), which explain the joke. Replace with the joke-explaining and summary patterns of your language.]

## Overlap filter (J 4, after J3 5, comment structure)

Remove spaces, punctuation and ㅋ, ㅎ from the sentence and build the set of 2-character chunks (bigrams). Overlap of two sentences = number of shared chunks / size of the smaller set. A candidate is dropped if its overlap with any of that input's obvious reactions (s1 `obvious`) or any sentence in existing is 0.5 or more.

[ADAPT: ㅋ and ㅎ are Korean laughter characters (like "lol", "haha"). Strip your language's laughter tokens instead. For English, word-level overlap may suit better than character bigrams; note any change in runs/<run>/NOTES.md.]

```python
import re
def bigrams(s):
    s = re.sub(r"[\s.,!?…~'\"ㅋㅎ]", "", str(s)); return {s[i:i+2] for i in range(len(s) - 1)}
def sim(a, b):
    A, B = bigrams(a), bigrams(b)
    return 0 if not A or not B else len(A & B) / min(len(A), len(B))
```

## Known problems and optional flags (both off in the original run)

The defaults of `run_cli.py filter` match the original run. The two flags below were added so a rerun can choose them; the outputs in this repo (`data/outputs/`) were made without them. Rebuilding `s4_keep.json` and `J3_keep.json` (set 1 and set 2) with the defaults reproduces the original files down to the sentence (set 1 also needs `--existing data/outputs/set1/pool_7conditions.json`).

### 1. Short reference sentences (`--skip-short-refs 3`)

Because overlap is "shared chunks / size of the smaller set", a short reference such as "기절" ("passed out") or "집합" ("assemble") has only 1–3 chunks, and any candidate containing that word gets overlap 1.00 and is dropped regardless of its length. The obvious reaction lists (s1) contain many such short words. `--skip-short-refs 3` leaves reference sentences with 3 or fewer chunks out of the comparison. The default 0 compares all of them, as originally.

Rechecked against the original outputs (number dropped for overlap, default → flag):

| Stage | Set 1 (60 photos) | Set 2 (40 photos) |
|---|---|---|
| J 4 (s3 → s4_keep) | 75 → 32 | 24 → 17 |
| J3 filter (J3_s5 → J3_keep) | 87 → 47 | 32 → 19 |

Of the 75 dropped at J 4 in set 1, 43 were due to short reference sentences.

### 2. Polite endings (`--allow-polite`)

BLOCK's `습니다$` and `세요$` were added to block AI-sounding endings. But the J3 prompts allow polite speech inside dialogue and the register switch lens (system messages, report style, counseling style, etc.), so the two rules conflict. `--allow-polite` turns off only these two rules in BLOCK and BLOCK2. The default applies both, as originally.

Rechecked against the original outputs, candidates removed by these two rules alone (no other rule hit) were 13 in set 2 J3 and 4 in set 1 J3. Of these, 11 (set 2) and 3 (set 1) would also have passed the overlap filter (e.g. "안방 문 개방 건은 윗선 사정으로 보류하겠습니다" ("The matter of opening the master bedroom door is on hold due to circumstances upstairs"), "지원자 집사, 자기소개 30초 하세요" ("Applicant Butler, introduce yourself in 30 seconds")). Commands to check:

```
python run/run_cli.py filter --cands data/outputs/set2/J3_s5.json --s1 data/outputs/set2/s1.json --block BLOCK2 --sim 0.5 --out runs/check_keep.json
python run/run_cli.py filter --cands data/outputs/set2/J3_s5.json --s1 data/outputs/set2/s1.json --block BLOCK2 --sim 0.5 --allow-polite --out runs/check_keep_polite.json
```

The runner also prints counts by reason for dropping (empty or duplicate, polite ending only, other regex, overlap).
