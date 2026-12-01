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
