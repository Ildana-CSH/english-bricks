"""progress.json을 읽어 index.html을 만든다. 여기 있는 것은 모두 공개된다. 이름과 사진은 넣지 않는다."""
import json
from pathlib import Path

HERE = Path(__file__).parent
KEEP = ("book", "subject", "label", "level", "status", "titles", "done", "hw", "check")
LOG = ("date", "book", "unit", "checked", "right", "note", "wrong", "unclear", "blank", "words")


def save(data, here=HERE):
    """공개해도 되는 항목만 골라 저장하고 페이지를 만든다."""
    data = {"updated": data["updated"], "goal": data["goal"], "books": [{k: b[k] for k in KEEP if k in b} for b in data["books"]],
            "todo": [{k: x[k] for k in ("id", "date", "book", "unit", "what", "pages", "other") if k in x} for x in data.get("todo", [])],
            "left": [{k: x[k] for k in ("book", "unit", "text")} for x in data.get("left", [])],
            "log": [{k: x[k] for k in LOG if k in x} for x in data.get("log", [])[-60:]]}
    (here / "progress.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    safe = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    (here / "index.html").write_text((HERE / "template.html").read_text().replace("/*DATA*/null", safe))


if __name__ == "__main__":
    save(json.loads((HERE / "progress.json").read_text()))
