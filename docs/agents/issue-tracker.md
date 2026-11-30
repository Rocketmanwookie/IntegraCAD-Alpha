# Issue tracker: GitHub

Issues and specs for IntegraCAD Alpha live in GitHub Issues. Use the `gh` CLI for tracker operations from this repository.

## Conventions

- Create: `gh issue create --title "..." --body "..."`. Use a heredoc for multi-line bodies.
- Read: `gh issue view <number> --json number,title,body,labels,comments`.
- List: `gh issue list --state open --json number,title,body,labels,comments --jq '[.[] | {number, title, body, labels: [.labels[].name], comments: [.comments[].body]}]'`, with the needed `--label` and `--state` filters.
- Sub-issues: use `gh issue create --parent <parent> ...` or `gh issue edit <parent> --add-sub-issue <child>` when supported. Otherwise, put `Part of #<parent>` at the top of the child body.
- Blocking: use GitHub's native issue dependencies with `gh issue create --blocked-by <n>,<n> ...` or `gh issue edit <child> --add-blocked-by <blocker>` when supported. Older `gh` versions can use the REST dependencies endpoint with the blocker's numeric database ID. If dependencies are unavailable, put `Blocked by: #<n>, #<n>` at the top of the child body. A ticket is unblocked when every blocker is closed.
- Count open blockers with `gh api repos/<owner>/<repo>/issues/<n> --jq .issue_dependencies_summary.blocked_by`. If unavailable, inspect `blockedBy` and count only open issues.
- Comment: `gh issue comment <number> --body "..."`.
- Apply/remove labels: `gh issue edit <number> --add-label "..."` / `--remove-label "..."`.
- Close: explain in a comment, then run `gh issue close <number>`.

Infer the repository from `git remote -v`; `gh` detects it from this clone. Create issues only in `Rocketmanwookie/IntegraCAD-Alpha`, not in `mattpocock/skills`. Before the first issue creation in a session, verify the target with `gh repo view --json nameWithOwner`.

## Pull requests as a request surface

No. External pull requests are not part of the triage queue. If that policy changes, set this to `yes`; `/triage` can then process external PRs with the corresponding `gh pr` commands.

## Skill routing

- When a skill says to publish to the issue tracker, create a GitHub issue in this repository.
- When a skill says to fetch a ticket, read the issue with `gh issue view` and include its comments.
- `/wayfinder` uses one map issue labelled `wayfinder:map`, with child issues linked as sub-issues where available. Use `wayfinder:<type>` labels (`research`, `prototype`, `grilling`, `task`); assign a child when claimed. If sub-issues are unavailable, use a task list in the map and `Part of #<map>` in each child.
- Resolve a wayfinder child by commenting with the result, closing it, then adding a context pointer to the map's Decisions-so-far.
