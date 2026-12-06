# Models and running lean

This setup runs on the lowest paid plan (1x usage) and finds it is enough. The trick is not a bigger plan; it
is spending tokens well and picking the model for the job.

## Which model

```
# LABEL: model-choice
Sonnet   the daily driver: most coding, docs, fixes, investigation
Opus     heavy work: a large refactor, a hard design, a long chain of reasoning
Haiku    anything, including hard tasks, and the first choice when the goal is to understand something
         it refuses more often and asks for human help more often than the larger models: that is a feature,
         it stops where a person's judgment is needed instead of guessing on
         use it a lot when usage is running tight
the largest model   not used: the others cover everything, and lean is the point
```

## Effort

Each model also takes an effort level (low, medium, high, xhigh, max): how much it thinks before acting. Higher
effort means more thinking tokens and slower turns, and pays off on hard problems; routine work does well lower.
The statusline shows the current level. Changing effort mid-session re-writes the cached conversation (see
[caching.md](caching.md)), so set it per session rather than per message.

Switching is fluid: change model mid-session when the work changes shape. The written record (rules, skills,
notes) is what makes a smaller model good, because it does not have to rediscover the place.

## Spending tokens well

- A short check at the start of anything: is work at risk, is there a one-shot improvement, has this been
  solved before (skills and labels first, never re-solve). Most of the time the answer is "nothing to do".
- Tools that answer in one line. Reading a large file to find one value is the expensive path; a small tool
  that prints the value is the cheap one. The second time a chore is done by hand, it becomes a tool.
- No subagents by default. Each starts cold and re-derives context the main session already has.
- Keep the primed text small. It is paid for in every session.
- One live session at a time; big new work gets a brief and its own session later.
- Show the finished result, then refine: fewer rounds is fewer tokens.
