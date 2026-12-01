"""run_cli.py 시험용 가짜 CLI 에이전트. 모델을 부르지 않는다.

사용: python run/tests/fake_cli.py <모드> <지시 한 줄>
  ok          posts.json의 id마다 {"id": ["가짜 문장"]}을 out/<이름>.json에 쓴다
  list        [{"img": id, "cap": "가짜 문장"}] 목록으로 쓴다 (P 조건 모양)
  fail:<id>   posts.json에 그 id가 있으면 아무것도 쓰지 않고 종료 코드 1 (묶음 일부 실패 흉내)
  omit:<id>   그 id만 빼고 쓴다 (세션은 성공했지만 결과가 빠진 경우)
  sleep:<초>  그만큼 기다린 뒤 쓴다 (시간 초과 흉내)
  badjson     깨진 JSON을 쓴다
모드는 쉼표로 이을 수 있다 (예: list,fail:b).
"""
import json, os, re, sys, time

modes = sys.argv[1].split(",")
task = open("TASK.md", encoding="utf-8").read()
out = re.search(r"out/([\w.\-]+\.json)", task).group(1)
ids = list(json.load(open("posts.json", encoding="utf-8"))) if os.path.exists("posts.json") else []
print(f"fake_cli: modes={modes} ids={ids}")
for m in modes:
    if m.startswith("fail:") and m[5:] in ids:
        print("fake_cli: 일부러 실패", file=sys.stderr)
        sys.exit(1)
    if m.startswith("sleep:"):
        time.sleep(float(m[6:]))
keep = [i for i in ids if not any(m == "omit:" + i for m in modes)]
with open(os.path.join("out", out), "w", encoding="utf-8") as f:
    if "badjson" in modes:
        f.write("{깨진")
    elif "list" in modes:
        json.dump([{"img": i, "cap": f"가짜 {i}"} for i in keep], f, ensure_ascii=False)
    else:
        json.dump({i: [f"가짜 {i}"] for i in keep}, f, ensure_ascii=False)
