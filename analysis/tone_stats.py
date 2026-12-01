"""명사형 끝맺음 비율과 평균 길이를 계산한다 (의존성 없음, Python 3.9+).

정의 (이 저장소의 숫자는 모두 이 정의 하나로 계산한다)
  1. 문장: pick 파일은 사진마다 최종 문장 1개(`cap`, 1차 P는 pool_7conditions.json의 "P"),
     단계 파일은 사진마다 있는 후보 문장 전부(`line`, ② 렌즈 발상은 `x`, ① 뻔한 반응은 `obvious`).
  2. 끝 정리: 문장 끝에서부터 한글 음절(가~힣)·영문·숫자가 아닌 글자를 모두 지운다.
     공백, 마침표·느낌표·물음표·말줄임표, 따옴표, 괄호, ㅋ·ㅎ·ㅠ 같은 낱자, 이모지가 여기에 든다.
     예: "꺾어 옴)" → "꺾어 옴", "대기 중ㅋㅋ" → "대기 중".
  3. 명사형: 끝 정리 뒤 마지막 글자가 임·함·됨·옴·음·중 중 하나다.
     정규식 `(임|함|됨|옴|음|중)$`. 파이프라인의 BLOCK2 명사형 규칙과 같은 글자 목록이다.
     어휘 판단은 하지 않는다. 그래서 "게임", "얼음" 같은 명사도 걸리고, "-짐·-감·-침" 같은 다른 -ㅁ 명사형은 걸리지 않는다.
     문장이 여러 줄이거나 대화 두 마디여도 문장 전체의 끝만 본다.
  4. 분모: 그 파일의 문장 수 (빈 문장 제외).
  5. 평균 길이: 원래 문장(끝 정리 전)의 글자 수 평균, 공백 포함 (Python len).

참고로 같은 문장에 받침 ㅁ 전체(-짐·-감 등 포함, 명사 오탐 포함) 기준도 `broad_m`으로 함께 적는다. 본문 숫자는 위 정의만 쓴다.

사용: python analysis/tone_stats.py  →  analysis/tone_stats.json
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "analysis", "tone_stats.json")
NOMINAL = re.compile(r"(임|함|됨|옴|음|중)$")
TRAIL = re.compile(r"[^가-힣A-Za-z0-9]+$")

# (이름, 파일, 무엇) — 무엇: pick = 사진마다 1개, stage = 후보 전부
FILES = {
    "set1": [
        ("P", "pool_7conditions.json", "pick:P"),
        ("K", "K_pick.json", "pick"),
        ("J", "J_pick.json", "pick"),
        ("J2", "J2_pick.json", "pick"),
        ("J3", "J3_pick.json", "pick"),
        ("J s1 뻔한 반응", "s1.json", "obvious"),
        ("J s2 렌즈 발상", "s2.json", "stage"),
        ("J s3 다리", "s3.json", "stage"),
        ("J s4 겹침 필터 뒤", "s4_keep.json", "stage"),
        ("J s5 다듬기+BLOCK 뒤", "s5.json", "stage"),
        ("J2 s5 말투 다듬기+BLOCK2 뒤", "J2_s5.json", "stage"),
        ("J3 말투 바꾸기 렌즈", "J3_tonelens.json", "stage"),
        ("J3 s5 처음 쓴 문장(필터 전)", "J3_s5.json", "stage"),
        ("J3 필터 뒤", "J3_keep.json", "stage"),
    ],
}
FILES["set2"] = [("P", "P_pick.json", "pick")] + [x for x in FILES["set1"] if x[0] != "P"]


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def tail(s):
    return TRAIL.sub("", str(s).strip())


def is_nominal(s):
    return bool(NOMINAL.search(tail(s)))


def broad_m(s):
    t = tail(s)
    if not t:
        return False
    o = ord(t[-1]) - 0xAC00
    return (0 <= o < 11172 and o % 28 == 16) or t[-1] == "중"


def sentences(path, kind):
    d = load(path)
    out = []
    for v in d.values():
        if kind == "pick:P":
            out.append(v["P"])
        elif kind == "pick":
            out.append(v["cap"] if isinstance(v, dict) else v)
        elif kind == "obvious":
            out.extend(v.get("obvious", []) if isinstance(v, dict) else v)
        else:
            for x in v:
                out.append(x if isinstance(x, str) else (x.get("line") if "line" in x else x.get("x", "")))
    return [s for s in out if s and str(s).strip()]


def stats(xs):
    n = len(xs)
    k = sum(is_nominal(s) for s in xs)
    b = sum(broad_m(s) for s in xs)
    return {"n": n, "nominal": k, "share": round(k / n, 4) if n else None,
            "mean_len": round(sum(len(str(s).strip()) for s in xs) / n, 1) if n else None,
            "broad_m": b, "broad_m_share": round(b / n, 4) if n else None}


def main():
    res = {"definition": __doc__.split("사용:")[0].strip(), "sets": {}}
    for st, items in FILES.items():
        res["sets"][st] = {}
        for name, fn, kind in items:
            p = os.path.join(ROOT, "data", "outputs", st, fn)
            if not os.path.exists(p):
                continue
            res["sets"][st][name] = dict(stats(sentences(p, kind)), file=f"data/outputs/{st}/{fn}")
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    for st, rows in res["sets"].items():
        print(f"== {st}")
        print(f"{'':32s} {'n':>5s} {'명사형':>6s} {'비율':>6s} {'평균길이':>7s} {'(받침ㅁ 전체)':>12s}")
        for name, r in rows.items():
            print(f"{name:32s} {r['n']:5d} {r['nominal']:6d} {r['share']*100:5.1f}% {r['mean_len']:7.1f} {r['broad_m_share']*100:10.1f}%")
    print(f"\n저장: {os.path.relpath(OUT, ROOT)}")


if __name__ == "__main__":
    main()
