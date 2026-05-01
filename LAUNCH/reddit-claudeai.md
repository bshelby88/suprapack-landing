# r/ClaudeAI post — SupraPack

## Title
Parsed 7,221 Claude Code skills, found 62.6% duplication, ranked rest by quality — SupraPack v1.0 [Free launch week]

## Body

Hey r/ClaudeAI 👋

The skill ecosystem has gotten huge. If you've installed even 3-4 skill repos, you're probably running the same skill in multiple slightly-different versions without realizing it.

I built **SupraPack** to solve this objectively:

**The engine:**
1. **Parser** walks 20+ cloned skill repos (Composio's awesome-claude-skills, Anthropic Cookbooks, Vercel Labs, antigravity-awesome-skills, caveman, etc.) — extracts 7,221 SKILL.md files
2. **Dedup** kills near-identical content via hash + similarity. **62.6% were duplicates.**
3. **Quality scorer** ranks the rest 1-10 (completeness, structure, examples)
4. **Curator** caps each category, takes top quality-10 first

**Output: 588 skills across 11 categories**

| # | Category | Skill count |
|---|----------|-------------|
| 00 | AI-Agents | top quality-10 picks |
| 01 | Automation | 222 (dominates) |
| 02 | Dev | top picks |
| 03 | Marketing | top picks |
| 04 | Design | top picks |
| 05 | Data | top picks |
| 06 | Research | top picks |
| 07 | Writing | top picks |
| 09 | Finance | top picks |
| 10 | Security | top picks |
| 13 | Misc | top picks |

Every skill has provenance + quality score in the catalog. No black-box curation.

**Format:** Single Obsidian vault, 9.1MB, 590 files. Browse by category folder.

**Install:** `unzip` → open as Obsidian vault. ~30 sec.

**Free launch week** → https://suprapack-landing.vercel.app
**Repo** → https://github.com/bshelby88/suprapack

If you've been pulling random skill repos and hoping for the best, this is the curated layer on top. Open to feedback on which repos I missed and which scoring rules to tighten for v1.1.
