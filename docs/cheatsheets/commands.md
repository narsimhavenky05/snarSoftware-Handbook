# Linux, Git, HTTP and SQL quick reference

## Linux shell
```sh
pwd; ls -lah
find . -name '*.log'
grep -n 'ERROR' app.log
tail -f app.log
ps aux
df -h; du -sh .
ip addr; ss -ltn
curl -i http://localhost:3000/health
```
Quote paths and variables; inspect destructive commands before running. Exit code 0 conventionally indicates success. stdout and stderr are separate streams.
## Git
git status — worktree; git diff — unstaged; git diff --cached — staged; git log --oneline — history; git branch — local refs; git fetch — remote refs; git show COMMIT — inspect; git revert COMMIT — inverse commit.
## SQL
SELECT columns FROM table WHERE condition ORDER BY col LIMIT n; JOIN table ON key; GROUP BY col HAVING COUNT(*) > 1; BEGIN / COMMIT / ROLLBACK; EXPLAIN query.
## HTTP
GET safe retrieval; POST creation/operation; PUT replace (idempotent semantics); PATCH partial modification; DELETE removal (idempotent semantics). Accept specifies desired representation; Content-Type describes body; Authorization conveys credentials; Retry-After may advise retry delay.
## Debug checklist
Reproduce → examine logs → reduce case → inspect diff → add test → fix → validate → document.
