"""잠금 파일(.lock)의 sha256과 이 저장소 파일을 맞춰 본다.

잠금 파일에는 원래 프로젝트의 경로가 적혀 있다. 아래 MAP으로 이 저장소 경로로 바꿔 계산한다.
이 저장소에 넣지 않은 파일(사람이 쓴 예시, 원래 코드 등)은 "이 저장소에 없음"으로 표시된다.
줄바꿈: 원래 잠금은 대부분 Windows 작업 폴더(CRLF)에서 계산했다. git은 저장소에 LF로 넣고, 꺼낼 때
core.autocrlf 설정에 따라 LF 또는 CRLF로 바꾼다. 그래서 파일마다 세 가지 해시를 계산해 하나라도 맞으면 일치로 본다.
  그대로   지금 디스크의 바이트 그대로
  LF       CRLF를 LF로 바꾼 바이트
  CRLF     LF로 바꾼 뒤 다시 모든 줄바꿈을 CRLF로 바꾼 바이트
어느 형태로 맞았는지 함께 찍는다. 그래서 LF로 받든 CRLF로 받든 일치 개수는 같다.
사용: python data/plan/verify_locks.py
"""
import glob, hashlib, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAP = {
    "data/joker_lexicon_current.json": "data/lexicon/joker_lexicon_current.json",
    "data/photo_set2.json": "data/photo_set2.json",
    "data/htype_pool.json": "data/outputs/set1/pool_7conditions.json",
    "data/htype_labels.json": "data/labels/htype_labels.json",
    "data/htype_labels_v1.json": "data/labels/htype_labels_v1.json",
    "data/htype_labels_set2.json": "data/labels/htype_labels_set2.json",
    "data/htype_label_key.json": "data/labels/htype_label_key.json",
    "data/htype_label2_key.json": "data/labels/htype_label2_key.json",
    "data/htype_label_set2_key.json": "data/labels/htype_label_set2_key.json",
    "data/htype_label2_task.md": "data/labels/htype_label2_task.md",
    "analysis/pl_bootstrap.py": "analysis/pl_bootstrap.py",  # analysis.lock (수정 21-3)
    "tools/pl_bootstrap.py": "analysis/pl_bootstrap.py",     # 원래 저장소 analysis_plan.lock의 같은 해시
}
for sub, folder in (("joker_J/", "set1/"), ("joker_J_set2/", "set2/")):
    for p in glob.glob(os.path.join(ROOT, "data/outputs", folder, "*.json")):
        MAP["data/" + sub + os.path.basename(p)] = "data/outputs/" + folder + os.path.basename(p)


# 공개본을 만들면서 고친 파일 (data/README.md "공개본에서 고친 것" 참고)
EDITED = {"data/lexicon/joker_lexicon_current.json", "data/outputs/set2/J3_pick.json", "data/outputs/set2/P_pick.json",
          "data/outputs/set2/J2_s5.json", "data/outputs/set2/J3_memo.json", "data/outputs/set2/s2.json",
          "data/outputs/set2/s3.json", "data/outputs/set2/s4_keep.json", "data/outputs/set2/s5.json"}


def shas(p):
    """(그대로, LF, CRLF) 세 가지 sha256"""
    with open(p, "rb") as f:
        raw = f.read()
    lf = raw.replace(b"\r\n", b"\n")
    crlf = lf.replace(b"\n", b"\r\n")
    return {"그대로": hashlib.sha256(raw).hexdigest(), "LF": hashlib.sha256(lf).hexdigest(),
            "CRLF": hashlib.sha256(crlf).hexdigest()}


ok = bad = hidden = 0
forms = {}
for lock in sorted(glob.glob(os.path.join(ROOT, "data/plan/*.lock"))):
    for line in open(lock, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#") or " *" not in line:
            continue
        digest, path = line.split(" *", 1)
        local = MAP.get(path)
        name = os.path.basename(lock)
        if path == "data/analysis_plan.md":
            hidden += 1
            print(f"{name:22s} 비교 안 함  {path} (공개본은 세션 id 두 개를 가려 해시가 다르다)")
            continue
        if not local or not os.path.exists(os.path.join(ROOT, local)):
            hidden += 1
            print(f"{name:22s} 이 저장소에 없음  {path}")
            continue
        hs = shas(os.path.join(ROOT, local))
        hit = [k for k in ("그대로", "LF", "CRLF") if hs[k] == digest]
        same = bool(hit)
        if same:
            ok += 1
            form = "LF" if "LF" in hit else "CRLF"  # 원래 파일의 줄바꿈 형태 (줄바꿈이 없는 파일은 LF로 셈)
            if hs["LF"] == hs["CRLF"]:
                form = "줄바꿈 없음"
            forms[form] = forms.get(form, 0) + 1
        else:
            bad += 1
        note = f"일치({'/'.join(hit)})" if same else ("공개본에서 고침" if local in EDITED else "다름(이전 판 해시)")
        print(f"{name:22s} {note}  {path} -> {local}")
print(f"\n일치 {ok}, 다름 {bad}, 비교 못 함 {hidden}")
print("일치한 파일의 원래 줄바꿈 형태: " + ", ".join(f"{k} {v}" for k, v in sorted(forms.items())))
print("같은 파일이 여러 번 잠긴 경우(수정 후 다시 잠금) 마지막 해시만 지금 파일과 맞는다.")
