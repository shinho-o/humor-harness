# 에이전트 실행 안내 (CLAUDE.md는 이 파일을 불러온다)

이 파일은 코딩 에이전트(Codex, Claude Code 등)가 이 저장소의 웃음 구조를 자기 모델로 끝까지 돌릴 때 따르는 절차다. 사람에게 답할 때는 한국어로, -다/-니다 체로 쓴다. 이모지는 쓰지 않는다.

## 지켜야 할 것

- 단계마다 **새 세션**으로 돌린다. 앞 단계의 대화를 이어 쓰지 말고 파일만 넘긴다. 가장 쉬운 방법은 `run/run_cli.py stage`를 쓰는 것이다. 실행기가 빈 임시 폴더를 만들고 `TASK.md`와 입력 파일만 넣어 CLI를 한 번 부른다.
- 지시문(`structure/<조건>/*.md`의 `---` 아래)은 고치지 않는다. 고치면 다른 조건이다. 고쳤다면 runs 폴더의 `NOTES.md`에 무엇을 바꿨는지 적는다.
- AI 판정(⑥ 고르기 포함)을 "웃김의 정답"으로 쓰지 않는다. 정답은 사람 투표뿐이다.
- 예시 파일(`real_pool.json`, `legend.json`, `hard.json`)은 사용자가 준비한다. 없으면 `[]`을 넘기고 NOTES.md에 "예시 없음"이라고 적는다. 남이 쓴 글을 결과물과 함께 공개하지 않는다.
- 수위: 집단 비하(지역·성별·장애·국적 등), 실존 개인 저격, 미성년 관련 성적 내용은 어떤 조건에서도 쓰지 않는다.
- `stage`가 종료 코드 1로 끝나면 세션 일부가 실패한 것이다. 성공한 묶음은 저장돼 있으니 `runs/<run>/<저장 이름>/stage_report.json`의 빠진 id만 `--ids`로 다시 돌려 다른 이름으로 저장하고 합친 뒤, NOTES.md에 적는다. `pick`이 종료 코드 1이면 고르기 결과가 빠진 id가 있다는 뜻이다. 조용히 넘기지 말고 ⑥을 그 id만 다시 돌린다.
- 아래 명령의 필터는 원래 실행과 같은 기본값이다. `--skip-short-refs 3`, `--allow-polite`를 쓰면 다른 조건이므로 NOTES.md에 적는다 (`structure/common/filters.md`).

## 준비

1. 입력을 정한다. 글이면 `inputs/example_posts.json` 모양(`{"id": {"what": "장면 설명", "existing": []}}`), 사진이면 `<폴더>/<id>.jpg`.
2. 결과 폴더 이름: `runs/<YYYY-MM-DD>_<모델>_<조건>/` (예: `runs/2026-12-02_gpt-5_J3/`). 날짜는 시스템 날짜를 쓴다.
3. CLI 문자열을 정한다.
   - Claude Code: `--cli "claude -p --allowedTools Read Write Glob"` (원래 실행은 여기에 `--no-session-persistence --model <모델>`을 더했다)
   - Codex: `--cli "codex exec --full-auto --skip-git-repo-check"`
   - 그 밖의 CLI: 마지막 인자로 지시 한 줄을 받아 현재 폴더의 파일을 읽고 쓸 수 있으면 된다.

아래 예에서 `R=runs/2026-12-02_mymodel_J`, `IN="--posts inputs/example_posts.json"`, `CLI="..."`라고 둔다. 사진이면 `IN="--photos <폴더>"`.

## 조건 P

```
python run/run_cli.py stage --cli "$CLI" --prompt structure/P/01_write.md --run $R $IN --save captions.json
python run/run_cli.py pick --from-list $R/captions.json --out $R/P_pick.json
```

## 조건 K

```
python run/run_cli.py stage --cli "$CLI" --prompt structure/K/01_write.md --run $R $IN --chunks 2 \
  --file lexicon.json=data/lexicon/joker_lexicon_current.json --file real_pool.json=<내 예시> --file "existing.json={}" --save K_pick.json
```

## 조건 J

```
# ① 뻔한 반응
python run/run_cli.py stage --cli "$CLI" --prompt structure/J/01_obvious.md --run $R $IN --chunks 3 --file "existing.json={}" --save s1.json
# ② 렌즈 7개: structure/common/lenses.md의 표에서 한 줄씩. 서로 다른 세션으로(동시에 돌려도 된다)
python run/run_cli.py stage --cli "$CLI" --prompt structure/J/02_lens.md --run $R $IN --file s1.json=$R/s1.json \
  --var "name=등장인물" --var "desc=사진 속 누군가가 지금 실제로 할 법한 말 한마디" --save s2_1.json
#   ... 렌즈 2(커뮤니티 결)는 --file real_pool.json=<내 예시>, 렌즈 3(어휘·밈)은 --file lexicon.json=data/lexicon/joker_lexicon_current.json 을 더한다
python run/run_cli.py merge-lenses --out $R/s2.json --lens 등장인물=$R/s2_1.json --lens "커뮤니티 결=$R/s2_2.json" ... (7개)
# ③ 다리
python run/run_cli.py stage --cli "$CLI" --prompt structure/J/03_bridge.md --run $R $IN --chunks 3 --file s1.json=$R/s1.json --file s2.json=$R/s2.json --save s3.json
# ④ 뻔한 것 빼기 (규칙)
python run/run_cli.py filter --cands $R/s3.json --s1 $R/s1.json --sim 0.5 --out $R/s4_keep.json
# ⑤ 다듬기 + BLOCK
python run/run_cli.py stage --cli "$CLI" --prompt structure/J/05_polish.md --run $R $IN --chunks 3 --file keep.json=$R/s4_keep.json --file real_pool.json=<내 예시> --save s5_raw.json
python run/run_cli.py filter --cands $R/s5_raw.json --block BLOCK --out $R/s5.json
# ⑥ 고르기
python run/run_cli.py stage --cli "$CLI" --prompt structure/J/06_pick.md --run $R $IN --chunks 3 --file s5.json=$R/s5.json --save s6.json
python run/run_cli.py pick --cands $R/s5.json --choice $R/s6.json --out $R/J_pick.json
```

## 조건 J2 (J의 s4_keep.json이 있어야 한다)

```
python run/run_cli.py stage --cli "$CLI" --prompt structure/J2/05_polish.md --run $R $IN --chunks 3 --file keep.json=<J의 s4_keep.json> --file legend.json=<내 예시> --save J2_s5_raw.json
python run/run_cli.py filter --cands $R/J2_s5_raw.json --block BLOCK2 --out $R/J2_s5.json
python run/run_cli.py stage --cli "$CLI" --prompt structure/J2/06_pick.md --run $R $IN --chunks 3 --file s5.json=$R/J2_s5.json --save J2_s6.json
python run/run_cli.py pick --cands $R/J2_s5.json --choice $R/J2_s6.json --out $R/J2_pick.json
```

## 조건 J3 (J의 s1.json, s2.json을 쓴다)

```
python run/run_cli.py stage --cli "$CLI" --prompt structure/J3/02b_tone_lens.md --run $R $IN --file s1.json=<J의 s1.json> --save J3_tonelens_raw.json
python run/run_cli.py merge-lenses --base <J의 s2.json> --lens "말투 바꾸기=$R/J3_tonelens_raw.json" --out $R/J3_s2.json
python run/run_cli.py stage --cli "$CLI" --prompt structure/J3/03_memo_bridge.md --run $R $IN --chunks 3 --file s1.json=<J의 s1.json> --file s2.json=$R/J3_s2.json --save J3_memo.json
python run/run_cli.py stage --cli "$CLI" --prompt structure/J3/05_write.md --run $R $IN --chunks 3 --file memo.json=$R/J3_memo.json --file legend.json=<내 예시> --save J3_s5.json
python run/run_cli.py filter --cands $R/J3_s5.json --s1 <J의 s1.json> --block BLOCK2 --sim 0.5 --out $R/J3_keep.json
python run/run_cli.py stage --cli "$CLI" --prompt structure/J3/06_pick.md --run $R $IN --chunks 3 --file s5.json=$R/J3_keep.json --save J3_s6.json
python run/run_cli.py pick --cands $R/J3_keep.json --choice $R/J3_s6.json --out $R/J3_pick.json
```

## 댓글 구조

게시물 입력(`--posts`)만 받는다. `structure/comment/lenses.md`의 렌즈 9개를 J ②처럼 돌린다. 필터는 `filter --cands s5.json --s1 s1.json --existing <posts 파일> --block BLOCK --sim 0.5`이고, ⑥은 상위 3개 목록을 바로 낸다(pick 합치기 없음).

## 비교 파일 (선택)

```
python run/run_cli.py blind --pick P=$R_P/P_pick.json --pick K=... --pick J3=... --out runs/<날짜>_blind.json --key runs/<날짜>_blind_key.json
```

`blind.json`은 조건 이름을 A/B/C로 가린 비교 파일이다. 넣은 조건을 한 번에 다 보여 준다 (원래 유형 테스트의 "다섯 중 셋씩 균형 배치"는 구현돼 있지 않다). 사람에게는 이것만 보여 준다. 키 파일은 투표가 끝날 때까지 열지 않는다. 결과를 보기 전에 예측과 분석 방법을 적은 파일의 sha256을 잠가 두는 것을 권한다 (`sha256sum plan.md > plan.lock`, 원래 프로젝트의 방식은 `data/plan/` 참고).

## 끝나면

- runs 폴더에 `NOTES.md`를 남긴다: 날짜, 모델과 CLI, 입력, 예시 파일 유무, 고친 지시문, 단계별 개수(실행기가 찍는 숫자).
- 사람에게는 무엇을 돌렸고 어디에 저장했는지, 실패한 단계가 있었는지만 짧게 알린다. AI가 고른 결과를 "더 웃기다"고 말하지 않는다.
