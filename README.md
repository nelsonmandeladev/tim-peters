# tim-peters

A small [Claude Code](https://claude.com/claude-code) skill that steers AI coding agents toward readable, simple, honest code. It is based on *The Zen of Python* (PEP 20), which Tim Peters wrote in 1999.

The skill turns the 19 aphorisms into practical guidance that works in any language, not just Python. It covers naming, flat structure, explicit dependencies, error handling, not guessing at unclear requirements, and avoiding abstractions nobody needs yet. It ends with a short checklist the agent runs before handing code over.

## Install

Copy the folder into your skills directory:

```bash
# For all your projects
git clone https://github.com/nelsonmandeladev/tim-peters ~/.claude/skills/tim-peters

# For one project only
git clone https://github.com/nelsonmandeladev/tim-peters .claude/skills/tim-peters
```

The skill triggers on its own whenever the agent writes, refactors or reviews code.

## Tests

[`evals/`](evals/) contains three test cases: refactoring a messy Python function, writing a settings loader, and writing a TypeScript duration parser. Each case has checks that can be verified. Run them with:

```bash
claude plugin eval . --allow-tools Write,Edit,Bash --scaffold
```

In a first run, the model scored the same with and without the skill (14 of 15 checks), because it already writes fairly clean code. The skill's effect showed up in judgment calls the checks didn't capture: it asked about unclear requirements instead of guessing, and it didn't add features nobody asked for.
