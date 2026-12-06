# The asks list

A human talks while the agent works. A request typed mid-turn arrives beside a tool result and is easy to
answer once and then lose. The asks list makes every request a line in a file the moment it arrives.

```
# LABEL: asks-list
a request arrives (any time, any session)
    append "- [ ] request" to ~/asks.md, at once, before working on it
work through the open lines one by one
done and verified -> "- [x]"
a request that can wait for later -> tag it with the version it belongs to, and keep going
```

## The sweep

A long list is never read in full. A small tool prints the last few open lines plus a few random older ones:

```
# LABEL: asks-sweep
every pass: show the last 5 open + 3 random older open
read each; act only if needed
```

The random sample means old asks resurface by chance, so over many passes nothing is missed, however small,
without reading the whole file each time.

## Why a file

It survives the session, it is shared by every session on the machine, and the human can read it. A hook
reinforces it: right after a line is added, it puts three questions in front of the agent (what will I learn,
is it worth writing down, is there a tool to build first).

The list itself is private: it is the human's life in one file. Only the method is shared here.
