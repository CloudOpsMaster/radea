"""Index every published section against its source digest and bounded release evidence."""

import hashlib
import json
import re
import sys
from pathlib import Path

index = json.loads(Path("evidence/articles.json").read_text())
base = Path(sys.argv[1])
lines = [
    "# Technical review register",
    "",
    "Every section is indexed against the local source matching the publication inventory. "
    "Line ranges refer to the English Markdown sources. Each acceptance test covers a bounded "
    "behavior. Additional section claims require explicit acceptance. A command example is never "
    "executed during ingestion. Counts are a reading aid, not a compliance percentage.",
]
register = []
for key, record in sorted(index.items()):
    filename = record["url"].rstrip("/").split("/")[-1] + ".md"
    raw = (base / filename).read_bytes()
    if hashlib.sha256(raw).hexdigest() != record["local_sha256"]:
        raise ValueError(f"Reconcile changed source {key}")
    body = raw.decode().splitlines()
    start = [i for i, s in enumerate(body) if s.startswith("## ")]
    if not start:
        raise ValueError(key)
    lab = Path(f"labs/{key}.md").read_text()
    result = lab.split("**Expected result.** ")[1].splitlines()[0]
    lines += [
        "",
        f"## [{key} · {lab.splitlines()[0].split(' · ', 1)[-1]}]({record['url']})",
        "",
        f"[Bounded test](../labs/{key}.md) — {result}",
        "",
        "| Source lines | Section | Review boundary |",
        "|---|---|---|",
    ]
    for i, lo in enumerate(start):
        end = start[i + 1] if i + 1 < len(start) else len(body)
        name = body[lo][3:].strip()
        chunk = body[lo + 1 : end]
        if name.lower() in {"further reading", "references"}:
            boundary = "Reference material"
        elif any(s.startswith("```") for s in chunk):
            boundary = "Verify examples and prerequisites separately"
        elif re.search(r"approval|owner|authoriz|privilege", " ".join(chunk), re.I):
            boundary = "Confirm permissions and human approval"
        else:
            boundary = "Review additional claims against the bounded test"
        lines.append(f"| {lo + 1}–{end} | " + name.replace("|", " / ") + " | " + boundary + " |")
        register.append(dict(article=key, lines=[lo + 1, end], section=name, review=boundary))
if len(index) != 80 or len(register) < 80:
    raise ValueError("Incomplete inventory")
Path("docs/article-review.md").write_text("\n".join(lines) + "\n")
Path("evidence/sections.json").write_text(json.dumps(register, indent=2))
print(len(index), len(register))
