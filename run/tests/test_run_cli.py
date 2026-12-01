"""run_cli.py의 stage·pick 실패 처리 시험 (가짜 CLI, 모델 호출 없음). 사용: python run/tests/test_run_cli.py"""
import json, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.join(os.path.dirname(HERE), "run_cli.py")
FAKE = os.path.join(HERE, "fake_cli.py").replace("\\", "/")
PY = "python" if shutil.which("python") else sys.executable


def call(*args):
    r = subprocess.run([sys.executable, RUN] + list(args), capture_output=True, text=True, encoding="utf-8",
                       env=dict(os.environ, PYTHONIOENCODING="utf-8"))
    return r.returncode, r.stdout + r.stderr


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def main():
    d = tempfile.mkdtemp(prefix="hh_test_")
    try:
        prompt = os.path.join(d, "prompt.md")
        with open(prompt, "w", encoding="utf-8") as f:
            f.write("# 시험\n- 출력: out/t.json\n---\n사진 {ids}마다 한 줄. 출력 out/t.json\n")
        posts = os.path.join(d, "posts.json")
        with open(posts, "w", encoding="utf-8") as f:
            json.dump({k: {"what": k, "existing": []} for k in "abcd"}, f)
        run = os.path.join(d, "runs")
        base = ["stage", "--prompt", prompt, "--run", run, "--posts", posts, "--chunks", "2"]
        fails = []

        def check(name, cond, out=""):
            print(("통과 " if cond else "실패 ") + name)
            if not cond:
                fails.append(name)
                print(out)

        # 1. 성공
        rc, out = call(*base, "--cli", f"{PY} {FAKE} ok", "--save", "ok.json")
        meta = load(os.path.join(run, "ok", "chunk0", "meta.json"))
        check("성공: 종료 코드 0, 4개", rc == 0 and len(load(os.path.join(run, "ok.json"))) == 4, out)
        check("성공: TASK.md·stdout·stderr·meta 저장, CLI 문자열 기록",
              all(os.path.exists(os.path.join(run, "ok", "chunk0", x)) for x in ("TASK.md", "stdout.txt", "stderr.txt"))
              and meta["cli"].endswith("fake_cli.py ok") and meta["status"] == "ok", out)
        # 2. 목록 출력에서 묶음 하나 실패: 성공한 묶음의 목록은 남아야 한다 (묶음: [a, c], [b, d])
        rc, out = call(*base, "--cli", f"{PY} {FAKE} list,fail:b", "--save", "part.json")
        got = load(os.path.join(run, "part.json"))
        rep = load(os.path.join(run, "part", "stage_report.json"))
        check("일부 실패: 종료 코드 1", rc == 1, out)
        check("일부 실패: 성공한 묶음의 목록 유지", isinstance(got, list) and sorted(x["img"] for x in got) == ["a", "c"], out)
        check("일부 실패: 빠진 id 보고", rep["missing_ids"] == ["b", "d"] and rep["failed_chunks"][0]["status"] == "no_output", out)
        # 3. 세션은 성공했지만 id 하나가 빠짐: 경고만, 종료 코드 0
        rc, out = call(*base, "--cli", f"{PY} {FAKE} omit:c", "--save", "omit.json")
        check("빠진 id: 경고와 기록", rc == 0 and "[빠짐]" in out and load(os.path.join(run, "omit", "stage_report.json"))["missing_ids"] == ["c"], out)
        # 4. 시간 초과
        rc, out = call(*base, "--cli", f"{PY} {FAKE} sleep:5", "--timeout", "1", "--save", "slow.json")
        check("시간 초과: 종료 코드 1, 상태 timeout", rc == 1 and load(os.path.join(run, "slow", "chunk0", "meta.json"))["status"] == "timeout", out)
        # 5. 깨진 JSON, 없는 CLI
        rc, out = call(*base, "--cli", f"{PY} {FAKE} badjson", "--save", "bad.json")
        check("깨진 JSON: 종료 코드 1", rc == 1 and load(os.path.join(run, "bad", "chunk1", "meta.json"))["status"] == "bad_json", out)
        rc, out = call(*base, "--cli", "no_such_cli_hh", "--save", "nocli.json")
        check("없는 CLI: 종료 코드 1", rc == 1, out)
        # 6. pick: 고르기 결과가 빠지면 0번을 조용히 고르지 않는다
        cands, choice = os.path.join(d, "c.json"), os.path.join(d, "s6.json")
        with open(cands, "w", encoding="utf-8") as f:
            json.dump({"a": [{"line": "a0"}, {"line": "a1"}], "b": [{"line": "b0"}, {"line": "b1"}], "c": [{"line": "c0"}]}, f)
        with open(choice, "w", encoding="utf-8") as f:
            json.dump({"a": {"i": 1, "why": "x"}, "c": {"i": 5}}, f)
        rc, out = call("pick", "--cands", cands, "--choice", choice, "--out", os.path.join(d, "p.json"))
        p = load(os.path.join(d, "p.json"))
        check("pick: 빠짐·범위 밖은 제외, 종료 코드 1", rc == 1 and list(p) == ["a"] and p["a"]["cap"] == "a1", out)
        rc, out = call("pick", "--cands", cands, "--choice", choice, "--out", os.path.join(d, "p2.json"), "--fallback-first")
        p = load(os.path.join(d, "p2.json"))
        check("pick --fallback-first: 0번 + 표시", rc == 0 and p["b"]["cap"] == "b0" and "fallback" in p["b"] and "fallback" not in p["a"], out)
        print("\n모두 통과" if not fails else f"\n실패 {len(fails)}개")
        return 1 if fails else 0
    finally:
        shutil.rmtree(d, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
