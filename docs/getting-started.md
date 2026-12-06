# Getting started

The smallest version of this setup, from an empty home directory, in the order that pays off soonest. Each step
works on its own; stop wherever it is enough.

```
# LABEL: setup-from-zero
1 rules     ~/.claude/CLAUDE.md: how you work (start with five lines: who decides what, where knowledge goes,
            memory off, record every request, one-line commits). Add a rule each time you correct the agent twice.
2 tasks     mkdir ~/tasks; one folder per piece of work, a CLAUDE.md brief and a NOTES.md in each.
            Rule in step 1: "on start, read the brief and NOTES.md RESUME; keep RESUME current as you work".
3 asks      touch ~/asks.md; rule: "record every request mid-turn as - [ ] line; tick it when verified".
4 skills    ~/.claude/skills/NAME/SKILL.md for the first system you explain twice. Description = when to use it.
5 primer    once 3+ skills matter in every session: the primer skill + hooks/primer-load.sh as SessionStart hooks.
6 guard     hooks/bash-guard.py as a PreToolUse hook, with the commands you never want run.
7 statusline  context percentage and plan usage on screen (see harness.md).
8 labels    when features start spanning repos: one LABEL per feature, a registry file (see labels.md).
9 tracker, tickets  when there are enough task folders that something must look across them (see layout.md).
```

## settings.json for the two example hooks

```json
{
  "hooks": {
    "SessionStart": [
      {"hooks": [{"type": "command", "command": "~/.claude/hooks/primer-load.sh 1"}]},
      {"hooks": [{"type": "command", "command": "~/.claude/hooks/primer-load.sh 2"}]},
      {"hooks": [{"type": "command", "command": "~/.claude/hooks/primer-load.sh 3"}]}
    ],
    "PreToolUse": [
      {"matcher": "Bash", "hooks": [{"type": "command", "command": "~/.claude/hooks/bash-guard.py"}]}
    ]
  }
}
```

Add one `primer-load.sh N` line per chunk; `primer-load.sh N` printing nothing means you have enough lines.
Turn memory off in the tool's settings, and say so in the rules file so the agent does not try to use it.

## The primer skill

```
---
name: primer
description: The session-start primer; lists the skills loaded into every session.
---
<!-- begin primes -->
- how-we-work
- investigate
- writing-style
<!-- end primes -->
```

## Check it

Start a session in a task folder and type `start`. It should brief you from the folder's notes without
anything pasted. Ask it what it knows about how you work: the answer should come from the primed skills.
