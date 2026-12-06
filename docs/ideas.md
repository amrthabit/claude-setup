# Ideas

The words used across this setup, what each means, and what the setup believes about it. Most of these are
common knowledge among people who work with AI coding agents; the beliefs at the end of each are this setup's.

## The agent starts cold

Every session begins with no memory of the last one. Whatever it knows comes from three places: the model's
training, the text loaded at start (rules, skills, the task brief), and what it reads during the session. So
the whole setup is a question of what text the agent reads, when, and how that text stays true.

Belief: if a fact learned the hard way is not written down, it will be learned the hard way again.

## Continuity

Continuity is the work carrying on across sessions as if one person had done it all. It does not come from the
model; it comes from files. Three kinds of file carry it:

```
rules     slow: how we work (the global rules file, the split of who decides what)
skills    medium: how things work (a system, a tool, its gotchas), updated during work
notes     fast: where this piece of work stopped (a task's NOTES.md "RESUME FROM HERE")
```

Each kind changes at its own speed and must not hold the others' content: a plan for tomorrow in a skill rots
within a day; a hard-won gotcha in a task note is lost when the task ends.

Belief: a new session should need one word to resume ("start"), and nothing pasted.

## Context

The context window is everything the model sees at once: the loaded text, the conversation, every file and
tool output read so far. It is large but not free. Early on, the agent has not yet learned the place and makes
more mistakes. Late in a long session, attention spreads thin and older details blur; the tool may also
summarize old turns.

Belief: the sweet spot is roughly a third to a half full. Keep related work in a warm session; send a new big
piece of work to a fresh session with a written brief. Prefer tools that answer in one short line over reading
large files.

## Conventions vs hooks

A convention is a rule written in text that the agent is asked to follow ("record every request in the asks
list"). A hook is a script the tool runs at a fixed moment (session start, before a command, after a reply)
that can add text, refuse an action, or keep the agent working.

A convention costs nothing to add and bends to judgment, but it is forgotten under load. A hook always runs,
but it is code to maintain and it cannot judge.

```
a rule is broken once      -> write it down, sharper (convention)
the same rule broken twice -> make it a hook that reminds or refuses
the check is mechanical    -> a hook that fails loudly beats any text
```

Belief: hard limits beat conventions. A size budget that fails the build forces reuse; a rule that only asks
gets read and ignored.

## Skills

A skill is a markdown file the agent can load: a description line (used to decide when it is relevant) and a
body of durable knowledge. Some skills are primed (loaded into every session at start); the rest load on
demand. See [skills.md](skills.md).

Belief: updating skills is part of the task, not a follow-up. The agent does it in the same turn, unasked.

## Memory

Some tools offer an automatic memory store. This setup turns it off: knowledge lives in skills and repo docs,
where a human can read and correct it. See [memory.md](memory.md).

## Handoff

A handoff is the written state that lets the next session continue: what was done, what is open, which
decisions were made. It goes in the task folder's NOTES.md, not in chat, not in a skill. See
[handoff.md](handoff.md).

## Who calls what

The agent is fast with text and dense logic; the human has eyes, hands, and memory over months. So the agent
decides code, tools, docs and investigation, and reports in a line; the human decides look and feel, what
exists at all, priorities, and anything touching the physical world. See [rules.md](rules.md).

Belief: when a call is the agent's, it never hands it back as a question.

## Investigate before changing

Read the logs and take a baseline before touching anything; state the cause with evidence; change one thing;
measure again. A broken state left for the agent is evidence: do not restart it first.

## Simplify first

Before adding, ask what can be deleted. Every change reports its net line count. A fix that shrinks the code
beats one that grows it.

## One session at a time

The human works with one live session. Work that deserves its own session gets a written brief in a task
folder instead of being started in the current one. Compute is respected; parallel agents are not the default.

## What this setup wants next

- The agent as a steady colleague: picks up any folder cold and is useful in its first minute.
- Fewer rounds per result: show the finished thing, then refine.
- Everything in plain text and standard tools, so it still works in fifteen years on a machine that does not
  exist yet.
