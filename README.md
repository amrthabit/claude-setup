# claude-setup

How one person sets up Claude Code to work on a whole machine, and why each piece is built that way. It is
mostly ideas and mechanisms, written down in enough depth to rebuild on any system. A few small hooks are
included as runnable examples.

## For

- Someone who uses Claude Code every day and wants it to work like a colleague who knows the place: rules it
  reads at start, skills it loads, hooks that guard and remind it, an asks list so nothing said mid-turn is
  lost, folders that let a new session pick up where the last one stopped, and a plain split of who decides what.
- Someone building their own setup. Each page explains how a part works and why it exists; the scripts in
  hooks/ are short examples to copy from.
- Not for someone who wants a drop-in install. This is one person's setup, written down: copy the ideas, not
  the files.

## Read in this order

0. [docs/getting-started.md](docs/getting-started.md): the smallest version, from an empty home directory.
1. [docs/ideas.md](docs/ideas.md): the big words (continuity, conventions vs hooks, context, skills, handoff)
   and the beliefs behind the whole setup.
2. [docs/layout.md](docs/layout.md): the folders at the root of the home directory: tracker, tickets, tasks.
3. [docs/models.md](docs/models.md): which model for which work, and running lean on the smallest paid plan.
4. [docs/claude-code.md](docs/claude-code.md): the technical limits: what loads when, skill and hook limits,
   context injection, primer size, and what tuning costs.
5. [docs/harness.md](docs/harness.md): the whole harness: the loop, the hard limits it enforces, every place
   to plug in, and the statusline.
6. [docs/cost.md](docs/cost.md): what 10%, 20%, 30%, 40%, 50% context costs per turn and per session, by model.
7. [docs/caching.md](docs/caching.md): model calls vs tool calls, how the prompt cache works, what breaks it,
   what a miss costs.
8. [docs/judgment.md](docs/judgment.md): why it all comes down to the quality and throughput of the human's decisions.
9. The mechanisms, one page each:
   - [docs/rules.md](docs/rules.md): the global rules file and who calls what
   - [docs/conventions.md](docs/conventions.md): how the agent talks, the skills about the human and the agent
   - [docs/skills.md](docs/skills.md): skills, primed skills, and keeping them current
   - [docs/memory.md](docs/memory.md): why memory is off
   - [docs/hooks.md](docs/hooks.md): hooks, and when a rule should become one
   - [docs/asks.md](docs/asks.md): the asks list
   - [docs/handoff.md](docs/handoff.md): task folders, briefs, RESUME, start
   - [docs/labels.md](docs/labels.md): one grep-able name per feature, across every repo
   - [docs/release.md](docs/release.md): publishing private work safely

The setup is system-agnostic: everything is plain text files in folders, and the hooks are short scripts. It
runs the same on Linux, macOS or Windows with WSL.

## Licence

See [LICENSE.md](LICENSE.md).
