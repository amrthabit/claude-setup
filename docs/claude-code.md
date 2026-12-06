# Claude Code, technically

The mechanics this setup is built on: what loads, when, how big it may be, and what it costs. Some of this is
documented; much of it was found by testing, and the tool changes between versions. Each fact says which.
Re-test anything that matters to you.

## What is in the context window, in order

```
# LABEL: context-stack
1 the system prompt and tool definitions          the tool's own; you do not control it
2 the global rules file ~/.claude/CLAUDE.md        plus every @file it includes
3 the folder's CLAUDE.md                           the one in the folder the session started in
4 the skill index                                  one line per skill: name + description
5 SessionStart hook output                         the primed skills, a hook map, anything a hook prints
6 the conversation                                 every message, tool call and tool result, growing
7 reminders injected mid-turn                      the skill index again, hook feedback, mid-turn messages
```

1 to 5 are paid in every session before the first word. 6 grows until the window fills; then the tool
summarizes older turns (compaction), and detail in them is lost. Anything that must survive compaction belongs
in a file, not in the conversation.

A rough rule for sizes: one token is about four bytes of English text. A 40 KB primer is about 10,000 tokens.

## Rules files

- `~/.claude/CLAUDE.md` loads in every session; a `CLAUDE.md` in the starting folder loads too (documented).
- `@path` inside a rules file includes another file (documented). This setup keeps the split of who decides
  what in its own file and includes it.
- There is no hard size limit seen, but every byte is paid in every session and competes for attention.
  In the measured setup: about 12 KB of global rules, the largest single block of always-loaded text after the primer.

## Skills: the limits found by testing

```
# LABEL: skill-limits (empirical; re-test on your version)
discovery      ~/.claude/skills/NAME/SKILL.md, and .claude/skills/ in the starting folder; one level deep only
               a nested folder (skills/group/NAME/SKILL.md) is not found; a symlink to one is
name           the folder name routes the skill; the front-matter name is convention
index          one line per skill (~150 chars) in every reminder; re-read from disk on each refresh
description    cut at ~250 chars in the index: trigger words past that are invisible
body           loaded only when invoked; cached for the session after the first load
               (edit a body mid-session and re-invoke: you get the old one; Read the file to see the new)
clash          same name at user and project level: both listed, the user-level body wins
scale          ~30 skills is comfortable; 100+ crowds the index
```

The description is the only thing the model sees when deciding to load a skill. Tune it for matching (name the
situations, in the words those situations use); tune the body for doing.

## Hooks: the limits

```
# LABEL: hook-limits
events     33 kinds at the time of writing (documented); this setup uses SessionStart, UserPromptSubmit,
           PreToolUse, PostToolUse, PostToolBatch, Stop
input      JSON on stdin: the event, the tool and its input, the session id, the transcript path
output     exit 0 + stdout: context (SessionStart, UserPromptSubmit) or feedback (PostToolUse)
           exit 2 + stderr: block (PreToolUse denies the call; Stop keeps the agent working)
           JSON on stdout for finer control: permissionDecision deny/allow, additionalContext, continue:false
size       output over ~10 KB is cut to a ~2 KB preview with the rest saved to a file (empirical)
           -> anything a hook injects must fit under ~9 KB per hook, or be split across hooks
timing     a hook runs on every event of its kind; a slow one taxes every turn
Stop       a Stop block is a new model request: the agent keeps working with cached context;
           stop_hook_active in the input says it has already been re-run once (avoid loops)
display    a MessageDisplay hook changes what the human sees, never what the model sees
mid-reply  no hook can put a value into a reply while it is being written
```

The ~10 KB cut is why the primer is chunked: once it grew past that, every session silently received a short
preview and lost the rest, and nothing failed. Now the loader packs skills into chunks under 9 KB, one
SessionStart hook per chunk, and prints a warning when any single skill is over budget.

## The primer: how big

In the measured setup: 47 skills, about 440 KB of skill text in all. 11 are primed, about 40 KB (about 10,000
tokens) in six chunks: under a tenth of the knowledge, loaded every time. The rest loads on demand.

```
# LABEL: primer-size
prime a skill when:   missing it once costs more than carrying it every session
                      (who the human is, how to talk, how to investigate, labels, writing style)
leave it on demand:   it is about one system and its description triggers reliably
per skill:            under ~9 KB (one hook chunk); dense, pseudo-code over prose
in all:               small against the window; the cost is attention more than tokens
```

There is no ideal number. A bigger primer means fewer wrong turns early in a session and more tokens and
dilution every session; a smaller one means the agent sometimes works without a rule it needed. With prompt
caching, the repeated primer is cheap to re-read within a session; it is the first read, and the attention it
takes from the task, that cost.

## Chasing the ideal costs too

Trimming a skill by 2 KB saves about 500 tokens a session. The session that trims it spends thousands, plus
the human's attention to check that nothing important went. If it is not a big win, it waits until the skill
is touched anyway.

```
# LABEL: tune-or-not
worth it now:   a hard limit is crossed (a hook output cut, a skill over budget): fix at once
                a skill fires wrong or not at all: fix the description
worth it later: anything else that only makes the primer tidier: do it when the file is touched
never:          a tuning session the human must supervise for a saving nobody will feel
```

## Context, sessions and cost

- Warm beats cold up to a point: a session that has read the place makes fewer mistakes. Past roughly half
  the window, older detail blurs and compaction looms; start a fresh session from a written brief.
- Subagents start cold and re-read what the main session already knows: expensive by default.
- Tool output is context: a command that prints 10,000 lines costs the same as reading them. Tools that print
  one line of answer are the cheapest context there is.
