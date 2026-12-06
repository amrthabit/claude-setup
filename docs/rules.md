# Rules and who calls what

## The global rules file

`~/.claude/CLAUDE.md` is loaded into every session, in every folder. It holds how we work, not how any system
works. It can include other files with `@file.md`; this setup keeps the split of who decides what in its own
file (`@owners.md`) so it can be read on its own.

What belongs there:

```
how sessions start and hand off     (see handoff.md)
where knowledge goes                 skills and repo docs; memory off
the asks list                        record every mid-turn request (see asks.md)
labels                               one name per feature (see labels.md)
docs in every repo                   a docs/ folder, one short page per subsystem, mechanism and why, updated in
                                     the same commit as the behaviour
look before you build                prove a capability does not exist before writing it
release mode                         when a release is near: bug fixes, simplification and polish only;
                                     new features wait, or go behind one switch that is off by default
show the code                        every reply that touches code quotes a short snippet from each file, so
                                     the human can catch a mistake by eye
```

Each rule carries its reason and the date it was set, so a later session can judge an edge case instead of
following the letter. Rules are short; when one grows a procedure, the procedure moves to a skill.

## Who calls what

The split follows what each side is good at.

```
# LABEL: who-calls-what
the agent decides, does it, and reports in one line:
    all code and its internals: structure, names, algorithms, libraries, how a bug is fixed
    tools and test instruments; a flaky tool is fixed, not reported
    text: docs, skills, rules files, comments, commit messages
    investigation: logs, baselines, finding the cause
    checking what the human will actually see and press, before and after a change
the human decides; the agent proposes and waits:
    look and feel judged by eye, ear or hand
    what each screen and key does for a person; what exists at all
    priorities and long-term plans
    anything touching the physical world or people using it right now
```

A call that belongs to the agent is never handed back as a question. The human's role is to object, not to
approve each step.
