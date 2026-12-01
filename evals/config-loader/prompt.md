---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Write me a Python module settings.py for a small CLI tool. It should load settings from a settings.json file (path given as an argument), and any setting can be overridden by an env var named MYTOOL_<KEY uppercased>. Settings we have right now: db_url (string, required), timeout (int, default 30), debug (bool, default false). Save it as settings.py.
