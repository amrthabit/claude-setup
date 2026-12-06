# Caching, tool calls and model calls

How the model is actually called, how tool calls relate to those calls, and how the prompt cache decides what a
turn costs. Facts from the API's caching documentation as of late 2026; check the live page, it moves.

## Model calls and tool calls

A model call (one API request) sends the whole context and gets back one reply. A reply can hold text and any
number of tool calls. The harness runs the tools, appends their results, and calls the model again. So:

```
# LABEL: call-anatomy
one human message = 1 + (number of tool rounds) model calls
one tool round    = one reply's tool calls, however many, run together
    3 tool calls in ONE reply (parallel)   -> 1 model call, then results, then 1 more call
    3 tool calls one after another          -> 3 model calls, each re-reading the whole context
a Stop hook that blocks                     -> 1 more model call
a subagent                                  -> its own context, its own calls, its own cache: starts cold
every tool result stays in the context for the rest of the session (until compaction)
```

Each model call re-reads the full context (see [cost.md](cost.md)). Calls, not messages, are the unit of cost.
That is why independent tool calls go in one reply, why a tool that answers in one line beats one that prints a
page (the page is re-read on every later call), and why subagents are not free.

## How the cache works

```
# LABEL: prompt-cache
the prompt is rendered in a fixed order: tools -> system prompt -> messages
the cache key is the exact bytes up to a marked point (a breakpoint; at most 4 per request)
a later request that starts with the same bytes reads that prefix from the cache
one byte different at position N -> everything after N is a miss and is written again
the conversation only grows at the end, so each call reads all of the last one and writes only the new tail
```

Prices relative to normal input:

```
cache read          ~0.1x   (0.05x on Sonnet 5.5 and Opus 5.5: $0.10 and $0.20 per million)
cache write, 5 min  1.25x
cache write, 1 hour 2x
a read refreshes the timer for free; the timer runs from the START of the request, so a long reply eats it
```

Claude Code asks for the 1-hour cache on a subscription; when the account goes into overage it drops to 5
minutes. Cache entries are also tied to one model and one account.

## What breaks the cache

```
# LABEL: cache-breakers
switching model mid-session      caches are per model: the whole context is written again at the new model
changing thinking or effort      the messages part is written again
adding or removing a tool        tools sit at position 0: everything is written again (an MCP server that
                                 connects mid-session does this)
editing anything earlier         a rules file is read at start, so editing it mid-session does not matter
                                 until the next session; editing history would
a pause longer than the TTL      the entry has expired: the next call writes the whole context again
compaction                       the summary replaces history: a new prefix, written once
```

What does not break it: the reminders, hook output and mid-turn messages the harness appends. They go at the
end, after the cached part.

## What a miss costs

At 50% of a 1M window (500K tokens), one call:

```
             read (hit)   write, 1 hour (miss)   ratio
Haiku 5.5    ~$0.025      ~$0.50                 ~20x
Sonnet 5.5   $0.05        $2.00                  40x
Opus 5.5     $0.10        $4.00                  40x
```

At 10% each of those is a fifth as much. On a subscription the gap is wider still, because reads barely
count there: one miss at 50% on Opus is 2-4% of the week, 75-150 normal calls (see cost.md). So, in practice:

- Coming back after more than an hour to a session at 50% costs about 40 normal turns in one go. A big session
  left overnight is cheaper to restart from its RESUME notes than to continue.
- Switching model is a full write at the new model's price. Haiku to understand something, then back to
  Sonnet, means two full writes: cheap at 10%, real money at 50%. Switch early in a session, or start the
  other model in a fresh session.
- Once the cache is already lost (a pause past its lifetime), switching model costs nothing extra: the next
  call writes the whole context either way, so staying on the same model saves nothing. That is the right
  moment to change model, or effort.
- The primer, rules and tool list sit at the front and never change during a session, so they are written
  once per session (or after an expiry) and then read for almost nothing. A larger primer costs mainly on the
  first call and on every miss, not on every turn.
- A turn that appends more than 20 blocks of content without tool calls in between can outrun the cache's
  look-back (20 positions; a run of parallel tool calls counts as one) and miss. Rare in normal work.

## Seeing it

The API reports `cache_read_input_tokens` and `cache_creation_input_tokens` for every call. In Claude Code the
plan meters (`5h%`, `7d%` on the statusline) are the visible sign: a jump after a long pause or a model switch
is a cache write.
