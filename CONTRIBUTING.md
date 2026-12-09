# Contributing to Kitchen ABM Agent Skills

Thank you for your interest in contributing! This repository publishes Kitchen's account-based marketing (ABM) research skills to AI agents.

## Reporting issues

If a skill is incorrect, out-of-date, or breaks for a specific agent/tool, please [open an issue](https://github.com/getkitchen/abm-skills/issues/new).

Include:
- The skill slug (e.g. `abm-101`)
- The agent environment (Claude Code, Cursor, ChatGPT, Hermes, etc.)
- What went wrong or what should be different
- Any error messages or unexpected outputs

## Requesting new skills

If you'd like Kitchen to publish a new ABM skill, describe:
- The user request it should answer (example queries)
- What's not covered by the existing 121 skills
- Why it's valuable for account-based marketing practitioners

We'll evaluate it for the [getkitchen.org/research/](https://getkitchen.org/research/) roadmap.

## Submitting improvements

**Skill content changes**: the SKILL.md files in this repo are generated from Kitchen's live research pages at getkitchen.org/research/. If you want to improve the content of a skill, please open an issue describing the change. We'll apply it upstream and regenerate the repo. Direct pull requests editing `skills/<name>/SKILL.md` will likely be rejected or overwritten on next publish, but you're welcome to submit them if you include the matching change to the upstream research page markdown.

**Schema, CI, docs, scripts**: pull requests that improve validation, manifests, README, CI workflows, or the generator are very welcome.

## Development

```bash
# Clone this repo (once public)
git clone https://github.com/getkitchen/abm-skills.git
cd abm-skills

# Validate everything
python3 scripts/validate_skills.py

# Install PyYAML if you don't have it yet
pip install pyyaml

# Regenerate from live (requires the full build_skills_repo.py generator from CR-422 site-fixes)
python3 ../site-fixes/build_skills_repo.py --live --repo-out . --site-out /tmp/site-out
```

## Code of conduct

Be respectful and constructive. We're here to help AI agents answer ABM questions better.

## License

By contributing, you agree that your contributions will be licensed under CC BY 4.0 (PLACEHOLDER pending Founder license decision) to match the rest of this repository.
