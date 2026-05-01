# r/AI_Agents + r/LocalLLaMA post — SupraPack

## Title
Built a dedup + quality-scoring engine for Claude Code skills — 7,221 in, 588 quality-10 out

## Body

If you build agents on Claude Code, you've felt the skill ecosystem explosion. 20+ repos, thousands of overlapping SKILL.md files. The same `mcp-builder` skill in 5 places.

I built **SupraPack** — engine + curated output vault.

**The engine (reproducible):**
- Parser extracts SKILL.md from cloned repos
- Dedup via content hash + similarity (killed 62.6% as dupes)
- Quality score 1-10 (completeness, structure, examples, clarity)
- Curator caps per category, takes top-quality first

**The output:**
- 588 skills, 11 categories
- Single Obsidian vault, 9.1MB, 590 files
- Provenance + quality score per skill

**For agent builders specifically — top categories:**
- **00-AI-Agents** — orchestration patterns, agent specs
- **01-Automation** (222 skills) — workflow + automation skills
- **02-Dev** — MCP builder, deployment, testing
- **06-Research** — research-agent patterns
- **07-Writing** — writing-agents, content pipelines

**Install:** `unzip` → open as Obsidian vault. No MCP setup needed.

**Free download** → https://suprapack-landing.vercel.app
**Repo** → https://github.com/bshelby88/suprapack

Roast the scoring rules. Tell me which repos I missed.
