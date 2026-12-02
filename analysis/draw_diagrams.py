"""README 그림 fig1~fig3(구조, 조건, 말투)을 그린다. 의존성 없음. 사용: python analysis/draw_diagrams.py"""
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures")
FONT = "'Pretendard','Noto Sans KR','Apple SD Gothic Neo','Malgun Gothic',sans-serif"
INK, MUT, LINE, BG = "#1f2328", "#59636e", "#d0d7de", "#ffffff"
ACC, ACC_L = "#24292f", "#ffffff"
RES, RES_L = "#8c959f", "#ffffff"
BAD = "#24292f"


def svg(w, h, body, label, y0=0, y1=None):
    y1 = h if y1 is None else y1
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {y0} {w} {y1 - y0}" width="{w}" height="{y1 - y0}" '
            f'font-family="{FONT}" role="img" aria-label="{label}">'
            '<defs>'
            f'<marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{ACC}"/></marker>'
            f'<marker id="g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{MUT}"/></marker>'
            f'<marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{RES}"/></marker>'
            '</defs>'
            f'<rect width="{w}" height="{h}" fill="{BG}"/>{body}</svg>')


def text(x, y, lines, size=13, weight=400, fill=INK, anchor="middle", lh=1.35):
    if isinstance(lines, str):
        lines = [lines]
    s = f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">'
    for i, l in enumerate(lines):
        s += f'<tspan x="{x}" dy="{0 if i == 0 else size * lh:.1f}">{l}</tspan>'
    return s + "</text>"


def box(x, y, w, h, title, sub=(), stroke=ACC, fill=ACC_L, dash=None, tsize=14):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    block = tsize + len(sub) * 11.5 * 1.35 + (6 if sub else 0)
    ty = y + (h - block) / 2 + tsize * 0.85
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="1"{d}/>'
    s += text(x + w / 2, ty, title, tsize, 700)
    if sub:
        s += text(x + w / 2, ty + tsize * 0.4 + 15, list(sub), 11.5, 400, MUT)
    return s


def line(dd, m="a", col=ACC, dash=None, w=1.2):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{dd}" stroke="{col}" stroke-width="{w}" fill="none" marker-end="url(#{m})"{d}/>'


# ---------------- Figure 1: pipeline ----------------
W, H = 1400, 680
b = ""
b += text(40, 40, "웃음 구조 (조건 J 계열): 사진 한 장이 제목 한 줄이 되기까지", 18, 700, INK, "start")
b += text(40, 64, "파란 길 = 다단계 구조  ·  회색 점선 = 비교 조건 P·K  ·  노란 점선 = 사람 감각에서 온 지식", 12.5, 400, MUT, "start")
cy = 320
b += f'<rect x="40" y="88" width="{W - 80}" height="64" fill="#ffffff" stroke="{LINE}"/>'
b += text(60, 112, "비교 조건", 12, 700, MUT, "start")
b += text(150, 112, ["P   기본 지시로 1회 생성", "K   같은 지식 전부를 프롬프트 하나에 넣고 1회 생성"], 12, 400, INK, "start")
b += box(40, cy - 45, 110, 90, "입력", ["사진 1장"], stroke=MUT, fill="#ffffff")
b += box(W - 150, cy - 45, 110, 90, "출력", ["제목 1줄"], stroke=MUT, fill="#ffffff")
b += line(f"M95,{cy - 45} L95,{170} L{W - 95},{170} L{W - 95},{cy - 49}", "g", MUT, "5 4", 1.4)
X = [190, 345, 610, 790, 970]
b += box(X[0], cy - 55, 125, 110, "1. 뻔한 반응", ["사진마다 8개", "= 피해야 할 목록"])
lx, lw = X[1], 230
lenses = ["등장인물의 한마디", "커뮤니티 결", "어휘·밈 갖다 대기", "까기·받아치기", "엉뚱한 연상", "무심한 한마디", "태연하게 말하기"]
top = cy - 128
b += f'<rect x="{lx}" y="{top}" width="{lw}" height="272" fill="#ffffff" stroke="{ACC}" stroke-width="1"/>'
b += text(lx + lw / 2, top + 22, "2. 동시 발상", 14, 700)
b += text(lx + lw / 2, top + 40, "렌즈마다 따로, 서로 안 보고 5개씩", 11.5, 400, MUT)
for i, l in enumerate(lenses):
    yy = top + 52 + i * 26
    b += f'<rect x="{lx + 14}" y="{yy}" width="{lw - 28}" height="21" fill="#fff" stroke="{LINE}"/>'
    b += text(lx + lw / 2, yy + 15, l, 12, 400)
yy = top + 52 + 7 * 26 + 4
b += f'<rect x="{lx + 14}" y="{yy}" width="{lw - 28}" height="21" fill="#fff" stroke="{MUT}" stroke-dasharray="3 2"/>'
b += text(lx + lw / 2, yy + 15, "말투 바꾸기 (J3에서 추가)", 12, 400, ACC)
b += box(X[2], cy - 55, 150, 110, "3. 다리 놓기", ["다른 렌즈 2~3개를", "한 점에서 만나게", "J3: 문장 대신 메모만"])
b += box(X[3], cy - 55, 150, 110, "4. 거르기", ["1단계와 겹침 0.5 이상 제거", "AI 말투 끝맺음 차단", "(~네요, ~것 같다 …)"])
b += box(X[4], cy - 55, 155, 110, "5. 말투 층", ["J: 다듬기", "J2: 제목 자리 말투", "J3: 메모를 처음 문장으로"])
for x1, x2 in [(150, X[0]), (X[0] + 125, X[1]), (X[1] + lw, X[2]), (X[2] + 150, X[3]), (X[3] + 150, X[4]), (X[4] + 155, W - 150)]:
    b += line(f"M{x1},{cy} L{x2 - 4},{cy}")
mx = (X[4] + 155 + W - 150) / 2
b += text(mx, cy - 10, "6. 고르기", 12, 700, ACC)
b += text(mx, cy + 22, "1개", 11.5, 400, MUT)
b += line(f"M{X[0] + 62},{cy + 55} C{X[0] + 62},{cy + 215} {X[3] + 75},{cy + 215} {X[3] + 75},{cy + 59}", "a", ACC, "3 3", 1.3)
b += text(X[3] - 170, cy + 192, "뻔한 반응과 겹치면 탈락", 11.5, 400, ACC, "start")
ry = 585
res = [(X[1] + 27, "웃음 어휘·밈 사전", "본인이 고른 173개 항목"),
       (X[2] + 40, "실제 웃음 댓글 예시", "말투 결만 참고 (비공개)"),
       (X[4] - 10, "말투 기준", "출처별 1,450문장 분석")]
for x, t, s in res:
    b += box(x, ry, 175, 62, t, [s], stroke=RES, fill=RES_L, dash="5 3", tsize=13)
b += line(f"M{X[1] + 114},{ry} L{X[1] + 95},{top + 276}", "r", RES, "5 3", 1.3)
b += line(f"M{X[2] + 100},{ry} L{X[1] + 175},{top + 276}", "r", RES, "5 3", 1.3)
b += line(f"M{X[2] + 160},{ry} C{X[2] + 200},{ry - 60} {X[4] + 30},{cy + 120} {X[4] + 50},{cy + 59}", "r", RES, "5 3", 1.3)
b += line(f"M{X[4] + 100},{ry} L{X[4] + 100},{cy + 59}", "r", RES, "5 3", 1.3)
open(os.path.join(OUT, "fig1_pipeline.svg"), "w", encoding="utf-8").write(
    svg(W, H, b, y0=80, label="웃음 구조 파이프라인: 입력 사진에서 뻔한 반응, 렌즈 7개 동시 발상, 다리 놓기, 거르기, 말투 층, 고르기를 거쳐 제목 한 줄이 나온다"))

# ---------------- Figure 2: conditions ----------------
W2, H2 = 1190, 440
b = text(40, 40, "다섯 조건: 하나씩 더해 가며 무엇이 효과인지 가르는 설계", 18, 700, INK, "start")
b += text(40, 64, "같은 사진 40장. 문항마다 세 조건을 무작위로 보여 주고 가장 재밌는 것과 가장 별로인 것을 고르게 함 (출처 숨김)", 12.5, 400, MUT, "start")
cols = [["20대 지식", "(사전·예시·말투 기준)"], ["다단계 발상", "(1~6단계)"], ["말투 층", "(제목 자리)"], ["메모 다리", ""], ["말투 렌즈", ""]]
rows = [("P", "기본 지시", [0, 0, 0, 0, 0]), ("K", "지식 한 번에", [1, 0, 0, 0, 0]), ("J", "다단계 구조", [1, 1, 0, 0, 0]),
        ("J2", "+ 말투 층", [1, 1, 1, 0, 0]), ("J3", "+ 메모·말투 렌즈", [1, 1, 1, 1, 1])]
x0, y0, cw, rh = 240, 100, 118, 52
for j, c in enumerate(cols):
    b += text(x0 + j * cw + cw / 2, y0 + 2, c, 12, 700, INK)
for i, (k, name, v) in enumerate(rows):
    y = y0 + 40 + i * rh
    b += f'<rect x="40" y="{y}" width="{x0 - 50 + len(cols) * cw}" height="{rh - 6}" fill="{"#f6f8fa" if i % 2 else "#ffffff"}"/>'
    b += text(60, y + 30, k, 16, 700, INK, "start")
    b += text(105, y + 29, name, 13, 400, INK, "start")
    for j, on in enumerate(v):
        cx = x0 + j * cw + cw / 2
        b += (f'<circle cx="{cx}" cy="{y + 23}" r="8" fill="{ACC}"/>' if on else
              f'<circle cx="{cx}" cy="{y + 23}" r="8" fill="none" stroke="{LINE}" stroke-width="1.6"/>')
bx = x0 + len(cols) * cw + 30
b += text(bx, y0 + 2, "차이가 재는 것", 12, 700, INK, "start")
labs = ["K − P : 지식을 주면 나아지나", "J − K : 같은 지식에서 구조가 효과 있나", "J2 − J : 말투 층이 효과 있나", "J3 − J2 : 생각과 말을 나누면 나아지나"]
for i, l in enumerate(labs):
    ya, yb = y0 + 40 + i * rh + 23, y0 + 40 + (i + 1) * rh + 23
    b += f'<path d="M{bx},{ya} C{bx + 14},{ya} {bx + 14},{yb} {bx},{yb}" stroke="{MUT}" fill="none" stroke-width="1.3"/>'
    b += text(bx + 22, (ya + yb) / 2 + 4, l, 12.5, 400, INK, "start")
b += text(40, H2 - 22, "분석: Plackett–Luce 순위 모형, 사람 단위 부트스트랩. 예측과 분석 계획은 응답을 받기 전에 sha256으로 잠금.", 12, 400, MUT, "start")
open(os.path.join(OUT, "fig2_conditions.svg"), "w", encoding="utf-8").write(
    svg(W2, H2, b, y0=78, y1=H2-36, label="다섯 조건 P, K, J, J2, J3가 지식, 다단계 발상, 말투 층, 메모 다리, 말투 렌즈를 하나씩 더하며 각 차이가 무엇을 재는지 보여 준다"))

# ---------------- Figure 3: tone ----------------
W3, H3 = 1040, 440
b = text(40, 40, "말투가 어디서 무너지고 어떻게 고쳐졌나", 18, 700, INK, "start")
b += text(40, 64, "명사형 종결 비율: 끝의 기호·ㅋ를 떼고 마지막 글자가 임·함·됨·옴·음·중이면 명사형 (analysis/tone_stats.py). 1차 사진 60장", 12, 400, MUT, "start")
def bars(px, title, data, vmax, step, colors):
    s = text(px - 30, 108, title, 14, 700, INK, "start")
    bw, gap, top_, hgt = 50, 24, 134, 200
    base = top_ + hgt
    n = len(data)
    for t in range(0, vmax + 1, step):
        yy = base - t / vmax * hgt
        s += f'<line x1="{px}" y1="{yy:.1f}" x2="{px + n * (bw + gap)}" y2="{yy:.1f}" stroke="{LINE}" stroke-width=".8"/>'
        s += text(px - 8, yy + 4, f"{t}", 11, 400, MUT, "end")
    s += f'<line x1="{px}" y1="{base}" x2="{px + n * (bw + gap)}" y2="{base}" stroke="{INK}" stroke-width="1"/>'
    s += f'<text x="{px - 40}" y="{top_ + hgt / 2}" font-size="11.5" fill="{MUT}" text-anchor="middle" transform="rotate(-90 {px - 40} {top_ + hgt / 2})">명사형 끝맺음 비율 (%)</text>'
    for i, (lab, v, sub) in enumerate(data):
        x = px + 12 + i * (bw + gap)
        hh = v / vmax * hgt
        if hh > 0:
            s += f'<rect x="{x}" y="{base - hh:.1f}" width="{bw}" height="{hh:.1f}" fill="{colors[i]}"/>'
        s += text(x + bw / 2, base - hh - 7, f"{v:g}%", 12, 700, INK)
        s += text(x + bw / 2, base + 19, lab, 12.5, 700, INK)
        if sub:
            s += text(x + bw / 2, base + 35, sub, 10.5, 400, MUT)
    return s
G = "#c4c9cf"
cond = [("P", 23.3, ""), ("K", 20.0, ""), ("J", 40.0, ""), ("J2", 0, ""), ("J3", 0, "")]
b += bars(80, "(a) 조건별 최종 제목: 명사형 끝맺음 비율", cond, 48, 12, [G, G, BAD, ACC, ACC])
stage = [("1", 14.0, "뻔한 반응"), ("2", 18.5, "렌즈 발상"), ("3", 42.3, "다리"), ("4", 41.7, "거르기"), ("5", 36.5, "다듬기")]
b += bars(560, "(b) J 단계별 명사형 끝맺음 비율", stage, 48, 12, [G, G, BAD, "#8c959f", "#8c959f"])
b += text(560 + 12 + 2 * 74 + 25, 128, "여기서 생김", 11.5, 700, BAD)
b += text(40, H3 - 34, "명사형은 3. 다리 단계에서 18% → 42%로 뛰고, 5. 다듬기가 뜻을 지키느라 37%까지만 내린다. 말투를 따로 다룬 J2·J3는 0%.", 12, 400, MUT, "start")
b += text(40, H3 - 14, "J2의 0%에는 금지 끝맺음 필터(BLOCK2) 효과도 섞여 있다. J3는 필터 전에도 0.2%(480개 중 1개).", 12, 400, MUT, "start")
open(os.path.join(OUT, "fig3_tone.svg"), "w", encoding="utf-8").write(
    svg(W3, H3, b, y0=88, y1=H3-50, label="명사형 종결 비율. 조건별 최종: P 23.3%, K 20%, J 40%, J2 0%, J3 0%. J 단계별: 뻔한 반응 14%, 렌즈 발상 18.5%, 다리 42.3%, 거르기 41.7%, 다듬기 36.5%"))
print("ok")
