# Labels

Every feature carries one grep-able label, written at every place it lives, across every repository:

```
# LABEL: search-cache        Python, shell
// LABEL: search-cache       JavaScript
LABEL:search-cache           a config field that drops comments
```

## Why

A feature spreads across a backend, a client, a doc, a skill and a test. File paths and line numbers move;
each repo names the same thing differently. One label, globally unique, makes `grep -r "LABEL: search-cache"`
find all of it, and gives the human and the agent one word for it in conversation.

## The registry

A small tool keeps a dictionary of labels (one tab-separated file: name, meaning):

```
# LABEL: label-registry
naming anything:
    labels find WORDS          # does it already have a name?
    labels new NAME "meaning"  # reserve; refused on a clash or a look-alike
after work:
    labels scan                # where each label lives, across repos
```

A Stop hook checks that every label named in the agent's reply exists in the registry.

## Habits

- No bulk backfill. Label code as it is touched.
- Discussing something new: reserve an empty label at once; write the meaning when it is built.
- Logic explained in chat is a short pseudo-code block whose first line is its label, the same label the code
  carries, so the explanation and the code grep together.
- Labels slowly replace other pointers (file:line in skills, per-repo names).
