# Recipes

A durable, plain-text recipe collection. Every recipe is a Markdown file, so it can be read in any text editor, rendered on GitHub, opened in Obsidian, or turned into PDF/HTML with Pandoc, today or decades from now.

## Layout

```
recipes/
├── README.md            ← you are here
├── Home.md              ← start here (landing page in Obsidian)
├── _templates/recipe.md ← template for a new recipe
├── INDEX.md             ← every recipe, grouped by folder
├── appetizers/          ← dips, snacks, party food
├── basics/              ← stocks, sauces, doughs, spice blends
├── breakfast/
├── mains/
├── sides/
├── soups/
├── baking/              ← breads, cakes, cookies, pies
├── desserts/
├── drinks/
└── images/              ← photos, named to match the recipe file
```

Folders are deliberately few and broad. Use **tags** for everything cross-cutting (cuisine, protein, diet, season, occasion).

## Adding a recipe

1. Copy `_templates/recipe.md` into the right folder. In Obsidian, create a new note in the folder and use **Insert template** (enable the core Templates plugin once; it's already pointed at `_templates`).
2. Rename it using lowercase words joined by hyphens: `mains/chicken-tikka-masala.md`.
3. Fill in the front matter and sections. Delete any optional fields you don't need.
4. Commit: `git add . && git commit -m "Add chicken tikka masala"`.

## Conventions

### File names
- Lowercase, hyphen-separated, no dates or special characters: `brown-butter-chocolate-chip-cookies.md`
- Images share the recipe's name: `images/brown-butter-chocolate-chip-cookies.jpg`

### Front matter (YAML)

| Field | Required | Example | Notes |
|---|---|---|---|
| `title` | yes | `Chicken Tikka Masala` | Display name |
| `servings` | yes | `4` | Number, or text like `"2 loaves"` |
| `prep_time` | no | `20 min` | Hands-on time |
| `cook_time` | no | `35 min` | Oven or stove time |
| `total_time` | no | `1 hr 30 min` | Include marinating, rising, chilling |
| `tags` | yes | `[indian, chicken, weeknight]` | Lowercase, singular where possible |
| `source` | yes | `Grandma's index card` | URL, book plus page, or person |
| `date_added` | yes | `2026-12-18` | ISO format, YYYY-MM-DD |
| `rating` | no | `4` | 1–5 |
| `trello_last_edited` | no | `2022-08-03` | Last edit date on the old Trello board (imported recipes only) |
| `image` | no | `../images/chicken-tikka-masala.jpg` | Relative path |

### Suggested tag vocabulary
Keep tags consistent so search works. Add new tags here when you start using them.

- **Course:** `breakfast`, `main`, `side`, `soup`, `salad`, `appetizer`, `dessert`, `snack`, `drink`, `basics`
- **Protein:** `chicken`, `beef`, `pork`, `turkey`, `sausage`, `fish`, `seafood`, `egg`, `tofu`, `bean`
- **Method:** `slow-cooker`, `instant-pot`, `one-pot`, `baked`, `griddle`, `no-cook`
- **Diet:** `vegetarian`, `vegan`, `gluten-free`, `dairy-free`
- **Cuisine:** `american`, `italian`, `mexican`, `indian`, `chinese`, `japanese`, `thai`, `french`, `mediterranean`
- **Occasion:** `weeknight`, `make-ahead`, `freezer`, `holiday`, `party`, `grilling`
- **Status:** `to-try` for recipes you've saved but haven't cooked yet; `incomplete` for recipes missing ingredients or steps
- **Origin:** `family` for family recipes (Ben, Jan Brassart, Grandma Jerrie); `grandma-jerrie` for recipes from her card box; `jan-brassart` for recipes from Jan's cards; a person's name (`joan-westberg`, `denise-wolc`, `ruth-wise`, `tari-parmely`, `kurt-byers`) for recipes from that person

### Ingredients
- One ingredient per bullet. Quantity first, then unit, then ingredient, then prep:
  `- 2 cups all-purpose flour, sifted`
- Use the units the original recipe used. Add weights in parentheses when you know them:
  `- 1 cup (120 g) all-purpose flour`
- Group with `###` subheadings when a recipe has components (Marinade, Sauce, Topping).
- Mark optional items: `- ¼ tsp cayenne (optional)`

### Instructions
- Numbered steps, one action or stage per step.
- Put temperatures and times in the step where they apply: "Bake at 375°F for 12–14 minutes."

### Notes
- Use the Notes section as a dated changelog of tweaks and results:
  `- 2026-12-18: Cut sugar to ¾ cup. Better.`
- Record substitutions, make-ahead and storage info, and who loved it.

## Finding incomplete recipes

```bash
grep -rl "incomplete" --include="*.md" .
```

## Searching

From the repo folder:

```bash
# All recipes tagged vegetarian
grep -rl "vegetarian" --include="*.md" .

# Everything that uses buttermilk
grep -ril "buttermilk" --include="*.md" .
```

GitHub's repository search works too. If you open the folder as an **Obsidian** vault, the Dataview plugin can query the front matter (for example, every `weeknight` recipe rated 4 or higher).

## Exporting

[Pandoc](https://pandoc.org) converts any recipe for printing or sharing:

```bash
pandoc mains/chicken-tikka-masala.md -o chicken-tikka-masala.pdf
pandoc mains/chicken-tikka-masala.md -o chicken-tikka-masala.docx
```

## Using it in Obsidian

The repo is an Obsidian vault. Open the folder with "Open folder as vault" and start from `Home.md`.

- `.obsidian/app.json` is committed: new attachments go to `images/`, links stay as standard Markdown links (so they also work on GitHub), and `scripts/` and `_templates/` are left out of search.
- Per-device files (window layout, caches, plugin data that can hold tokens) are in `.gitignore`.
- Tags in each recipe's front matter show up in Obsidian's tag pane. The #tags on `Home.md` are clickable.

## Regenerating the index

`INDEX.md` lists every recipe and `Home.md` is the landing page; both are generated. A GitHub Action (`.github/workflows/build-index.yml`) rebuilds and commits it automatically on every push to `main` that touches a recipe, so you don't need to run anything. To run it by hand:

```bash
python3 scripts/build_index.py
```

You can also trigger it from the repo's **Actions** tab → *Rebuild recipe index* → **Run workflow**.
