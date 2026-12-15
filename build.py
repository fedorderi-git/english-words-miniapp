#!/usr/bin/env python3
"""Inline data/words.json into src/app.html -> index.html (single-file mini app)."""
import json, pathlib, datetime

root = pathlib.Path(__file__).parent
data = json.loads((root / "data" / "words.json").read_text(encoding="utf-8"))

# sanity checks
ids = [w["id"] for w in data["words"]]
assert len(ids) == len(set(ids)), "duplicate word ids"
topic_ids = {t["id"] for t in data["topics"]}
for w in data["words"]:
    assert w["topic"] in topic_ids, f"unknown topic {w['topic']} in {w['id']}"
    for a in w.get("also", []):
        assert a in topic_ids, f"unknown also-topic {a} in {w['id']}"
    assert w.get("term") and w.get("def"), f"missing term/def in {w['id']}"

payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</script", "<\\/script")
html = (root / "src" / "app.html").read_text(encoding="utf-8").replace("__DATA__", payload)
(root / "index.html").write_text(html, encoding="utf-8")
print(f"index.html built: {len(data['words'])} words, {len(data['topics'])} topics, {len(data['texts'])} texts, updated {data['updated']}")
