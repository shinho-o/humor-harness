"""pl_bootstrap.py를 끝까지 돌려 보기 위한 가짜 응답을 만든다 (진짜 응답이 아니다).

열은 원래 프로젝트 시트 '유형 테스트 2' 탭과 같다:
시각, 세션, 짤, 왼쪽 조건, 가운데 조건, 오른쪽 조건, 가장 재밌음, 가장 별로, 말투 어색,
왼쪽 유형, 가운데 유형, 오른쪽 유형, 순서, 초, 나이, 성별, 경로
- 가장 재밌음: 조건 이름, 또는 "0"(셋 다 재미없습니다)
- 가장 별로: 조건 이름, 또는 빈 칸("둘 다 비슷합니다", 또는 가장 재밌음이 "0"일 때)
- 말투 어색: 쉼표로 이은 조건 이름

일부러 섞어 둔 것: 경로 test 세션 1개, 성의 없는 세션 2개(모두 왼쪽, 중앙 응답 시간 2초),
같은 사진에 두 번 답한 줄, 경로 pumasi 세션. 참값(로그 점수)은 TRUE에 있다.
사용: python analysis/make_fake_responses.py [--out analysis/fake_responses.csv] [--sessions 60] [--seed 1]
"""
import argparse, csv, math, os, random

CONDS = ["P", "K", "J", "J2", "J3"]
TRUE = {"P": 0.0, "K": 0.15, "J": -0.4, "J2": 0.2, "J3": 0.3}
HEAD = ["시각", "세션", "짤", "왼쪽 조건", "가운데 조건", "오른쪽 조건", "가장 재밌음", "가장 별로", "말투 어색",
        "왼쪽 유형", "가운데 유형", "오른쪽 유형", "순서", "초", "나이", "성별", "경로"]


def pl_order(rng, items):
    """참값으로 Plackett-Luce 순위를 하나 뽑는다."""
    left, out = list(items), []
    while left:
        w = [math.exp(TRUE[c]) for c in left]
        r, acc = rng.random() * sum(w), 0.0
        for c, x in zip(left, w):
            acc += x
            if r <= acc:
                out.append(c)
                left.remove(c)
                break
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "fake_responses.csv"))
    ap.add_argument("--sessions", type=int, default=60)
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    rng = random.Random(a.seed)
    photos = [f"ph_{k:02d}" for k in range(40)]
    rows, t = [], 0
    for s in range(a.sessions):
        sid = f"fake{s:03d}"
        path = "test" if s == 0 else ("pumasi" if s % 4 == 0 else "")
        careless = s in (1, 2)
        for q, ph in enumerate(rng.sample(photos, 15)):
            shown = rng.sample(CONDS, 3)
            order = pl_order(rng, shown)
            if careless:
                best, worst, sec = shown[0], shown[2], 2
            elif rng.random() < 0.15:
                best, worst, sec = "0", "", rng.randint(3, 12)
            else:
                best = order[0]
                worst = "" if rng.random() < 0.1 else order[-1]
                sec = rng.randint(3, 15)
            awk = [c for c in shown if rng.random() < (0.35 if c == "J" else 0.1)]
            t += 1
            rows.append([f"2026-12-02 10:{t // 60 % 60:02d}:{t % 60:02d}", sid, ph, shown[0], shown[1], shown[2], best, worst,
                         ",".join(awk), 3, 1, 7, q + 1, sec, 22, "", path])
        if s == 3:  # 같은 사진에 다시 답한 줄 (마지막 답만 쓰여야 한다)
            last = list(rows[-1])
            t += 1
            last[0] = f"2026-12-02 10:{t // 60 % 60:02d}:{t % 60:02d}"
            last[6], last[7] = last[3], last[5]
            rows.append(last)
    with open(a.out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(HEAD)
        w.writerows(rows)
    print(f"가짜 응답 {len(rows)}줄 → {a.out} (참값 {TRUE})")


if __name__ == "__main__":
    main()
