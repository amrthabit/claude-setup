# Handoff: briefs, RESUME, start

## The brief

When a session finds work that deserves its own session, it does not start it. It writes a brief in a new
work folder (`~/tasks/NN-slug/CLAUDE.md`, see [layout.md](layout.md)) and tells the human one line:

```
cd ~/tasks/NN-slug/ && claude      then type: start
```

A brief is written for a cold reader:

```
# LABEL: task-brief
title with the label
On "start": what to read, in order
Goal         what and why, in a sentence or two
What exists  paths, read-only pointers; point at sources, never copy them
Approach     a short numbered plan, as pseudo-code
Open calls   decisions only the human can make, with a recommendation each
Constraints  what must not happen
Done looks like
Where we were  what the human was doing, the mood, open threads, so the session carries the context, not
               only the task; signed by the session that wrote it
```

## RESUME FROM HERE

The working session keeps `NOTES.md` current: a "RESUME FROM HERE" section at the top (where it stopped, what
is next), then dated lines for decisions and findings. It is written as work happens, not at the end, so a
crash or a cleared session loses nothing.

## start

```
# LABEL: start-resume
the human types: start   (optionally with the situation: "start, guests over, research only")
the session:
    reads the brief (loaded automatically) and NOTES.md RESUME
    follows the brief's "On start" reads
    looks around: git status, the tools the brief names
    last: reads the end of the previous session's screen transcript
        where it and RESUME disagree, the screen wins (it is newer); fix RESUME first
    gives a short brief of where things stand, then works
```

Claude Code saves every session as a transcript file (one JSON line per message) under
`~/.claude/projects/`, in a folder named after the starting directory. A small tool that prints the last part of
the previous transcript for a folder is all the screen check needs.

The screen transcript check exists because a session can stop between doing something and writing it down.

## Ending a session

```
# LABEL: session-end
finish the in-flight work and verify it; nothing half done
update NOTES.md RESUME: done, open, decisions
the human runs /clear, then types start; nothing is pasted
```

Outside a task folder, the handoff is a short block in chat to paste into the next session; if it is too big,
the full version goes to one fixed temporary file that the next session reads at start and then deletes.

Handoff notes never go into skills: they rot within a day and clutter knowledge that should last.

## Sessions talking to each other

Sessions on one machine can find and message each other (Claude Code lists them and sends messages between
them). A task session can ask the session that wrote its brief a question while that one is still open. The
brief still carries everything: a live link is a convenience, not the handoff. Between machines, a small
mailbox service on the local network does the same job: each session announces itself and can leave messages
for a session on another laptop.

## Done

The finishing session writes "DONE date: one line" at the top of the brief and ticks the asks list. The folder
stays as the record.
