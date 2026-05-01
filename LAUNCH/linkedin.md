# LinkedIn post — SupraPack

I parsed 7,221 Claude Code skills from 20+ public repos. 62.6% were duplicates. The rest got quality-scored 1-10. Top 588 went into one Obsidian vault.

That's SupraPack v1.0.

The Claude Code skill ecosystem has hit the curation wall. Composio's awesome list. Anthropic Cookbooks. Vercel Labs. Antigravity. Caveman. Same skill in 5 repos, slightly different versions, no canonical source.

I built a real engine to solve it:

→ Parser walks every cloned repo, extracts SKILL.md
→ Dedup catches near-identical content via hash + similarity
→ Quality scorer ranks each on completeness, structure, examples, clarity
→ Curator caps each of 11 categories, takes top quality-10 first

The output is browseable as an Obsidian vault — because skill discovery is a reading problem, not just an install problem. 9.1MB, 590 files, full provenance and score per skill.

Categories (count varies): AI-Agents, Automation (222 — dominates), Dev, Marketing, Design, Data, Research, Writing, Finance, Security, Misc.

Install: unzip → open as Obsidian vault. ~30 sec.

Free launch week → https://suprapack-landing.vercel.app
Engine + repo → https://github.com/bshelby88/suprapack

Curation is the product. The engine is reproducible — I'll re-run it as more repos drop.

#ClaudeCode #AIagents #Anthropic #DeveloperTools
