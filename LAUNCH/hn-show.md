# Show HN draft — SupraPack

## Title
Show HN: SupraPack – parsed 7,221 Claude Code skills, deduped 62.6%, ranked rest by quality

## Body

If you've been pulling Claude Code skill repos, you've probably noticed there's a discovery + duplication problem. The same `mcp-builder` skill exists in 5 different repos with slightly different content. There's no canonical list.

So I built SupraPack — a parser + dedup + quality-scoring engine that crunches every available skill repo and outputs a single curated Obsidian vault.

**The engine:**

1. **Parser** walks 20+ cloned repos (Composio's awesome-claude-skills, Anthropic Cookbooks, Vercel Labs, sickn33/antigravity-awesome-skills, JuliusBrussee/caveman, plus general scrape) and extracts every `SKILL.md`
2. **Deduplicator** catches near-identical content (content hash + similarity threshold). Killed 62.6% as duplicates.
3. **Quality scorer** ranks each unique skill 1-10 on:
   - completeness (sections, examples, install instructions)
   - structure (headings, code blocks, frontmatter)
   - clarity (length thresholds, formatting)
4. **Curator** caps each category, takes top quality-10 first

**Output:** 588 skills across 11 categories (AI-Agents, Automation, Dev, Marketing, Design, Data, Research, Writing, Finance, Security, Misc). Every skill has provenance + score in CATALOG. Automation dominates with 222 skills.

**Format:** Single Obsidian vault — 9.1MB, 590 files. Open it, browse by category folder, install the ones you want.

**Why an Obsidian vault?** Because skill discovery is a reading problem, not just an install problem. Tagged files + Dataview = browseable + searchable in a way a flat directory isn't.

**Install:** `unzip suprapack-v1.0.zip` → open as Obsidian vault. ~30 seconds.

Free this week → https://suprapack-landing.vercel.app
Repo → https://github.com/bshelby88/suprapack

Open to: which repos I missed (still scraping), which scoring rules need adjustment, what category breakdown people would want differently.

---
**Why post this:** Curation is the actual product in the Claude Code skill ecosystem now. Sharing the engine + the vault because the dedup numbers (62.6%) suggest most people running 5+ skill repos are running 5x the duplication and missing the gold-standard versions.
