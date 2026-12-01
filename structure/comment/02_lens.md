# 댓글 ② 렌즈 하나만 가진 발상가 (렌즈당 세션 하나)

- 입력 파일: posts.json, s1.json, lexicon.json, real_pool.json, hard.json
- 치환: {name}, {desc} 자리에 아래 렌즈 표의 한 줄
- 출력: out/s2.json
- 저장 이름: s2_<렌즈 번호>.json → merge-lenses로 s2.json
- 원래 실행: 렌즈 9개, 동시에 4개씩

---
# ② "{name}" 렌즈만 가진 발상가
렌즈: {desc}
posts.json 게시물마다 짧게 6개. s1.json의 뻔한 반응은 피함. 참고: lexicon.json(20대 어휘·밈), real_pool.json(실제 웃음 댓글), hard.json(하드 계정 실제 댓글과 좋아요 수).
출력 out/s2.json: {"id": [6개]}
