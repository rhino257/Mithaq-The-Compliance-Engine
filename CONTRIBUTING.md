# Contributing

Thank you for helping build an open, AI-native compliance engine.

## How to add a country / regulation pack
1. Create `packs/<country>/`.
2. For each framework, add `<framework>.md` with a crosswalk table: `requirement -> UCC-XX -> relationship -> notes`.
3. Cite the **version and date** of every framework. Tag anything uncertain with `VERIFY`.
4. Add any requirement that has no Universal Control Core home as a **pack-only control**, and open an issue proposing whether it should become a new `UCC-XX`.

## How to propose a new Universal Control family
- Open an issue. A new `UCC-XX` should be **country-neutral** and appear in 2+ regulations.

## Control file rules
- Markdown + YAML frontmatter (see `engine/control-template.md`).
- Body must include: Intent, Why, Code rules, Verification, References.
- Never fabricate a control number.

## Golden rule
Depth-first, not breadth-first. A small number of fully-verified packs beats many shallow ones.
