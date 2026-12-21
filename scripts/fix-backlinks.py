"""Fix missing reverse links: for every page A whose ## Related block links to B,
ensure B's ## Related block links back to A."""
import re, pathlib
from collections import defaultdict

WIKI = pathlib.Path(__file__).parent.parent / "wiki"
SKIP = {"index", "overview", "conventions", "log"}

pages = {}
for p in WIKI.rglob("*.md"):
    if p.stem in SKIP:
        continue
    pages[p.stem] = p

related = {}
for stem, p in pages.items():
    text = p.read_text(encoding="utf-8")
    m = re.search(r"^## Related\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    rel_block = m.group(1) if m else ""
    related[stem] = set(re.findall(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]", rel_block))

added = defaultdict(list)
no_block = []
for stem, rel in related.items():
    for target in sorted(rel):
        if target not in pages:
            continue
        if stem in related[target]:
            continue
        tp = pages[target]
        text = tp.read_text(encoding="utf-8")
        m = re.search(r"^## Related\s*$", text, re.M)
        if not m:
            no_block.append((target, stem))
            continue
        insert_at = m.end()
        text = text[:insert_at] + f"\n- [[{stem}]]" + text[insert_at:]
        tp.write_text(text, encoding="utf-8")
        added[target].append(stem)
        related[target].add(stem)

total = sum(len(v) for v in added.values())
print(f"added {total} reverse links across {len(added)} pages")
for t, stems in sorted(added.items()):
    print(f"  {t}: +{len(stems)}")
if no_block:
    print("pages without a Related block:")
    for t, s in no_block:
        print(f"  {t} <- {s}")
