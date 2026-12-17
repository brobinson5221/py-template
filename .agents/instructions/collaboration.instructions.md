# Working with another agent

Part of [AGENTS.md](../../AGENTS.md) and binding the same way.

Claude Code implements changes and Codex reviews them. If Claude Code runs out of
usage and the owner hands the task to Codex, Codex resumes from the existing branch
and PR. Neither tool sees the other's chat history, so everything the other agent
needs lives in the repository and on GitHub.

## Plan, build, review

1. Write the plan in a file in the working tree. Run a Codex adversarial review on
   it and fix blockers before building.
2. Build on a `claude/<type>/<lowercase-kebab-description>` branch (`codex/...` for
   Codex-authored work).
3. Run a normal Codex review on the code: `/codex:review --base origin/<base>` with the
   PR's base branch, or `@codex review` in a
   PR comment.
4. Label each finding blocker, should-fix, or nit. Fix blockers and should-fixes in
   new commits. List nits as follow-ups.
5. Review again after each push that changes code.

A **blocker** is a bug a normal, documented run hits: wrong or stale results, lost
data, a security hole, a wrong exit code, or broken tests or CI. Only a blocker
holds up a merge.

Stop after three review rounds and ask the owner before another. If a blocker is
still open or its fix is unreviewed, the PR stays blocked until then.

Documentation-only changes need no code review. A plan for code work still gets its
adversarial review. If Codex is unavailable, run one self-review and record its
scope and result in the PR.

## Running the review from Claude Code

Claude Code cannot start `/codex:review` itself. It runs the plugin's script, using
the PR's actual base branch. Fetch it and commit first, since a branch review
sees only committed changes:

```sh
CODEX="$(ls -d ~/.claude/plugins/cache/openai-codex/codex/*/ | tail -1)scripts/codex-companion.mjs"
node "$CODEX" adversarial-review --wait --scope working-tree "Review the plan in <plan file>"
node "$CODEX" review --wait --base origin/<base> --scope branch
```

## Handoff and merge

Before handing over a task, record in a PR comment (or, without authorization to push,
in a note in the working tree): the last
commit, remaining work, checks run and their results, and the next step.
The owner merges.
