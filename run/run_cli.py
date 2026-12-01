"""웃음 구조 단계 실행기 (의존성 없음, Python 3.9+).

원래 프로젝트의 run_session(tools/joker_pipeline.py)과 같은 방식이다.
단계마다 빈 임시 폴더를 만들고 TASK.md와 입력 파일을 넣은 뒤, 지정한 CLI 에이전트를
그 폴더에서 한 번 실행한다. 에이전트가 out/<이름>.json을 쓰면 그것을 runs/ 폴더로 옮긴다.
단계끼리는 기억을 나누지 않는다 (세션 분리).

하위 명령
  stage         지시문 하나를 실행한다
  filter        규칙 필터 (정규식 BLOCK/BLOCK2, 뻔한 반응·기존 문장과의 겹침)
  merge-lenses  렌즈별 발상 파일을 하나로 합친다
  pick          고르기 결과(순번)를 후보와 합쳐 최종 pick 파일을 만든다
  blind         조건 이름을 가린 비교 파일과 정답 키를 만든다

stage는 runs/<run>/<저장 이름>/ (묶음이 여럿이면 chunk0, chunk1 ...)에 TASK.md, stdout.txt, stderr.txt,
meta.json(CLI 문자열, 모델, 상태, 종료 코드)과 out/ 사본, stage_report.json(실패 묶음, 빠진 id)을 남긴다.
세션이 하나라도 실패하면(출력 없음, JSON 오류, 시간 초과, CLI 실행 실패) 성공한 묶음만 합쳐 저장한 뒤 종료 코드 1로 끝난다.

예
  python run/run_cli.py stage --cli "claude -p --allowedTools Read Write Glob" \
      --prompt structure/J/01_obvious.md --run runs/2026-12-02_claude_J \
      --posts inputs/example_posts.json --file existing.json={} --save s1.json
"""
import argparse, json, os, random, re, shlex, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

INSTRUCTION = "TASK.md를 읽고 그대로 수행해라. 결과는 TASK.md가 말한 out/ 아래 파일로 저장해라."
POSTS_NOTE = ("> 이번 입력은 사진이 아니라 posts.json의 글(장면 설명)이다. 지시문에서 '사진(photos/)'이라고 한 곳은 "
              "posts.json의 해당 id 항목('what'이 장면, 'existing'이 이미 나온 문장)으로 읽어라. 출력의 키는 posts.json의 id를 쓴다.\n\n")

BLOCK = [r"습니다$", r"세요$", r"네요$", r"군요$", r"\.$", r"!$", r"중이다$", r"것 같다$", r"^결국", r"라는 것"]
BLOCK2 = BLOCK + [r"(임|함|됨|옴|음|중)$", r"이유\b", r"한 이유", r"라서 .*(함|임)$"]
BLOCKS = {"BLOCK": BLOCK, "BLOCK2": BLOCK2, "none": []}


def bigrams(s):
    s = re.sub(r"[\s.,!?…~'\"ㅋㅎ]", "", str(s))
    return {s[i:i + 2] for i in range(len(s) - 1)}


def sim(a, b):
    A, B = bigrams(a), bigrams(b)
    return 0 if not A or not B else len(A & B) / min(len(A), len(B))


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def dump(obj, p):
    os.makedirs(os.path.dirname(os.path.abspath(p)), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


def read_prompt(path):
    """지시문 파일에서 첫 '---' 줄 아래를 TASK로, 위쪽 메모에서 출력 파일 이름을 읽는다."""
    text = open(path, encoding="utf-8").read()
    head, sep, body = text.partition("\n---\n")
    if not sep:
        head, body = "", text
    m = re.search(r"out/([\w.\-]+\.json)", head) or re.search(r"out/([\w.\-]+\.json)", body)
    if not m:
        sys.exit(f"{path}: 출력 파일 이름(out/xxx.json)을 찾지 못했습니다")
    return body.strip() + "\n", m.group(1)


def file_arg(spec):
    """name=path 또는 name={json}"""
    name, _, val = spec.partition("=")
    if val.strip().startswith(("{", "[")):
        return name, json.loads(val)
    return name, load(val)


def subset(obj, ids):
    if isinstance(obj, dict) and ids and any(k in obj for k in ids):
        return {k: obj[k] for k in ids if k in obj}
    return obj


def _text(x):
    if x is None:
        return ""
    return x.decode("utf-8", "replace") if isinstance(x, bytes) else x


def _model_of(argv):
    for k, v in zip(argv, argv[1:]):
        if k in ("--model", "-m"):
            return v
    return ""


def run_once(cli, task, files, out_name, ids, photos_dir, posts, log_dir=None, timeout=3600):
    """세션 하나를 돌린다. (결과 또는 None, 상태 문자열)을 돌려준다.

    상태: ok / no_output / bad_json / timeout / cli_error.
    log_dir를 주면 TASK.md, stdout.txt, stderr.txt, meta.json(CLI 문자열, 모델, 상태, rc)을 남긴다.
    """
    d = tempfile.mkdtemp(prefix="hh_")
    argv = shlex.split(cli, posix=(os.name != "nt"))
    meta = {"cli": cli, "model": _model_of(argv), "instruction": INSTRUCTION, "ids": ids, "out": out_name}
    stdout = stderr = ""
    result, status = None, "ok"
    try:
        os.makedirs(os.path.join(d, "out"))
        if posts is not None:
            task = POSTS_NOTE + task
            files = dict(files, **{"posts.json": subset(posts, ids)})
        with open(os.path.join(d, "TASK.md"), "w", encoding="utf-8") as f:
            f.write(task)
        for fn, obj in files.items():
            dump(subset(obj, ids), os.path.join(d, fn))
        if photos_dir:
            os.makedirs(os.path.join(d, "photos"))
            for i in ids:
                for ext in (".jpg", ".jpeg", ".png", ".webp"):
                    p = os.path.join(photos_dir, i + ext)
                    if os.path.exists(p):
                        shutil.copy(p, os.path.join(d, "photos"))
                        break
        exe = shutil.which(argv[0]) or shutil.which(argv[0] + ".cmd") or argv[0]
        try:
            r = subprocess.run([exe] + argv[1:] + [INSTRUCTION], cwd=d, stdin=subprocess.DEVNULL,
                               capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
            stdout, stderr, meta["rc"] = r.stdout, r.stderr, r.returncode
        except subprocess.TimeoutExpired as e:
            stdout, stderr, status = _text(e.stdout), _text(e.stderr), "timeout"
            meta["rc"] = None
        except OSError as e:
            stderr, status = f"{type(e).__name__}: {e}", "cli_error"
            meta["rc"] = None
        if status == "ok":
            p = os.path.join(d, "out", out_name)
            if not os.path.exists(p):
                status = "no_output"
            else:
                try:
                    result = load(p)
                except ValueError as e:
                    status = "bad_json"
                    stderr += f"\n[run_cli] out/{out_name} JSON 읽기 실패: {e}"
        if status != "ok":
            sys.stderr.write(f"[실패] {out_name} {status} (rc={meta.get('rc')}, id {len(ids)}개)\n{stderr[-2000:]}\n")
        return result, status
    finally:
        meta["status"] = status
        if log_dir:
            os.makedirs(log_dir, exist_ok=True)
            with open(os.path.join(log_dir, "TASK.md"), "w", encoding="utf-8") as f:
                f.write(task)
            for name, txt in (("stdout.txt", stdout), ("stderr.txt", stderr)):
                with open(os.path.join(log_dir, name), "w", encoding="utf-8") as f:
                    f.write(txt or "")
            dump(meta, os.path.join(log_dir, "meta.json"))
            if os.path.isdir(os.path.join(d, "out")):
                shutil.copytree(os.path.join(d, "out"), os.path.join(log_dir, "out"), dirs_exist_ok=True)
        shutil.rmtree(d, ignore_errors=True)


def _covered(res):
    """결과가 다룬 id 집합. dict면 키, [{img: ...}] 목록이면 img."""
    if isinstance(res, dict):
        return set(res)
    if isinstance(res, list):
        return {x.get("img") for x in res if isinstance(x, dict) and x.get("img")}
    return set()


def cmd_stage(a):
    task, out_name = read_prompt(a.prompt)
    for v in a.var or []:
        k, _, val = v.partition("=")
        task = task.replace("{" + k + "}", val)
    files = dict(file_arg(s) for s in (a.file or []))
    posts = load(a.posts) if a.posts else None
    if a.ids:
        ids = a.ids.split(",")
    elif posts is not None:
        ids = list(posts)
    elif a.photos:
        ids = sorted(os.path.splitext(f)[0] for f in os.listdir(a.photos) if not f.startswith("."))
    else:
        ids = []
    groups = [ids[i::a.chunks] for i in range(a.chunks)] if a.chunks > 1 else [ids]
    groups = [g for g in groups if g] or [ids]
    stage_dir = os.path.join(a.run, os.path.splitext(a.save)[0])

    def one(kg):
        k, g = kg
        t = task.replace("{ids}", " ".join(g))
        log = os.path.join(stage_dir, f"chunk{k}") if len(groups) > 1 else stage_dir
        return run_once(a.cli, t, files, out_name, g, a.photos, posts, log_dir=log, timeout=a.timeout)

    with ThreadPoolExecutor(max(1, min(len(groups), a.parallel))) as ex:
        runs = list(ex.map(one, enumerate(groups)))
    good = [r for r, st in runs if st == "ok"]
    failed = [(k, st) for k, (r, st) in enumerate(runs) if st != "ok"]
    # 성공한 묶음만으로 형태를 정한다 (실패 묶음 때문에 목록 출력이 버려지지 않게)
    if good and all(isinstance(r, list) for r in good):
        merged = [x for r in good for x in r]
    else:
        merged = {}
        for r in good:
            if isinstance(r, dict):
                merged.update(r)
    missing = [i for i in ids if i not in _covered(merged)] if ids else []
    dump(merged, os.path.join(a.run, a.save))
    report = {"save": a.save, "chunks": len(groups), "failed_chunks": [{"chunk": k, "status": st, "ids": groups[k]} for k, st in failed],
              "missing_ids": missing, "n": len(merged)}
    dump(report, os.path.join(stage_dir, "stage_report.json"))
    print(f"{a.save}: {len(merged)}개 저장 → {os.path.join(a.run, a.save)} (기록: {stage_dir})")
    if failed:
        print(f"[실패] 묶음 {len(failed)}/{len(groups)}개 실패: " + ", ".join(f"chunk{k}={st}" for k, st in failed), file=sys.stderr)
    if missing:
        print(f"[빠짐] 결과에 없는 id {len(missing)}개: {' '.join(missing)}", file=sys.stderr)
    if failed:
        sys.exit(1)


POLITE = [r"습니다$", r"세요$"]


def cmd_filter(a):
    cands = load(a.cands)
    s1 = load(a.s1) if a.s1 else {}
    existing = load(a.existing) if a.existing else {}
    pats = [b for b in BLOCKS[a.block] if not (a.allow_polite and b in POLITE)]
    out, raw = {}, 0
    why = {"empty_or_dup": 0, "polite": 0, "block": 0, "sim": 0}
    for i, xs in cands.items():
        o = s1.get(i, {})
        base = (o.get("obvious", []) if isinstance(o, dict) else list(o))
        ex = existing.get(i, []) if isinstance(existing, dict) else []
        if isinstance(ex, dict) and "existing" in ex:
            ex = ex["existing"]
        if isinstance(ex, dict):
            ex = list(ex.values())
        base += [e.get("t", "") if isinstance(e, dict) else e for e in ex]
        if a.skip_short_refs > 0:
            # 알려진 문제: "기절"처럼 짧은 참고 문장은 묶음이 1~3개뿐이라 그 말이 든 후보가 모두 겹침 1.00이 된다
            base = [b for b in base if len(bigrams(b)) > a.skip_short_refs]
        keep, seen = [], set()
        for x in xs:
            raw += 1
            line = x if isinstance(x, str) else x.get(a.field, "")
            line = line.strip()
            if a.block != "none":
                line = re.sub(r"[.!]+$", "", line)
            if not line or line in seen:
                why["empty_or_dup"] += 1
                continue
            hit = [b for b in pats if re.search(b, line)]
            if hit:
                why["polite" if all(b in POLITE for b in hit) else "block"] += 1
                continue
            if a.sim < 1 and max([sim(line, b) for b in base] + [0]) >= a.sim:
                why["sim"] += 1
                continue
            seen.add(line)
            keep.append(line if isinstance(x, str) else dict(x, **{a.field: line}))
        out[i] = keep
    dump(out, a.out)
    print(f"필터 {raw} → {sum(len(v) for v in out.values())} "
          f"(빈 문장·중복 {why['empty_or_dup']}, 존댓말 끝맺음만 걸림 {why['polite']}, 그 밖의 정규식 {why['block']}, 겹침 {why['sim']})")


def cmd_merge(a):
    res = load(a.base) if a.base else {}
    for spec in a.lens:
        name, _, path = spec.partition("=")
        for i, ideas in load(path).items():
            res.setdefault(i, []).extend({"lens": name, "x": x} for x in ideas)
    dump(res, a.out)
    print(f"렌즈 합치기: {sum(len(v) for v in res.values())}개")


def cmd_pick(a):
    bad = []
    if a.from_list:
        r = load(a.from_list)
        out = {x["img"]: x["cap"] for x in r} if isinstance(r, list) else r
    else:
        cands, choice = load(a.cands), load(a.choice)
        out = {}
        for i, c in cands.items():
            if not c:
                continue
            ch = choice.get(i)
            k = ch.get("i") if isinstance(ch, dict) else ch
            try:
                k = int(k)
                ok = 0 <= k < len(c)
            except (TypeError, ValueError):
                ok = False
            if not ok:
                bad.append(i)
                print(f"[경고] {i}: 고르기 결과가 없거나 범위 밖입니다 ({ch!r}, 후보 {len(c)}개)", file=sys.stderr)
                if not a.fallback_first:
                    continue  # 조용히 0번을 고르지 않는다. 이 id는 pick에서 빠진다
                k = 0
            x = c[k]
            out[i] = {"cap": x.get("line", x) if isinstance(x, dict) else x,
                      "bridge": x.get("bridge", "") if isinstance(x, dict) else "",
                      "why": ch.get("why", "") if isinstance(ch, dict) else ""}
            if not ok:
                out[i]["fallback"] = "choice_missing: 0번 후보로 대신함"
    dump(out, a.out)
    print(f"pick {len(out)}개" + (f", 고르기 결과 없음·범위 밖 {len(bad)}개: {' '.join(bad)}" if bad else ""))
    if bad and not a.fallback_first:
        sys.exit(1)


def cmd_blind(a):
    rng = random.Random(a.seed)
    picks = {}
    for spec in a.pick:
        cond, _, path = spec.partition("=")
        picks[cond] = {i: (v["cap"] if isinstance(v, dict) else v) for i, v in load(path).items()
                       if (v.get("cap") if isinstance(v, dict) else v)}
    ids = sorted(set.intersection(*(set(p) for p in picks.values())))
    items, key = {}, {}
    for i in ids:
        conds = list(picks)
        rng.shuffle(conds)
        items[i] = {chr(65 + n): picks[c][i] for n, c in enumerate(conds)}
        key[i] = {chr(65 + n): c for n, c in enumerate(conds)}
    dump(items, a.out)
    dump(key, a.key)
    print(f"블라인드 {len(ids)}개 (정답 키는 따로: {a.key})")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("stage")
    s.add_argument("--cli", required=True, help='예: "claude -p --allowedTools Read Write Glob" 또는 "codex exec --full-auto --skip-git-repo-check"')
    s.add_argument("--prompt", required=True)
    s.add_argument("--run", required=True, help="runs/<날짜>_<모델>_<조건>")
    s.add_argument("--save", required=True, help="runs 폴더에 저장할 파일 이름")
    s.add_argument("--file", action="append", help="name=path 또는 name={json}. 임시 폴더에 name으로 들어간다")
    s.add_argument("--var", action="append", help="name=값. 지시문의 {name}을 바꾼다")
    s.add_argument("--posts", help="글 입력 (inputs/example_posts.json 형식)")
    s.add_argument("--photos", help="사진 입력 폴더 (<id>.jpg)")
    s.add_argument("--ids", help="쉼표로 구분한 id. 없으면 posts 또는 photos 전부")
    s.add_argument("--chunks", type=int, default=1, help="입력을 몇 묶음으로 나눠 세션을 나눌지 (원래 실행은 3)")
    s.add_argument("--parallel", type=int, default=3)
    s.add_argument("--timeout", type=int, default=3600)
    s.set_defaults(f=cmd_stage)
    f = sp.add_parser("filter")
    f.add_argument("--cands", required=True)
    f.add_argument("--out", required=True)
    f.add_argument("--block", choices=list(BLOCKS), default="none")
    f.add_argument("--s1")
    f.add_argument("--existing")
    f.add_argument("--sim", type=float, default=1.0, help="이 값 이상 겹치면 버림 (원래 0.5). 1이면 끔")
    f.add_argument("--field", default="line")
    f.add_argument("--skip-short-refs", dest="skip_short_refs", type=int, default=0,
                   help="글자 2개 묶음이 이 개수 이하인 짧은 참고 문장(뻔한 반응·기존 문장)은 겹침 비교에서 뺀다. 원래 실행은 0(끔). 권장 3")
    f.add_argument("--allow-polite", dest="allow_polite", action="store_true",
                   help="BLOCK/BLOCK2에서 습니다$·세요$ 두 규칙을 끈다 (J3 말투 바꾸기용). 원래 실행은 끄지 않음")
    f.set_defaults(f=cmd_filter)
    m = sp.add_parser("merge-lenses")
    m.add_argument("--lens", action="append", required=True, help="렌즈이름=파일")
    m.add_argument("--base", help="이미 합친 s2.json에 더할 때")
    m.add_argument("--out", required=True)
    m.set_defaults(f=cmd_merge)
    p = sp.add_parser("pick")
    p.add_argument("--cands")
    p.add_argument("--choice")
    p.add_argument("--from-list", dest="from_list", help="P처럼 [{img, cap}] 목록을 {id: 문장}으로")
    p.add_argument("--out", required=True)
    p.add_argument("--fallback-first", dest="fallback_first", action="store_true",
                   help="고르기 결과가 없을 때 0번 후보를 쓰고 fallback 표시를 남긴다. 없으면 그 id를 빼고 종료 코드 1")
    p.set_defaults(f=cmd_pick)
    b = sp.add_parser("blind")
    b.add_argument("--pick", action="append", required=True, help="조건=pick 파일")
    b.add_argument("--out", required=True)
    b.add_argument("--key", required=True)
    b.add_argument("--seed", type=int, default=0)
    b.set_defaults(f=cmd_blind)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
