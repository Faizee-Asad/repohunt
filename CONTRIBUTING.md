# Contributing

## Add a repo

1. Fork this repo and edit `_data/repos.json`. Add one object:

```json
{"name": "My Tool", "repo": "owner/my-tool", "description": "One plain sentence, 20 to 160 characters.", "category": "Developer Tools", "language": "Go", "tags": ["cli"], "added": "2026-12-20"}
```

2. Run `python scripts/validate.py` and `python scripts/build_readme.py`.
3. Open a pull request. CI re-checks the format and confirms the repo is public, exists and is not archived.

**Categories:** Developer Tools, CLI, Web Apps, AI and ML, Libraries, Mobile, Games, Education, Self-hosted, Productivity, Design, Data.

## Rules

- Submit your own project or one you maintain. Public, not archived, with a README.
- Factual descriptions only. No marketing claims.
- No star, follow or like exchanges anywhere in the entry or PR. Such entries are removed.
- Entries may be removed if the repo goes private, archived or abandoned.

## Run the site locally

`bundle install && bundle exec jekyll serve`
