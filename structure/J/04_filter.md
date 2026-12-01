# J ④ 뻔한 것 빼기 (규칙, LLM 없음)

- 입력: s1.json, s3.json, (있으면) existing.json
- 출력: s4_keep.json
- 실행: `python run/run_cli.py filter --cands runs/<폴더>/s3.json --s1 runs/<폴더>/s1.json --existing <existing.json> --sim 0.5 --out runs/<폴더>/s4_keep.json`

---
s3.json의 후보마다 `line`을 그 입력의 뻔한 반응(s1의 `obvious`)과 기존 문장(existing)에 하나씩 대어 겹침을 잰다. 하나라도 0.5 이상이면 버린다. 겹침 계산은 `structure/common/filters.md`의 "겹침 필터"와 같다. 이 단계에서는 정규식 BLOCK을 쓰지 않는다 (원래 실행과 같음).
