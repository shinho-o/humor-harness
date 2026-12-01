# J2 ⑥ 고르기

- 입력 파일: photos/ (또는 posts.json), s5.json (= 필터 뒤 J2_s5.json)
- 출력: out/s6.json
- 뒤처리: run_cli.py pick → J2_pick.json

---
# ⑥ 고르기
s5.json에 사진마다 다듬은 후보가 있다. 사진(photos/)을 보고 처음 보는 한국 20대가 소리 내 웃을 짤 제목 1개를 골라라. 한 방이 큰 것, 사진을 보자마자 연결되는 것, 사람이 쓴 것 같은 말투(설명조·AI 말투 감점).
출력 out/s6.json: {"fr_001": {"i": 순번(0부터), "why": "한 줄"}, ...} 사진 전부
