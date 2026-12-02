"""군중 결과 그림 (README 맨 위 그림). pl_bootstrap.py가 낸 결과 json에서 주 분석을 읽어 SVG 한 장을 만든다.

(a) 조건별 Plackett-Luce 점수(log, 다섯 조건 평균 0)와 사람 단위 부트스트랩 95% 구간
(b) 미리 정한 대비 네 개(K − P, J − K, J2 − J, J3 − J2)의 차이와 95% 구간, 판정 글자

사용
  python analysis/plot_results.py <결과 json> --out figures/fig0_results.svg [--title "..."] [--fake] [--lang en]
--lang en은 같은 그림을 영어 글자로 그린다. --fake를 주면 그림에 "가짜 응답 예시"라고 크게 찍는다 (README에 실수로 올라가지 않게).
의존성 없음.
"""
import argparse, json

FONT = "'Pretendard','Noto Sans KR','Apple SD Gothic Neo','Malgun Gothic',sans-serif"
INK, MUT, LINE = "#1f2328", "#59636e", "#d0d7de"
ACC, BAD, GRY = "#24292f", "#57606a", "#8c959f"
CONDS = ["P", "K", "J", "J2", "J3"]
NAMES = {"P": "기본 지시", "K": "지식 한 번에", "J": "다단계 구조", "J2": "+ 말투 층", "J3": "+ 메모·말투 렌즈"}
CONTRASTS = ["K - P", "J - K", "J2 - J", "J3 - J2"]
MEANS = {"K - P": "지식", "J - K": "구조", "J2 - J": "말투 층", "J3 - J2": "메모 다리"}
NAMES_EN = {"P": "plain", "K": "all at once", "J": "staged", "J2": "+ tone layer", "J3": "+ memo, register"}
MEANS_EN = {"K - P": "effect of knowledge", "J - K": "effect of staging", "J2 - J": "effect of tone layer", "J3 - J2": "effect of memo bridge"}
VERDICT_EN = {"더 고른다": "picked more", "덜 고른다": "picked less", "구분 안 됨": "no difference"}


def t(x, y, s, size=13, w=400, fill=INK, anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{s}</text>'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("result")
    ap.add_argument("--out", required=True)
    ap.add_argument("--analysis", default=None, help="결과 json의 analyses 키 (기본: 첫 번째 = 주 분석)")
    ap.add_argument("--title", default="군중 투표 결과: 어느 조건의 제목을 더 웃기다고 골랐나")
    ap.add_argument("--fake", action="store_true")
    ap.add_argument("--lang", choices=["ko", "en"], default="ko")
    a = ap.parse_args()
    en = a.lang == "en"
    L = lambda ko, e: e if en else ko
    if en and a.title == ap.get_default("title"):
        a.title = "Crowd vote: which condition's caption did people pick as funnier?"
    V = lambda v: VERDICT_EN.get(v, v) if en else v
    R = json.load(open(a.result, encoding="utf-8"))
    key = a.analysis or next(iter(R["analyses"]))
    M = R["analyses"][key]
    sc, ct = M["score"], M["contrasts"]
    small = M["sessions"] < 20  # 표본 부족이면 판정 글자와 색을 지운다 (그림 표현만, 잠근 분석은 그대로)
    W, H = 1080, 470
    b = f'<rect width="{W}" height="{H}" fill="#fff"/>'
    b += t(40, 40, a.title, 18, 700)
    b += t(40, 64, L(f"{key} · {M['sessions']}세션 · {M['items']}문항 · 사람 단위 부트스트랩 {R['boot']}회 95% 구간 · 분석 계획은 응답 전에 sha256으로 잠금",
                     f"{'main analysis' if key == next(iter(R['analyses'])) else 'sensitivity analysis'} · {M['sessions']} sessions · {M['items']} items · person-level bootstrap, {R['boot']} draws, 95% interval · plan locked with sha256 before responses"), 12, 400, MUT)
    # (a) scores
    vals = [v for c in CONDS for v in sc[c]["ci95"]]
    lo, hi = min(vals + [0]) - 0.1, max(vals + [0]) + 0.1
    x0, x1, y0 = 200, 500, 120
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    b += t(40, 104, L("(a) 조건별 점수 (높을수록 더 골랐다)", "(a) Score by condition (higher = picked more)"), 14, 700)
    b += f'<line x1="{X(0):.1f}" y1="{y0 - 8}" x2="{X(0):.1f}" y2="{y0 + 5 * 52 - 20}" stroke="{LINE}" stroke-dasharray="4 3"/>'
    for i, c in enumerate(CONDS):
        y = y0 + 16 + i * 52
        est, (l, h) = sc[c]["log_worth"], sc[c]["ci95"]
        col = GRY if small else (ACC if c.startswith("J") else GRY)  # 결과가 아니라 조건 계열로 색을 정한다
        b += t(40, y + 5, c, 15, 700, col) + t(78, y + 5, (NAMES_EN if en else NAMES)[c], 12.5, 400, INK)
        b += f'<line x1="{X(l):.1f}" y1="{y}" x2="{X(h):.1f}" y2="{y}" stroke="{col}" stroke-width="3" stroke-linecap="round"/>'
        b += f'<circle cx="{X(est):.1f}" cy="{y}" r="7" fill="{col}"/>'
        b += t(x1 + 14, y + 5, f"{est:+.2f}", 12, 400, MUT)
    top = M.get("top", {})
    b += t(40, y0 + 5 * 52 + 22, L("1위 판정: 표본 부족", "Top rank: insufficient sample") if small else L(f"1위: {top.get('first', '?')} · 2위와 {top.get('verdict', '')}", f"Top: {top.get('first', '?')} · vs 2nd: {V(top.get('verdict', ''))}"), 12.5, 700, INK)
    # (b) contrasts
    cv = [v for k in CONTRASTS for v in ct[k]["ci95"]] + [0]
    lo2, hi2 = min(cv) - 0.1, max(cv) + 0.1
    u0, u1 = 700, 960
    U = lambda v: u0 + (v - lo2) / (hi2 - lo2) * (u1 - u0)
    b += t(600, 104, L("(b) 미리 정한 비교 (0보다 오른쪽 = 뒤 조건보다 더 골랐다)", "(b) Pre-registered contrasts (right of 0 = first picked more)"), 14, 700)
    b += f'<line x1="{U(0):.1f}" y1="{y0 - 8}" x2="{U(0):.1f}" y2="{y0 + 4 * 60 - 20}" stroke="{INK}" stroke-width="1"/>'
    for i, k in enumerate(CONTRASTS):
        y = y0 + 20 + i * 60
        d = ct[k]
        col = GRY if small else (ACC if d["verdict"] == "더 고른다" else (BAD if d["verdict"] == "덜 고른다" else GRY))
        b += t(600, y - 2, k.replace(" - ", " − "), 14, 700, INK) + t(600, y + 16, L(MEANS[k] + "의 효과", MEANS_EN[k]), 11.5, 400, MUT)
        b += f'<line x1="{U(d["ci95"][0]):.1f}" y1="{y}" x2="{U(d["ci95"][1]):.1f}" y2="{y}" stroke="{col}" stroke-width="3" stroke-linecap="round"/>'
        b += f'<circle cx="{U(d["est"]):.1f}" cy="{y}" r="7" fill="{col}"/>'
        b += t(u1 + 14, y + 5, L("표본 부족", "n too small") if small else V(d["verdict"]), 12.5, 700, col)
    b += t(40, H - 18, L("점수 = Plackett-Luce log worth(다섯 조건 평균 0). 판정: 95% 구간이 0을 넘지 않으면 \"구분 안 됨\". 사진 40장 고정, 결론은 이 사진들에 대해서까지.",
                         "Score = Plackett-Luce log worth (mean 0 across conditions). If the 95% interval crosses 0: \"no difference\". 40 photos fixed; conclusions hold for these photos only."), 11.5, 400, MUT)
    if M["sessions"] < 20:
        b += f'<rect x="590" y="{H - 62}" width="450" height="26" fill="none" stroke="#d0d7de"/>'
        b += t(600, H - 44, L(f"세션 {M['sessions']}개: 사람 단위 부트스트랩은 사람이 적으면 구간이 실제보다 좁아 판정하지 않는다.", f"{M['sessions']} sessions: with this few people the bootstrap interval is too narrow, so no verdict."), 11.5, 400, "#57606a")
    if a.fake:
        b += f'<text x="{W / 2}" y="{H / 2 + 20}" font-size="72" font-weight="700" fill="{BAD}" fill-opacity=".18" text-anchor="middle" transform="rotate(-12 {W / 2} {H / 2})">{L("가짜 응답 예시", "FAKE RESPONSES")}</text>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}" role="img" '
           f'aria-label="{L("조건별 점수와 미리 정한 비교 네 개의 95% 구간", "Scores by condition and 95% intervals of four pre-registered contrasts")}">{b}</svg>')
    open(a.out, "w", encoding="utf-8").write(svg)
    print("그림:", a.out)


if __name__ == "__main__":
    main()
