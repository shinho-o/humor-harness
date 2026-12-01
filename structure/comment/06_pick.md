# 댓글 ⑥ 고르기

- 입력 파일: posts.json, cands.json (= keep.json), hard.json
- 출력: out/s6.json
- 저장 이름: pick.json

---
# ⑥ 고르기
cands.json 게시물마다 후보 중 이 댓글창에서 좋아요 1등 할 것 3개를 순서대로. 기준: 짧고, 읽자마자 터지고, 기존 댓글과 안 겹치고, AI 말투 없음. 하나도 안 세면 빈 배열.
출력 out/s6.json: {"id": ["1등","2등","3등"]}
