# Skills

## What a skill is

A folder in `~/.claude/skills/NAME/` holding `SKILL.md`: a front-matter block with a `name` and a one-line
`description`, then a body. Claude Code lists every skill's description at session start; the agent loads a
body when the description matches the work. A skill can carry tools and reference files beside SKILL.md.

```
---
name: investigate
description: How to investigate any bug or "it still doesn't work" report: logs and baselines first.
---
# Investigate before changing anything
...
```

The description is the trigger: it should name the situations, not summarize the content.

## Primed skills

Some knowledge is needed in every session no matter the task: who the human is, how the agent should talk,
the habits that save tokens, how to investigate, the writing style, the label convention. Waiting for the
agent to decide to load these fails exactly when they matter.

So a SessionStart hook prints them into the session's context. The list lives in one skill, `primer`, between
two markers; the loader reads the list and emits each listed skill in full.

```
# LABEL: primer-load
at session start:
    read the names between the markers in primer/SKILL.md
    pack the skills into chunks under ~9 KB          # the tool cuts larger hook output to a short preview
    one SessionStart hook per chunk (load.sh 1, load.sh 2, ...)
    a skill over the budget prints a warning: shorten it now
```

The chunking exists because the hook output was once cut silently and every session lost the primer. The
per-skill budget is a hard limit on purpose: it forces skills to stay dense. See
[../hooks/primer-load.sh](../hooks/primer-load.sh) for a working loader.

## Keeping skills current

```
# LABEL: skill-upkeep
update the owning skill in the same turn, unasked, when:
    a new device, path or capability appears
    a path is proven dead (write why, so nobody tries it again)
    a gotcha costs more than one attempt
    a skill turns out to be wrong (fix it; do not just work around it)
then say in one line what was updated
```

Rules for the content:

- Durable knowledge only. No "next time, do X" notes; those go in the task's NOTES.md.
- Edit the skill that owns the topic; make a new one only when none does.
- Procedures as short pseudo-code blocks headed by a label; facts as plain lines.
- Keep the history in git: a hook commits every change under the skills folder locally, so a bad edit can be
  rolled back.

## Skills worth having

Generic ones any setup benefits from: how to investigate, habits for spending tokens well, keeping skills
current, the writing style, the label convention, a startup readiness check for a new task. Then one skill per
system you own (a service, a device, an app), holding how it works and what has gone wrong before.
