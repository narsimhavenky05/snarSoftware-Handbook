# Git, GitHub and collaborative PRs

## Daily Git
```sh
git status
git switch main
git pull --ff-only
git switch -c feat/inventory-receipt
git diff
git add path/to/file
git diff --cached
git commit -m "Add receipt validation"
git push -u origin feat/inventory-receipt
```
Open a pull request, link issue, explain why, summarize tests and limitations. Review Files changed, inspect checks, resolve comments, merge only under repository rules. Fetch before syncing; do not blindly force-push.
## Concepts
Working tree → index → commit → remote ref. Rebase rewrites commits; merge preserves branch ancestry. Revert adds inverse commit, reset changes references; prefer revert on shared branches. Resolve conflicts by understanding both versions, run tests, stage resolved files and continue.
## Open-source workflow
Fork → clone fork → add upstream → branch → test → push fork → PR upstream. Do not claim issue work until maintainer guidance is clear; follow CONTRIBUTING.
## Review checklist
Correctness; security; compatibility; edge cases; performance; maintainability; useful tests; migration and rollback. Use specific actionable comments. CI pending is not pass; failure must be investigated.
