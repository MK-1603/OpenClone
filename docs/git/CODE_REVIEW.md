# Code Review

`CodeReviewEngine.review(staged_only=False)` scans unified diffs (`git diff -U0`) for hardcoded secrets, debug statements (`console.log`, `pdb.set_trace`, `breakpoint()`), unresolved conflict markers, and `.env` modifications, returning severity-ranked findings with file/line references.
