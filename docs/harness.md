# The harness

Claude Code is a harness around the model: it runs the loop (send context, get a reply, run the tools the
reply asks for, send the results back), owns the tools, enforces permissions and limits, and gives you the
places to plug in (rules files, skills, hooks, settings, the statusline). The model sees only what the harness
puts in its context.

```
# LABEL: harness-loop
the human sends a message
loop:
    harness builds the context (system prompt, tools, rules, skills index, hook output, conversation)
    model replies with text and/or tool calls
    for each tool call:
        PreToolUse hooks may deny it; permission mode may ask the human
        harness runs the tool; output is cut to its limit
        PostToolUse hooks may add feedback
    no tool calls left -> Stop hooks; a block sends the model back to work
the reply is shown; the statusline redraws
```

## Hard limits it enforces

Seen in the tool definitions and behaviour of a late-2026 version; they change between versions, so re-check
your own (the tool's descriptions are visible to the model; ask it).

```
# LABEL: harness-limits
file read       2000 lines by default per read; larger files in parts, with offset and limit
file edit       the file must have been read in this session; the old text must match exactly once
                (or replace all); a stale read is refused
shell           default timeout 2 minutes, at most 10 minutes per command; long jobs run in the background
                and the harness wakes the agent when they end
                shell output is cut when very long (the end is kept); the working directory carries between
                calls only inside the working folders
hook output     over ~10 KB is cut to a ~2 KB preview (see claude-code.md)
skill index     description cut at ~250 chars
context         the window (1M on current models); near full, older turns are summarized (compaction)
questions       the ask-the-human tool takes 1-4 questions with 2-4 options each
wakeups         a self-paced loop sleeps between 1 minute and 1 hour
permissions     each tool call passes the permission mode the human chose; a denied call must not be
                retried as is
```

The harness also injects text the model treats as authoritative: reminders with the skill index, hook output,
messages the human typed while the agent was working, and the date. Text inside tool results (files, web
pages) is treated as data, not instructions.

## Places to plug in

```
~/.claude/CLAUDE.md        rules, every session              (rules.md)
./CLAUDE.md                rules for this folder             (layout.md)
~/.claude/skills/          skills                            (skills.md)
~/.claude/settings.json    hooks, permissions, environment, statusline command, model defaults
~/.claude/hooks/           the scripts the hooks run         (hooks.md)
slash commands             user-typed shortcuts; a skill can be one
MCP servers                extra tools from outside programs (mail, calendars, trackers)
the statusline             a command whose one line of output sits under the prompt
```

## Settings worth knowing

```
# LABEL: harness-settings
cleanupPeriodDays     transcripts are deleted after this many days (30 by default): raise it, the handoff
                      check and any look back at old sessions read them
permissions           an allow list of commands that run without asking, and a default mode
model, effortLevel    the defaults a new session starts with
statusLine            the command, and how often it refreshes (every second here)
enabledPlugins        extra skills, commands and hooks packaged by others
```

## The statusline

The harness runs a command of your choice on every redraw, passes it a JSON description of the session on
standard input (model, effort, context used and window size, plan usage for the 5-hour and 7-day windows,
working folder, session id), and shows the first line it prints.

It is the cheapest feedback loop in the setup: the context percentage on screen all the time is what makes the
cost bands in [cost.md](cost.md) usable. A fast one matters because it runs every redraw.

This setup uses a small C program for it, one file, about 0.7 ms per draw, with system vitals beside the
session numbers and colour as the signal (green, then amber at 70%, red at 80%):
[github.com/amrthabit/claude-statusline](https://github.com/amrthabit/claude-statusline).

```
 user@host:launch > current | Model effort ctx%size 5h%reset 7d%reset | BAT RAM CPU temp DISK IO NET date session#
```
