# CotSS Character Builder

A standalone, static character sheet editor for the Cult of the Sulphur Sands. It runs in the player's browser, uses the original skill CSV, and exports versioned Markdown for the future Discord bot. No AI, server-side application, accounts, npm packages or external assets are required.

## Run locally (Windows)

Open PowerShell in the project directory:

```powershell
python -m http.server 8000
```

Visit http://localhost:8000/ in your browser. Stop the server with Ctrl+C. Opening `index.html` directly is not supported because browsers restrict local CSV/JSON fetching and JavaScript modules.

## Publish on GitHub Pages

Commit the project files at the repository root (not in a nested directory). In GitHub, open Settings → Pages → Build and deployment, choose Deploy from a branch, then select `main` and `/ (root)`. Save. Develop and test changes on `develop` before merging into `main`. The repository must be eligible for Pages. No build workflow is needed.

## Rules in v0.1.0

- Eight attributes, with 64 points at level 1 and +4 per additional level.
- Attribute modifier: `floor((score - 4) / 2)`.
- Attributes are non-negative integers. The starting cap is 32 per attribute; the editor assumes all later attribute awards may be allocated to one attribute (cap = 32 + 4 × (level − 1)). This checks feasibility, not historical advancement.
- 60 skill points at level 1 and +6 per additional level. Intelligence-based bonus points are intentionally omitted for this lightweight build.
- No individual rank cap apart from the shared pool. Skill total = ranks + governing attribute modifier + racial bonus + class bonus. Bonuses are entered manually and do not consume ranks. Equipment and patron bonuses are omitted.
- `data/skills.csv` is the original, unchanged source of skill names, attributes, specialisation flags, descriptions and sort order. Descriptions appear expanded by default. Artistry, Craft, Instrument and Knowledge accept custom named specialisations, rather than allocating ranks to the generic category. Each specialisation has its own ranks and bonuses.
- Resources are manual, non-negative whole numbers (current cannot exceed maximum). The initial Health row starts at 0/0 as a placeholder; enter approved values. No combat or class resource rules are implemented.
- Unspent points are allowed. Overspending, invalid numbers, missing character name, duplicate specialisations/resources and other invalid allocations prevent download/copy. Race and class text fields may be left blank. The editor is a convenience, not a trusted rules authority: a future bot must validate imported data independently and require approval for player-supplied bonuses.

## Data and export

The draft is automatically saved in localStorage under `cotss-character-builder-v1`. It is local to the browser profile and site origin, and can be lost if browser data is cleared. Only one draft per browser/origin is maintained; download a copy before resetting. The site does not transmit character data or use third-party scripts. Hosting providers can still see ordinary page requests.

The Markdown export starts with `sheet_version: 1` and `system: CotSS` in YAML front matter, followed by fixed headings and tables for identity, point budgets, attributes, skill rows (including specialisations), and resources. Prose sections contain conditions, passives, spells/abilities, inventory and biography. Tables escape Markdown delimiters and HTML; prose is quoted. Unselected specialised categories do not generate a generic skill row. A future importer should parse Markdown tables using proper escaping and treat uploaded prose as untrusted data. Markdown re-import and the Discord bot are not implemented in this release.

## Tests

Optional: with Node.js installed, run `npm test`. There is no `npm install` step. The tests cover the CSV, formulas, point limits, ranks, bonuses, specialisations, resources, export escaping and restored draft data.

Manual browser smoke test:

1. Confirm all 64 skills appear with their original descriptions expanded. Try search, attribute filtering, expand and collapse.
2. At level 1, allocate 32 points to an attribute, then try 33 and confirm export is disabled. Allocate more than 64 total and confirm the warning.
3. Set level 5: budgets should be 80 attribute and 84 skill points; a single attribute can reach 48. Set Intelligence to 19, Spellcraft ranks to 13, racial bonus to 2 and class bonus to 1; total should be +23.
4. Add Knowledge (Demonology) with 15 ranks; it should consume 15 of the shared skill points.
5. Enter a name, approved resources and valid values, download the Markdown file, inspect its tables, then refresh and confirm the draft persists. Check the page on a narrow/mobile viewport.

Eight automated tests passed in the build environment. End-to-end browser testing was blocked by its Chromium navigation restrictions; verify the manual checklist locally before publishing.

## Layout

- `index.html` — interface
- `css/style.css` — standalone theme and responsive layout
- `js/model.js` — CSV parser, state, calculations and validation
- `js/app.js` — UI and browser persistence
- `js/markdown.js` — versioned Markdown export
- `data/skills.csv` — original skill catalogue
- `data/system.json` — lightweight progression settings
- `tests/model.test.js` — dependency-free unit tests
