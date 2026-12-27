"""Rebuild INDEX.md and Home.md from the front matter of every recipe file.

INDEX.md lists every recipe by folder. Home.md is the landing page for Obsidian:
quick links by section, by family collection, by person, and by cooking method.
"""
import pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent

SECTION_NAMES = {
    "breakfast": "Breakfast", "appetizers": "Appetizers", "soups": "Soups", "mains": "Main Dishes",
    "sides": "Sides", "baking": "Breads & Baking", "desserts": "Desserts & Candy",
    "drinks": "Drinks", "basics": "Basics, Seasonings & Canning",
}
COLLECTIONS = [("grandma-jerrie", "Grandma Jerrie"), ("jan-brassart", "Jan Brassart")]
PEOPLE = [("joan-westberg", "Joan Westberg"), ("denise-wolc", "Denise Wolc"), ("ruth-wise", "Ruth Wise"),
          ("tari-parmely", "Tari Parmely"), ("kurt-byers", "Kurt Byers")]
METHODS = [("slow-cooker", "Slow cooker"), ("instant-pot", "Instant Pot"), ("make-ahead", "Make ahead"),
           ("holiday", "Holiday"), ("party", "Party food"), ("weeknight", "Weeknight")]

recipes = []
for f in sorted(root.glob("*/*.md")):
    if f.parent.name in ("scripts", "images", ".github", "_templates", ".obsidian"):
        continue
    text = f.read_text(encoding="utf-8")
    m = re.search(r"^title:\s*(.+)$", text, re.M)
    title = m.group(1).strip().strip('"') if m else f.stem
    t = re.search(r"^tags:\s*\[(.*)\]", text, re.M)
    tags = [x.strip() for x in t.group(1).split(",")] if t else []
    recipes.append(dict(title=title, folder=f.parent.name, path=f"{f.parent.name}/{f.name}", tags=tags))

def sort_key(r):
    return r["title"].lower()

def link(r):
    flag = " *(incomplete)*" if "incomplete" in r["tags"] else ""
    return f"- [{r['title']}]({r['path']}){flag}"

def folder_order(name):
    keys = list(SECTION_NAMES)
    return keys.index(name) if name in keys else len(keys)

folders = sorted({r["folder"] for r in recipes}, key=folder_order)

# ---------------- INDEX.md
out = ["# Recipe Index", "", f"{len(recipes)} recipes. Back to [Home](Home.md).", ""]
for folder in folders:
    out += [f"## {SECTION_NAMES.get(folder, folder.capitalize())}", ""]
    out += [link(r) for r in sorted((r for r in recipes if r["folder"] == folder), key=sort_key)] + [""]
(root / "INDEX.md").write_text("\n".join(out), encoding="utf-8")

# ---------------- Home.md
def with_tag(tag):
    return sorted((r for r in recipes if tag in r["tags"]), key=sort_key)

h = ["# Family Recipes", "",
     f"{len(recipes)} recipes. Search with Ctrl+Shift+F (the magnifying glass on iPhone), "
     "or tap any #tag to see every recipe that has it. Full list: [Recipe Index](INDEX.md).", "",
     "## Sections", ""]
for folder in folders:
    n = sum(1 for r in recipes if r["folder"] == folder)
    name = SECTION_NAMES.get(folder, folder.capitalize())
    anchor = name.replace(" ", "%20")
    h.append(f"- [{name}](INDEX.md#{anchor}) ({n})")
h.append("")

for tag, name in COLLECTIONS:
    items = with_tag(tag)
    if items:
        h += [f"## {name}'s recipes", "", f"#{tag}", ""] + [link(r) for r in items] + [""]

people = [(tag, name, with_tag(tag)) for tag, name in PEOPLE]
if any(items for _, _, items in people):
    h += ["## From friends and family", ""]
    for tag, name, items in people:
        for r in items:
            h.append(f"- [{r['title']}]({r['path']}) · {name} #{tag}")
    h.append("")

h += ["## By method and occasion", ""]
for tag, name in METHODS:
    n = len(with_tag(tag))
    if n:
        h.append(f"- {name}: #{tag} ({n})")
h.append("")

todo = with_tag("incomplete")
if todo:
    h += ["## Needs finishing", "", "Missing ingredients or steps (tagged #incomplete):", ""] + [link(r) for r in todo] + [""]

(root / "Home.md").write_text("\n".join(h), encoding="utf-8")
print("INDEX.md and Home.md updated")
