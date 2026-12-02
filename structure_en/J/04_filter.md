# J 4 filter out the obvious (rule, no LLM)

- Input: s1.json, s3.json, existing.json (if any)
- Output: s4_keep.json
- Run: `python run/run_cli.py filter --cands runs/<folder>/s3.json --s1 runs/<folder>/s1.json --existing <existing.json> --sim 0.5 --out runs/<folder>/s4_keep.json`

---
For each candidate in s3.json, measure the overlap of its `line` against each of that input's obvious reactions (s1 `obvious`) and existing sentences (existing). If any is 0.5 or more, drop it. The overlap is computed as in "Overlap filter" in `structure/common/filters.md`. The BLOCK regex is not used at this stage (same as the original run).
