# Repository Intelligence

`RepositoryIntelligence.inspect()` runs `git rev-parse --show-toplevel`, `git symbolic-ref --short HEAD`, `git remote -v`, `git status --porcelain=v1`, and `git log` to report real repository state (`CLEAN`, `MODIFIED`, `CONFLICT`, `MERGE_OR_REBASE`, `NOT_A_GIT_REPO`).
