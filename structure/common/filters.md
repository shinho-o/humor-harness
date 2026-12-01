# 규칙 필터 (LLM 없이)

`run/run_cli.py`에 같은 정규식이 들어 있다.

## BLOCK (J ⑤ 뒤, 댓글 구조)

끝의 `.`·`!`를 지운 뒤 아래 중 하나라도 걸리면 버린다.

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

## BLOCK2 (J2 ⑤' 뒤, J3 ⑤ 뒤) = BLOCK + 아래

```
(임|함|됨|옴|음|중)$
이유\b
한 이유
라서 .*(함|임)$
```

## 겹침 필터 (J ④, J3 ⑤ 뒤, 댓글 구조)

문장에서 공백·문장부호·ㅋ·ㅎ을 지우고 글자 2개씩 묶음(bigram) 집합을 만든다. 두 문장의 겹침 = 공통 묶음 수 / 더 작은 집합의 크기. 후보가 그 입력의 뻔한 반응(s1의 obvious)이나 existing의 어느 문장과든 겹침 0.5 이상이면 버린다.

```python
import re
def bigrams(s):
    s = re.sub(r"[\s.,!?…~'\"ㅋㅎ]", "", str(s)); return {s[i:i+2] for i in range(len(s) - 1)}
def sim(a, b):
    A, B = bigrams(a), bigrams(b)
    return 0 if not A or not B else len(A & B) / min(len(A), len(B))
```

## 알려진 문제와 선택 옵션 (원래 실행은 둘 다 끈 상태)

`run_cli.py filter`의 기본값은 원래 실행과 같다. 아래 두 옵션은 다시 돌릴 때 고를 수 있게 따로 넣었고, 이 저장소의 산출물(`data/outputs/`)은 옵션 없이 만든 것이다. 기본값으로 `s4_keep.json`과 `J3_keep.json`(1차·2차)을 다시 만들면 원래 파일과 문장 하나까지 같다 (1차는 `--existing data/outputs/set1/pool_7conditions.json`을 함께 줘야 한다).

### 1. 짧은 참고 문장 (`--skip-short-refs 3`)

겹침은 "공통 묶음 수 / 더 작은 집합의 크기"라서, 참고 문장이 "기절", "집합"처럼 짧으면 묶음이 1~3개뿐이고 그 말이 들어간 후보는 길이와 상관없이 겹침 1.00이 되어 버려진다. 뻔한 반응 목록(s1)에는 이런 짧은 말이 많다. `--skip-short-refs 3`을 주면 묶음이 3개 이하인 참고 문장을 겹침 비교에서 뺀다. 기본값 0은 원래대로 모두 비교한다.

원래 산출물에 다시 대어 본 결과 (겹침 때문에 버려진 개수, 기본값 → 옵션):

| 단계 | 1차 (60장) | 2차 (40장) |
|---|---|---|
| J ④ (s3 → s4_keep) | 75 → 32 | 24 → 17 |
| J3 필터 (J3_s5 → J3_keep) | 87 → 47 | 32 → 19 |

1차 J ④에서 버려진 75개 중 43개는 짧은 참고 문장 때문이었다.

### 2. 존댓말 끝맺음 (`--allow-polite`)

BLOCK의 `습니다$`, `세요$`는 AI 티 끝맺음을 막으려고 넣었다. 그런데 J3 지시문은 대화 안의 존댓말과 말투 바꾸기 렌즈(시스템 메시지, 보고체, 상담체 등)를 허용하므로 두 규칙이 서로 부딪친다. `--allow-polite`를 주면 BLOCK·BLOCK2에서 이 두 규칙만 끈다. 기본값은 원래대로 둘 다 적용한다.

원래 산출물에 다시 대어 본 결과, 다른 규칙에는 걸리지 않고 이 두 규칙에만 걸려 지워진 후보는 2차 J3에서 13개, 1차 J3에서 4개였다. 이 중 겹침 필터까지 통과했을 후보는 2차 11개, 1차 3개다 (예: "안방 문 개방 건은 윗선 사정으로 보류하겠습니다", "지원자 집사, 자기소개 30초 하세요"). 확인 명령:

```
python run/run_cli.py filter --cands data/outputs/set2/J3_s5.json --s1 data/outputs/set2/s1.json --block BLOCK2 --sim 0.5 --out runs/check_keep.json
python run/run_cli.py filter --cands data/outputs/set2/J3_s5.json --s1 data/outputs/set2/s1.json --block BLOCK2 --sim 0.5 --allow-polite --out runs/check_keep_polite.json
```

실행기는 버린 이유별 개수(빈 문장·중복, 존댓말 끝맺음만 걸림, 그 밖의 정규식, 겹침)를 함께 찍는다.
