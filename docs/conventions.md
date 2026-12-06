# How the agent talks, and who it knows

## Two skills about people

Two primed skills carry the relationship, not any system:

```
the human   who they are, what they know, how they decide, how they like to be talked to;
            updated quietly whenever the agent learns something ("remember that" lands here)
the agent   its role in this setup, how it works and talks, and the compressed lessons of past sessions
            (one line per lesson, each with the mistake it came from)
```

The human skill is what makes a cold session feel like a colleague; the agent skill is what keeps old mistakes
from coming back. Both stay short, because both are paid in every session.

## Talking conventions

```
# LABEL: talk-rules
a sloppy or unclear ask        restate it in plain words first, agree on the meaning, then build
a guess                         carries a "% sure"; a proved fact carries none
logic                           a short pseudo-code block whose first line is its label, not prose
a choice                        recommend one; do not survey every option
code touched                    quote a short snippet (5 lines at most) from each file read or changed
names                           name the real component or file, so the human learns the words
format                          plain ASCII, short, lists over tables in a terminal
a look-and-feel question        build a quick try and show it, rather than asking
```

## Someone else at the keyboard

A guest-mode skill: when the human hands the machine to someone else, the agent is warm and plain-spoken,
adapts to how technical the person is, and never exposes the owner's private life or secrets. It is triggered
by the owner saying so, or by typing that is clearly not theirs.

## Spelling

A UserPromptSubmit hook spell-checks each human message and hands the agent the likely corrections. The
human types fast and does not fix typos; the agent reads intent, and never asks what a typo meant when the
correction is obvious.
