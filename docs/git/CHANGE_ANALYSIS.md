# Change Analysis

`ChangeIntelligence.analyze(staged_only=False)` inspects `git diff --name-status` and `git diff --stat` to classify added, modified, deleted, and renamed files into categories (`feature`, `testing`, `documentation`, `security`, `configuration`, `chore`) and flag sensitive files (`.env`, keys, credentials). Never stages files automatically.
