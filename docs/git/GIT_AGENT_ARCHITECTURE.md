# Git Agent Architecture

`src/openclone/git_agent/` is organized into modular services:
- `runner.py` (`GitRunner`): bounded `git` CLI execution with timeout & secret redaction.
- `repository.py` (`RepositoryIntelligence`): repo root, branch, remotes, working tree, commits, merge/rebase state.
- `changes.py` (`ChangeIntelligence`): diff categorization, rename & sensitive-file detection.
- `branches.py` (`BranchManager`): list, create, switch, inspect, unmerged-work guard, approval-gated delete.
- `reviewer.py` (`CodeReviewEngine`): diff analysis for secrets, debug statements, conflict markers, `.env`.
- `validator.py` (`PreCommitValidationEngine`): 5 validation profiles (`quick`, `standard`, `full`, `security`, `release`).
- `commits.py` (`CommitManager`): Conventional Commit suggestion, staged validation, approval-gated commit.
- `remotes.py` (`PushPullManager`): ahead/behind checks, approval-gated push, force-push guard, pull/fetch.
- `conflicts.py` (`ConflictAssistant`): conflict marker inspection & Git error diagnosis.
- `release.py` (`ReleaseManager`): version inspection, release notes, approval-gated tagging.
- `agent.py` (`GitAgent`): unified orchestrator & workflow runner.
