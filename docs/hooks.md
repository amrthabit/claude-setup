# Hooks

## How a hook works

A hook is a command Claude Code runs at a named moment. It is wired in `~/.claude/settings.json`, receives a
JSON description of the event on standard input, and answers through its exit code and standard output.

```
# LABEL: hook-events (the ones this setup uses)
SessionStart       before the first turn; stdout becomes context
UserPromptSubmit   on each human message; can add context, or stop the message
PreToolUse         before a tool call; can deny it with a reason the agent sees
PostToolUse        after a tool call; output reaches the agent as feedback
Stop               when the agent ends its reply; exit 2 (or decision "block") keeps it working
```

```json
{"hooks": {"PreToolUse": [{"matcher": "Bash",
  "hooks": [{"type": "command", "command": "~/.claude/hooks/bash-guard.py"}]}]}}
```

Rules for writing one:

- First comment line says what it does and its label, so a generated list of hooks can describe itself.
- Never block on error. A crashing hook exits 0 and stays silent, unless blocking is the point.
- Silent when there is nothing to say. A hook that talks every time trains the agent to ignore it.
- Fast. It runs on every event of its kind.

## When a rule becomes a hook

```
# LABEL: rule-to-hook
the agent breaks a written rule
    once  -> sharpen the text, add the reason
    again -> a hook: remind at the moment it matters, or refuse the action
the check is mechanical (a pattern, a size, a path) -> hook from the start
the check needs judgment -> stays a rule
```

## Hooks in this setup

```
SessionStart      primer loader: the primed skills into context (see skills.md)
                  a generated map of every installed hook, so the agent knows what runs around it
UserPromptSubmit  spell check of the human's message: the agent sees likely typos and reads intent, not letters
                  a misroute check: a message that looks meant for another session gets flagged
                  a known phrase: when the whole message matches a phrase in a table ("lights off", "pause"),
                  the hook runs its command and stops the message: no model call, zero tokens
PreToolUse        a shell guard: refuses a few commands with a reason (destructive deletes, force pushes)
                  a privacy guard: refuses any tool touching a folder only some sessions may read
PostToolUse       after an ask is logged: three questions before solving it (what will I learn, is it worth
                  writing down, is there a tool that makes this and future asks easier)
                  rule drift: when a command shows a written rule is out of date, say so
                  skills autocommit: every change under the skills folder becomes a local git commit
Stop              label check: a label named in the reply must exist in the registry
                  web cache: a turn that used the web may not end until what it learned is saved to a cache
                  folder, so the same research is never paid for twice
A timer, not a hook: every hour, each repository with commits not on a remote is pushed. One dead laptop must
never lose work.
```

Two are included as examples: [../hooks/primer-load.sh](../hooks/primer-load.sh) and
[../hooks/bash-guard.py](../hooks/bash-guard.py).
