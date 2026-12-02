"""English versions of fig1-fig3 (structure, conditions, tone). No dependencies. Usage: python analysis/draw_diagrams_en.py"""
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures")
FONT = "-apple-system,'Segoe UI',Arial,'Pretendard','Noto Sans KR','Apple SD Gothic Neo','Malgun Gothic',sans-serif"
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
b += text(40, 40, "Humor structure (J family): from one photo to one caption", 18, 700, INK, "start")
b += text(40, 64, "Blue path = staged structure  ·  grey dashed = comparison conditions P, K  ·  yellow dashed = knowledge from human sense", 12.5, 400, MUT, "start")
cy = 320
b += f'<rect x="40" y="88" width="{W - 80}" height="64" fill="#ffffff" stroke="{LINE}"/>'
b += text(60, 112, "Baselines", 12, 700, MUT, "start")
b += text(150, 112, ["P   one generation from a plain instruction", "K   all the same knowledge in one prompt, one generation"], 12, 400, INK, "start")
b += box(40, cy - 45, 110, 90, "Input", ["1 photo"], stroke=MUT, fill="#ffffff")
b += box(W - 150, cy - 45, 110, 90, "Output", ["1 caption"], stroke=MUT, fill="#ffffff")
b += line(f"M95,{cy - 45} L95,{170} L{W - 95},{170} L{W - 95},{cy - 49}", "g", MUT, "5 4", 1.4)
X = [190, 345, 610, 790, 970]
b += box(X[0], cy - 55, 125, 110, "1. Obvious", ["8 per photo", "= list to avoid"])
lx, lw = X[1], 230
lenses = ["Character line", "Community voice", "Slang / meme", "Roast / comeback", "Absurd association", "Deadpan shrug", "Nonchalant"]
top = cy - 128
b += f'<rect x="{lx}" y="{top}" width="{lw}" height="272" fill="#ffffff" stroke="{ACC}" stroke-width="1"/>'
b += text(lx + lw / 2, top + 22, "2. Parallel lenses", 14, 700)
b += text(lx + lw / 2, top + 40, "5 ideas each, isolated sessions", 11.5, 400, MUT)
for i, l in enumerate(lenses):
    yy = top + 52 + i * 26
    b += f'<rect x="{lx + 14}" y="{yy}" width="{lw - 28}" height="21" fill="#fff" stroke="{LINE}"/>'
    b += text(lx + lw / 2, yy + 15, l, 12, 400)
yy = top + 52 + 7 * 26 + 4
b += f'<rect x="{lx + 14}" y="{yy}" width="{lw - 28}" height="21" fill="#fff" stroke="{MUT}" stroke-dasharray="3 2"/>'
b += text(lx + lw / 2, yy + 15, "Register switch (added in J3)", 12, 400, ACC)
b += box(X[2], cy - 55, 150, 110, "3. Bridge", ["2–3 ideas from", "different lenses meet", "J3: memo, no sentence"])
b += box(X[3], cy - 55, 150, 110, "4. Filter", ["drop overlap ≥ 0.5 with step 1", "block AI-sounding", "endings (regex)"])
b += box(X[4], cy - 55, 155, 110, "5. Tone layer", ["J: polish", "J2: caption voice", "J3: first wording"])
for x1, x2 in [(150, X[0]), (X[0] + 125, X[1]), (X[1] + lw, X[2]), (X[2] + 150, X[3]), (X[3] + 150, X[4]), (X[4] + 155, W - 150)]:
    b += line(f"M{x1},{cy} L{x2 - 4},{cy}")
mx = (X[4] + 155 + W - 150) / 2
b += text(mx, cy - 10, "6. Pick", 12, 700, ACC)
b += text(mx, cy + 22, "one", 11.5, 400, MUT)
b += line(f"M{X[0] + 62},{cy + 55} C{X[0] + 62},{cy + 215} {X[3] + 75},{cy + 215} {X[3] + 75},{cy + 59}", "a", ACC, "3 3", 1.3)
b += text(X[3] - 170, cy + 192, "dropped if it overlaps the obvious", 11.5, 400, ACC, "start")
ry = 585
res = [(X[1] + 27, "Slang / meme lexicon", "173 entries, hand-picked"),
       (X[2] + 40, "Real funny replies", "tone reference (private)"),
       (X[4] - 10, "Tone criteria", "1,450 sentences analysed")]
for x, t, s in res:
    b += box(x, ry, 175, 62, t, [s], stroke=RES, fill=RES_L, dash="5 3", tsize=13)
b += line(f"M{X[1] + 114},{ry} L{X[1] + 95},{top + 276}", "r", RES, "5 3", 1.3)
b += line(f"M{X[2] + 100},{ry} L{X[1] + 175},{top + 276}", "r", RES, "5 3", 1.3)
b += line(f"M{X[2] + 160},{ry} C{X[2] + 200},{ry - 60} {X[4] + 30},{cy + 120} {X[4] + 50},{cy + 59}", "r", RES, "5 3", 1.3)
b += line(f"M{X[4] + 100},{ry} L{X[4] + 100},{cy + 59}", "r", RES, "5 3", 1.3)
open(os.path.join(OUT, "fig1_pipeline_en.svg"), "w", encoding="utf-8").write(
    svg(W, H, b, y0=80, label="Humor structure pipeline: a photo goes through obvious reactions, seven parallel lenses, a bridge, a filter, a tone layer and a pick to become one caption"))

# ---------------- Figure 2: conditions ----------------
W2, H2 = 1190, 440
b = text(40, 40, "Five conditions: add one component at a time to isolate its effect", 18, 700, INK, "start")
b += text(40, 64, "Same 40 photos. Each item shows three conditions at random; people pick the funniest and the least funny (sources hidden)", 12.5, 400, MUT, "start")
cols = [["Knowledge", "(lexicon, examples, tone)"], ["Stages", "(steps 1–6)"], ["Tone layer", "(caption voice)"], ["Memo bridge", ""], ["Register lens", ""]]
rows = [("P", "Plain", [0, 0, 0, 0, 0]), ("K", "All at once", [1, 0, 0, 0, 0]), ("J", "Staged", [1, 1, 0, 0, 0]),
        ("J2", "+ tone layer", [1, 1, 1, 0, 0]), ("J3", "+ memo, register", [1, 1, 1, 1, 1])]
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
b += text(bx, y0 + 2, "What each contrast measures", 12, 700, INK, "start")
labs = ["K − P : does knowledge help?", "J − K : does staging help, same knowledge?", "J2 − J : does the tone layer help?", "J3 − J2 : does separating idea and wording help?"]
for i, l in enumerate(labs):
    ya, yb = y0 + 40 + i * rh + 23, y0 + 40 + (i + 1) * rh + 23
    b += f'<path d="M{bx},{ya} C{bx + 14},{ya} {bx + 14},{yb} {bx},{yb}" stroke="{MUT}" fill="none" stroke-width="1.3"/>'
    b += text(bx + 22, (ya + yb) / 2 + 4, l, 12.5, 400, INK, "start")
b += text(40, H2 - 22, "Analysis: Plackett–Luce ranking model, person-level bootstrap. Predictions and analysis plan locked with sha256 before any responses.", 12, 400, MUT, "start")
open(os.path.join(OUT, "fig2_conditions_en.svg"), "w", encoding="utf-8").write(
    svg(W2, H2, b, y0=78, y1=H2-36, label="Five conditions P, K, J, J2, J3 add knowledge, stages, tone layer, memo bridge and register lens one at a time; each difference measures one component"))

# ---------------- Figure 3: tone ----------------
W3, H3 = 1040, 440
b = text(40, 40, "Where the tone broke, and how it was fixed", 18, 700, INK, "start")
b += text(40, 64, "Share of Korean nominal endings (임·함·됨·옴·음·중), which read as an AI summarising rather than a person reacting (analysis/tone_stats.py). Photo set 1, 60 photos", 12, 400, MUT, "start")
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
    s += f'<text x="{px - 40}" y="{top_ + hgt / 2}" font-size="11.5" fill="{MUT}" text-anchor="middle" transform="rotate(-90 {px - 40} {top_ + hgt / 2})">nominal endings (% of captions)</text>'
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
b += bars(80, "(a) Nominal endings in final captions, by condition", cond, 48, 12, [G, G, BAD, ACC, ACC])
stage = [("1", 14.0, "obvious"), ("2", 18.5, "lenses"), ("3", 42.3, "bridge"), ("4", 41.7, "filter"), ("5", 36.5, "polish")]
b += bars(560, "(b) Nominal endings at each stage inside J", stage, 48, 12, [G, G, BAD, "#8c959f", "#8c959f"])
b += text(560 + 12 + 2 * 74 + 25, 128, "appears here", 11.5, 700, BAD)
b += text(40, H3 - 34, "Nominal endings jump from 18% to 42% at the 3. bridge; 5. polish, told to keep the meaning, only brings them down to 37%. J2 and J3, which handle tone separately, reach 0%.", 12, 400, MUT, "start")
b += text(40, H3 - 14, "J2's 0% may include some effect of the ending filter (BLOCK2). J3 was already 0.2% (1 of 480) before filtering.", 12, 400, MUT, "start")
open(os.path.join(OUT, "fig3_tone_en.svg"), "w", encoding="utf-8").write(
    svg(W3, H3, b, y0=88, y1=H3-50, label="Share of nominal endings. Final by condition: P 23.3%, K 20%, J 40%, J2 0%, J3 0%. By J stage: obvious 14%, lenses 18.5%, bridge 42.3%, filter 41.7%, polish 36.5%"))
print("ok")
