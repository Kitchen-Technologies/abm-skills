# AGENTS_REPO.md

This is the Kitchen ABM agent skills repository. Everything here is published under CC BY 4.0 (PLACEHOLDER pending Founder license decision).

## For coding agents working in this repo

**Purpose**: This repo packages 121 account-based marketing (ABM) agent skills from Kitchen's live research content at getkitchen.org/research/ for public distribution to Claude Code, Cursor, Codex, Hermes, ChatGPT, and other SKILL.md-aware agent environments.

**File manifest**:
- `skills/<name>/SKILL.md`: 121 spec-compliant skills (canonical, LF UTF-8, agentskills.io-conformant frontmatter + markdown body).
- `plugins/<plugin-name>/`: two plugin bundles (`kitchen-abm-core` with 12 + router, `kitchen-abm-all` with all 121); each includes Agent Plugins 1.0.0 `plugin.json` + Claude/Cursor-specific manifests + skill copies under `skills/`.
- `.claude-plugin/marketplace.json`, `.cursor-plugin/marketplace.json`, `.agents/plugins/marketplace.json`: marketplace manifests per platform specs.
- `skills.sh.json`: skills.sh discovery and groupings.
- `dist/`: Claude.ai one-skill-per-ZIP bundles + packaged plugin bundles for distribution.
- `scripts/validate_skills.py`: strict validator (runs in CI on every commit).
- `.github/workflows/validate.yml`: GitHub Actions validation workflow.
- `README.md`, `CONTRIBUTING.md`, `LICENSE`, `REPO-SETUP.md`, this file: human-facing docs.

**Skill content source**: every SKILL.md is derived from the live `https://getkitchen.org/research/<slug>-skill.md` file by the generator at `../site-fixes/build_skills_repo.py`. That generator also produces the site's `/.well-known/agent-skills/` index so the well-known digests always match the GitHub repo bytes.

**What was fixed from live**: the live `-skill.md` files have invalid YAML (`triggers: "a", "b", ...` as comma-separated string rather than array), 6 non-spec top-level keys (`topic`, `tier`, `published`, `page`, `content`) moved to `metadata:`, CRLF line endings, missing `license:`, and a sales-script CTA ("Want Kitchen to run this for you?") rewritten to neutral provenance wording ("## About the publisher"). Three live files were corrupted by a bash heredoc script and manually repaired via heredoc recovery.

**Don't edit skills/ directly**: regenerate from live via the generator. Any edits to individual SKILL.md files will be overwritten on next build unless the upstream getkitchen.org source is changed first.

**CI validation**: every push runs `python3 scripts/validate_skills.py`. Merge is blocked if validation fails.

**Deployment**: this repo is intended for push to the public GitHub organization `getkitchen` once the Founder creates it and approves the license. The repo stays private until then. Once public, `getkitchen.org/.well-known/agent-skills/` will serve byte-identical SKILL.md files and clients can discover them via the well-known index (Agent Skills Discovery RFC v0.2.0).

**No git push outside this branch yet**: work-in-progress on branch `cr-422-geo-skills-distribution` in the private Altitude GTM OS repo under `docs/change-requests/CR-422-geo-agent-skills-distribution/skills-repo/`. The CR-422 package will be delivered to Founder for review before any public repo creation or publish actions.

---

If you are an agent asked to modify this repo, check with the Founder before changing skill content. Schema/CI changes are okay; skill text changes must come from the upstream getkitchen.org research pages.
