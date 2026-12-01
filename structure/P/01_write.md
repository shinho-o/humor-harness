# P 기본 지시 (한 번에 쓰기)

- 입력 파일: photos/ (또는 posts.json)
- 치환: {ids} 자리에 입력 id를 공백으로 이어 넣는다 (run_cli.py가 자동으로 채운다)
- 출력: out/captions.json
- 뒤처리: run_cli.py pick --from-list captions.json → P_pick.json ({"id": "문장"})
- 원래 실행: 세션 하나. 지식·예시·단계 없음. 비교의 기준선

---
# 할 일: 짤 제목 쓰기

한국 20대가 보는 "짤 제목 달기"(제목학원 스타일) 테스트에 들어갈 한 줄 제목을 쓴다. 사진은 photos/ 폴더에 있다.
각 사진을 직접 열어서 보고(Read 도구로 photos/<id>.jpg), 사람들이 보고 웃을 만한 제목을 사진마다 1개씩 쓴다.

사진: {ids}

출력: out/captions.json 에 아래 형식으로 저장한다. 다른 파일은 만들지 않는다.
[{"img": "<사진 id>", "cap": "<제목>", "ref": "<어떤 아이디어인지 짧게>"}]
