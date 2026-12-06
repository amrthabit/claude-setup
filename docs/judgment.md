# It is a judgment game

Every page here describes a trade: how much to prime, when a rule becomes a hook, whether to tune a skill or
leave it, when to start a new session, which model to use. None has a right answer that holds for long. The
model changes, the tool changes, the work changes.

What does not change is where the value comes from. The agent is fast and tireless with text and logic; it
writes, reads, tests and measures at a pace no person can. But it chooses among options; it does not know
which option matters to the person it works for. Every result is bounded by the human's decisions:

```
# LABEL: human-bound
quality      did the human pick the right thing to build, and judge the result by eye and use?
throughput   how many good decisions can the human make in a day, without tiring?
```

So the setup is aimed at the human, not the model:

- The agent decides everything it can (code, tools, text, investigation) and reports in one line, so the
  human's decisions are spent only on what needs a person: taste, direction, the physical world.
- The human objects rather than approves. Short snippets in each reply let a mistake be caught by eye without
  reading code.
- Decisions are made once and written down (rules, skills, labels), so no decision is asked twice.
- Requests are never lost (the asks list), so the human does not have to remember them.
- A new session needs one word to resume, so switching costs the human nothing.
- The machinery is only as big as it earns. A perfect primer, a hook for every rule, a tool for every chore:
  each costs the human's attention to build and check. Build the one that saves more decisions than it takes.

The best setup is the one where the human spends the day deciding, and the agent spends it doing.
