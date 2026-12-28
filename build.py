"""progress.json을 읽어 index.html(보는 페이지)과 README.md(GPT가 읽는 글)를 만든다.  실행: python3 build.py"""
import json
from pathlib import Path
here = Path(__file__).parent
data = json.loads((here / "progress.json").read_text())
safe = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
(here / "index.html").write_text((here / "template.html").read_text().replace("/*DATA*/null", safe))
WORD = {"done": "공부했음", "now": "공부 중", "next": "아직"}
out = ["# 영어 진도", "", f"마지막 수정: {data['updated']}", "", "## 지금 공부 중", ""]
for b in (b for b in data["books"] if b["status"] == "now"):
    d, t = b.get("done_units", []), b.get("titles", [])
    nxt = next((i for i in range(1, len(t) + 1) if i not in d), None)
    out.append(f"- {b['subject']}: {b['book']}" + (f", 끝낸 유닛 {', '.join(map(str, d))}" if d else "") + (f", 다음은 Unit {nxt} {t[nxt-1]}" if nxt else ""))
out += ["", "## 최근 숙제", ""] + ([f"- {x['date']} {x['book']} Unit {x['unit']}: {x['note']}" for x in data["log"][-20:][::-1]] or ["- 아직 없음"])
for s in ("리딩", "리딩 논픽션", "리스닝", "라이팅"):
    out += ["", f"## {s}", ""] + [f"- {b['book']}: {WORD[b['status']]}" + (" (확인 필요)" if b.get("check") else "") for b in data["books"] if b["subject"] == s]
(here / "README.md").write_text("\n".join(out) + "\n")
