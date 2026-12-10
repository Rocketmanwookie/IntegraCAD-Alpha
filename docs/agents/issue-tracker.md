# Issue tracker: GitHub

Issues and specs for IntegraCAD Alpha live in GitHub Issues. Use the `gh` CLI for tracker operations from this repository.

## Conventions

- Create: `gh issue create --title "..." --body "..."`. Use a heredoc for multi-line bodies.
- Read: `gh issue view <number> --json number,title,body,labels,comments`.
- List: `gh issue list --state open --json number,title,body,labels,comments --jq '[.[] | {number, title, body, labels: [.labels[].name], comments: [.comments[].body]}]'`, with the needed `--label` and `--state` filters.
- Sub-issues: `gh issue create --parent <parent> ...` or `gh issue edit <parent> --add-sub-issue <child>` (`gh` 2.94+). Older `gh`: `gh api --method POST repos/<owner>/<repo>/issues/<parent>/sub_issues -F sub_issue_id=<child-db-id>` (database ID, as in Blocking below). Without sub-issues, put `Part of #<parent>` at the top of the child body.
- Blocking: use GitHub's native issue dependencies (the canonical, UI-visible representation) with `gh issue create --blocked-by <n>,<n> ...` or `gh issue edit <child> --add-blocked-by <blocker>` (`gh` 2.94+). Older `gh`: `gh api --method POST repos/<owner>/<repo>/issues/<child>/dependencies/blocked_by -F issue_id=<blocker-db-id>`, where `<blocker-db-id>` is the numeric database ID from `gh api repos/<owner>/<repo>/issues/<n> --jq .id` (not the `#number` or `node_id`). If dependencies are unavailable, put `Blocked by: #<n>, #<n>` at the top of the child body. A ticket is unblocked when every blocker is closed.
- Count open blockers: `gh api repos/<owner>/<repo>/issues/<n> --jq .issue_dependencies_summary.blocked_by` (0 means startable). `gh issue view <n> --json blockedBy` also lists closed blockers, so filter it: `--jq '[.blockedBy.nodes[] | select(.state == "OPEN")] | length'`.
- Comment: `gh issue comment <number> --body "..."`.
- Apply/remove labels: `gh issue edit <number> --add-label "..."` / `--remove-label "..."`.
- Close: explain with `gh issue comment <number> --body "..."`, then run `gh issue close <number>`. On an already-closed issue, `gh issue close --comment` drops the comment and still exits 0.

Infer the repository from `git remote -v`; `gh` detects it from this clone. Create issues only in `Rocketmanwookie/IntegraCAD-Alpha`, not in `mattpocock/skills`. Before the first issue creation in a session, verify the target with `gh repo view --json nameWithOwner`.

## Pull requests as a request surface

**PRs as a request surface: no.** External pull requests are not part of the triage queue. If that policy changes, set this to `yes`; `/triage` reads this flag and then runs PRs through the same labels and states as issues:

- Read a PR: `gh pr view <number>`, then `gh pr view <number> --comments` (off a TTY, `--comments` prints only the comments, not the body), and `gh pr diff <number>` for the diff.
- List external PRs for triage: `gh api --paginate 'repos/{owner}/{repo}/pulls?state=open' --jq '.[] | select(.author_association | IN("OWNER","MEMBER","COLLABORATOR") | not) | {number, title, author: .user.login, author_association, labels: [.labels[].name]}'`.
- Comment / label / close: `gh pr comment`, `gh pr edit --add-label`/`--remove-label`, `gh pr close`.

GitHub shares one number space across issues and PRs, so a bare `#42` may be either: resolve with `gh pr view 42` and fall back to `gh issue view 42`.

## Skill routing

- When a skill says to publish to the issue tracker, create a GitHub issue in this repository.
- When a skill says to fetch a ticket, read the issue with `gh issue view` and include its comments.

## Wayfinding operations

Used by `/wayfinder`. The map is a single issue with child issues as tickets.

- Map: one issue labelled `wayfinder:map`, holding the Notes / Decisions-so-far / Fog body. `gh issue create --label wayfinder:map`.
- Child ticket: an issue linked to the map as a sub-issue (see Sub-issues). If sub-issues are unavailable, use a task list in the map body and `Part of #<map>` at the top of each child. Labels: `wayfinder:<type>` (`research`, `prototype`, `grilling`, `task`). Once claimed, the ticket is assigned to the driving developer.
- Blocking: see Blocking under Conventions.
- Frontier query: list the map's open sub-issues with no assignee and no open blocker, in map order; the first wins. `gh api --paginate repos/{owner}/{repo}/issues/<map>/sub_issues --jq '.[] | select(.state == "open" and (.assignees | length) == 0 and .issue_dependencies_summary.blocked_by == 0) | "#\(.number) \(.title)"'`. Without sub-issues, read the children from the map's task list and drop any with an assignee or an open issue in its `Blocked by` line.
- Claim: `gh issue edit <n> --add-assignee @me`, the session's first write.
- Resolve: comment with the result (`gh issue comment <n> --body "<answer>"`), close the issue, then append a context pointer (gist + link) to the map's Decisions-so-far.
