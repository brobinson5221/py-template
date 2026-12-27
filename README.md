# Python project template

Start a Python 3.15 project with uv dependency management, Ruff linting and
formatting, and Conventional Commits enforced through pre-commit and Commitizen.
GitHub Actions checks linting, formatting, types, workflow security, and tests on
every pull request and every push to `main`.

This is a bare starting point: add your own source files when you need them. The
one test in `tests/` is a placeholder to replace. There is no application entry
point or package build configuration.

## Create your project

1. Select **Use this template → Create a new repository** on GitHub.
2. Give your new repository a name, then clone it:

   ```sh
   git clone https://github.com/YOUR-USERNAME/YOUR-PROJECT.git
   cd YOUR-PROJECT
   ```

3. In [pyproject.toml](pyproject.toml), change `project.name` from `py-template`
   to your project name. Replace this README with your project's documentation
   after setup.

> [!NOTE]
> If you are maintaining the original template, enable **Settings → General →
> Template repository** on GitHub to make **Use this template** available.

## Set up locally

Install Git and [uv](https://docs.astral.sh/uv/getting-started/installation/), and
keep both available on your PATH. From your new project's directory, run:

```sh
uv lock
./scripts/setup.sh
```

On Windows, run these in Git Bash.

`uv lock` updates the lockfile after renaming the project. uv uses the Python
3.15 pin in [.python-version](.python-version), downloads Python if needed, and
installs the development tools into `.venv`. [scripts/setup.sh](scripts/setup.sh)
runs `uv sync --locked` and installs the hooks, and is safe to run again.

The hook installation enables both `pre-commit` and `commit-msg` checks. Every
developer must install hooks in their own clone; Git does not copy installed hooks.
For later clones of your renamed project, run only `./scripts/setup.sh`.

## Agent setup

[AGENTS.md](AGENTS.md) holds the rules for coding agents. Claude Code reads it
through [CLAUDE.md](CLAUDE.md). Claude Code implements and Codex reviews, as
described in [collaboration](.agents/instructions/collaboration.instructions.md).

For Codex reviews from Claude Code, install [Node.js](https://nodejs.org/) and keep
it on your PATH. Then:

1. Trust the folder when Claude Code asks, and install the `codex@openai-codex`
   plugin if prompted.
2. Run `/codex:setup` to check the Codex CLI and sign in.

`@codex review` on a pull request also needs Codex connected to your GitHub
repository.

Skills live in `.agents/skills/`, and `.claude/skills/` links to them. On Windows,
turn on Developer Mode and run `git config --global core.symlinks true` before
cloning. In an existing clone, run these commands, which replace only the four
links. Run them in Git Bash. If `git status` shows edits to the links, save those first.

```sh
git config core.symlinks true
cd .claude/skills
rm commit-message-storyteller create-pr ponytail-review pr
git checkout -- commit-message-storyteller create-pr ponytail-review pr
cd ../..
```

Without this the links arrive as plain text files and Claude Code finds no skills.

## Develop

Add dependencies with uv:

```sh
uv add requests
uv add --dev pytest-mock
```

These are examples; neither dependency is included in the template. Commit
`pyproject.toml` and `uv.lock` whenever dependencies change. Keep `.venv` out of Git.

Check and format your code:

```sh
uv run ruff check --fix .
uv run ruff format .
uv run ty check
uv run pytest tests --cov
uv run zizmor --offline .github
uv run pre-commit run --all-files
```

Ruff uses a 100-character line length and the lint rules configured in
[pyproject.toml](pyproject.toml). Adjust those rules to suit your project.

## Commit changes

Stage your changes, then use Commitizen's prompts:

```sh
git add .
uv run cz commit
```

Ordinary commits work too, using a Conventional Commit message:

```sh
git commit -m "feat: add CSV import"
```

Ruff checks staged Python files before committing; Commitizen validates the commit
message. If Ruff edits files, review and stage the changes, then retry the commit.

## GitHub checks

The [Checks workflow](.github/workflows/checks.yml) installs locked dependencies
with Python 3.15 and runs:

```sh
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked zizmor --offline .github
uv run --locked ty check
uv run --locked pytest tests --cov
```

Check results in your repository's **Actions** tab. CI reports errors without
editing files. Coverage is only reported and never fails the run. CI does not
validate individual commit messages.

The [PR title workflow](.github/workflows/pr-title.yml) checks pull request titles
against Conventional Commits, for example `docs: clarify template setup`. It runs
when a PR is opened, updated, reopened, or its title is edited. Direct pushes do
not trigger this workflow. Use squash merging with the PR title as the commit
message to carry the validated title into your project's history.

[Dependabot](.github/dependabot.yml) opens weekly update pull requests for Python
packages and GitHub Actions, seven days after a release. Turn on Dependabot alerts
and security updates under **Settings → Code security**; the file alone does not.
