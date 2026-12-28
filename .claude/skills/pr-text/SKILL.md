---
name: pr-text
description: Writes the title and body for a pull request from the current branch.
disable-model-invocation: true
---
Commits on this branch:
!`git log --oneline main..HEAD`

The change:
!`git diff main...HEAD`

Write the pull request text from the change above, not from memory.
Title: under 60 characters. Body: what was wrong, what changed, how to check it.
Do not claim a test passed unless you ran it in this session.
