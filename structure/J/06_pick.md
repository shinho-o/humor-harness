# J ⑥ 고르기

- 입력 파일: photos/ (또는 posts.json), s5.json
- 출력: out/s6.json
- 저장 이름: s6.json
- 뒤처리: run_cli.py pick --cands s5.json --choice s6.json → J_pick.json

---
# ⑥ 고르기
s5.json에 사진마다 다듬은 후보가 있다. 사진(photos/)을 보고 처음 보는 한국 20대가 소리 내 웃을 것 1개를 골라라. 무난한 것보다 한 방이 큰 것, 사진을 보자마자 연결되는 것, AI 같지 않은 입말.
출력 out/s6.json: {"fr_001": {"i": 순번(0부터), "why": "한 줄"}, ...} 사진 전부
