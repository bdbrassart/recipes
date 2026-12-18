"""Rebuild INDEX.md from the front matter of every recipe file."""
import pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
sections = {}
for f in sorted(root.glob("*/*.md")):
    if f.parent.name in ("scripts", "images"):
        continue
    text = f.read_text(encoding="utf-8")
    m = re.search(r"^title:\s*(.+)$", text, re.M)
    title = m.group(1).strip().strip('"') if m else f.stem
    tags = re.search(r"^tags:\s*\[(.*)\]", text, re.M)
    flag = " *(incomplete)*" if tags and "incomplete" in tags.group(1) else ""
    sections.setdefault(f.parent.name, []).append((title.lower(), f"- [{title}]({f.parent.name}/{f.name}){flag}"))

out = ["# Recipe Index", "", f"{sum(len(v) for v in sections.values())} recipes. Regenerate with `python3 scripts/build_index.py`.", ""]
for folder in sorted(sections):
    out += [f"## {folder.capitalize()}", ""] + [line for _, line in sorted(sections[folder])] + [""]
(root / "INDEX.md").write_text("\n".join(out), encoding="utf-8")
print("INDEX.md updated")
