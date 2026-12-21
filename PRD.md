# RepoHunt PRD

**Domain:** repohunt.dev  **Repo:** repohunt  **Version:** 1.0  **Date:** 2026-12-20

## 1. Summary
RepoHunt is a free, no-signup directory of open-source GitHub projects, submitted by their makers. The GitHub repo is the product: one data file (`_data/repos.json`) generates both the README list and a GitHub Pages website. Modeled on the awesome-online-tools pattern, but for repos instead of web tools.

## 2. Why this and not a star exchange
Star-for-star platforms violate GitHub's rules on inauthentic activity and put users' accounts at risk. RepoHunt gives makers real discovery (search, categories, a crawlable link) without trading engagement.

## 3. Users
- **Visitors:** find useful repos fast. No account, no popups.
- **Makers:** get listed with one PR or one issue.
- **Maintainer (Asad):** reviews PRs; CI does most of the checking.

## 4. Scope (v1)
| Feature | Detail |
|---|---|
| Browse | Newest-first list, category filter, instant search over name, description, language and tags |
| Submit | PR editing `_data/repos.json`, or issue form for non-technical makers |
| Validation | CI checks schema, category, description length, duplicates, banned star-exchange wording, and (remote) repo exists, is public, not archived |
| README sync | Action regenerates README from data on merge |
| Site | Jekyll on GitHub Pages, light/dark toggle, responsive, sitemap, SEO tags, plain dofollow links |
| Pages | Home, Submit, About, Privacy, 404 |

**Out of scope v1:** accounts, comments, voting, star counts, paid placements, issue-to-PR bot.

## 5. Data model
`name`, `repo` (owner/name), `description` (20 to 160 chars), `category` (fixed list of 12), `language` (optional), `tags` (optional list), `added` (YYYY-MM-DD).

## 6. Rules and moderation
Own or maintained projects only. Public, active repos. No star/follow/like exchange wording. Maintainer may remove dead, archived or abusive entries. Quarterly CI sweep of all repos is a v1.1 task.

## 7. Non-functional
- Zero backend, zero database, zero cost beyond the domain.
- Lighthouse 95+ on mobile; no tracking cookies.
- Works without JavaScript for browsing (filters need JS).

## 8. Success metrics (90 days)
100 listed repos, 30 external submissions, 60% of PRs pass CI first time, index coverage of the home page and sitemap in Google.

## 9. Launch plan
1. Push repo to GitHub under an org or user named `repohunt` (update links in `_layouts/default.html`, `submit.md`, `.github/` if different).
2. Settings > Pages > deploy from `main` / root; custom domain repohunt.dev; enforce HTTPS.
3. DNS: A records to 185.199.108.153, .109.153, .110.153, .111.153.
4. Seed 30+ real entries, then announce on Reddit, dev.to and Hacker News Show HN.

## 10. Roadmap
v1.1 scheduled repo health sweep; v1.2 issue-to-PR bot; v1.3 weekly "new this week" page; v2 RSS and topic pages for SEO.
