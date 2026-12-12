# What a full context costs

Two cases: paying per token on the API (dollars), and a subscription (percent of the weekly limit). They
behave differently; the subscription section is further down.

The statusline shows context use as a percentage of the window (`ctx 12%1M`). That number is the main cost
lever, and it is not linear.

## Why: every turn re-reads everything

The model has no state between requests. Each turn (each human message, and each tool call inside a turn) sends
the whole context again: rules, primer, the conversation so far. Prompt caching makes the re-read cheap, a tenth
of the normal input price or less, but not free (details in [caching.md](caching.md)). So:

```
# LABEL: context-cost
cost of one turn       ~ context size x cache-read price  +  new tokens x full price  +  output
cost of a session      ~ the sum of all its turns
a session that grows steadily to size C over N turns re-reads about N x C / 2 tokens in all
-> per call, the re-read grows with the percentage
-> per session, the re-read part grows with the SQUARE of the percentage reached
-> but output is a floor under every call, so even at API prices the total grows much more gently than the
   square; and on a subscription, where reads barely count, the curve is nearly flat (below)
```

## The numbers

API list prices per million tokens (late 2026; check the live price page). All three models have a 1M window.

```
model        input   cache read      output
Haiku 5.5    $0.10   ~$0.01 (0.1x)   $0.50     prompts up to 100K tokens; above that, 5x: $0.50 in, $2.50 out
Sonnet 5.5   $2      $0.10 (0.05x)   $10
Opus 5.5     $4      $0.20 (0.05x)   $20
```

These assume a warm cache. A miss (a pause past the cache lifetime, a model switch) costs 20-40x a hit; see
[caching.md](caching.md).

The re-read cost of a single call, by how full the window is:

```
ctx    tokens   Haiku 5.5         Sonnet 5.5   Opus 5.5
10%    100K     ~$0.001           $0.01        $0.02
12%    120K     ~$0.006 (5x tier) $0.012       $0.024
20%    200K     ~$0.01            $0.02        $0.04
30%    300K     ~$0.015           $0.03        $0.06
40%    400K     ~$0.02            $0.04        $0.08
50%    500K     ~$0.025           $0.05        $0.10
```

Note the Haiku step: it is priced at 5x above 100K tokens of prompt, which is 10% of its window. Between 10%
and 12% is where Haiku gets five times dearer per token. It stays the cheapest model by far either way.

## The fixed start

A session is not empty when it starts. Measured: about 65K tokens (6.5%) before the first word:
the tool's own system prompt and tool definitions, the rules files, the skill index, and about 10K tokens of
primed skills. That floor is paid on every turn of every session. The primer is a small part of it; the tool's
own prompt and tool list are most of it, and you do not control those.

## In percent of the weekly limit (subscription)

On a subscription the dollars above do not apply. The plan gives a usage allowance per 5 hours and per week
(`5h%` and `7d%` on the statusline). Anthropic does not publish how tokens convert to it, and the meter does
NOT follow the API price list: several independent measurements find that cache reads count for little or
nothing, while cache writes and output count for most. That changes the context curve completely.

```
# LABEL: weekly-pct
measured on one real setup over one week, December 2026, lowest paid plan:
    every call since the weekly window opened, from the transcripts: 2473 calls
    tokens: 99% cache reads (594M), 4.6M cache writes, 1.5M output
    per call on average: ~1,900 tokens written to the cache, ~600 tokens of output
    the meter showed 36% of the week
the read weight is the open question; two published models bracket it:
    reads count ~0          one call at any context: Sonnet ~0.014%, Opus ~0.027% of the week
    reads count ~0.025x     one call at 10%: Sonnet 0.010%, Opus 0.019%; at 50%: Sonnet 0.020%, Opus 0.040%
```

### The main view: turns per 1% of the week

A turn is one message from the human. It is several model calls: in the measured week, 330 turns made
2,494 model calls and 2,263 tool calls, so 7.6 calls and 6.9 tool calls per turn on average (the median turn:
4 calls, 3 tool calls). Turns per 1% of the week, by how full the context is:

```
context   Haiku 5.5   Sonnet 5.5   Opus 5.5   Fable 5.2
10%       200+        10-14        5-7        2-3
20%       ~40         10-11        ~5         2-3
30%       35-39       9-10         4-5        ~2
40%       30-39       8-10         4-5        ~2
50%       26-39       7-10         3-5        ~2
```

Check against the meter: those 330 turns, mostly Opus with many cheap Haiku turns, took the week to 36%: about
9 turns per 1%. That fits the table.

Haiku jumps between 10% and 20% because its price is 5x above 100K tokens of prompt. Haiku and Fable rows assume
the meter weighs models by their API price ratio (Haiku 1/20 of Sonnet, Fable 4x); only the overall mix was
measured.

### Which range

There is no one right context range; it depends on how the work comes:

- One-shot work (a question, a small fix, then done): start fresh each time and stay low, about 5-15%. Every
  turn is cheap and nothing from an old task leaks into the new one.
- Long-running task sessions (one piece of work over many turns, deploys and checks included): a warm session
  pays. Below ~30% the agent is still learning the task; ~30-50% it knows the code and the decisions and takes
  the fewest turns per result; past ~50% each turn costs noticeably more (see the table above) and old context
  starts to crowd the new, so it writes its handoff and the next session starts fresh.

Pick the range from your own work, write it in the rules file, and let the statusline show where you are.

### Sessions per week

A good session: the start (rules, primer, brief) brings it to about 10%, it works from 10% to 30%, then it writes
its handoff and the next session starts fresh. At ~14K tokens added per turn, that is about 14 turns of work.

```
model        one session      sessions a week
Haiku 5.5    0.3-0.4%         ~280-320
Sonnet 5.5   1.5-1.8%         ~55-65
Opus 5.5     3.0-3.7%         ~27-34
Fable 5.2    6-7%             ~14-17
```

Real sessions of that shape from the same week and setup (start at 5-7%, end at 22-34%, no compaction), priced the same way:

```
model        sessions   turns   model calls   one session          a week
Sonnet 5.5   2          18-44   180-210       1.8-2.0%             ~50
Opus 5.5     5          15-91   180-210       3.3-4.9% (typ 3.5)   ~20-30
Haiku 5.5    1          46      301           ~0.1%                hundreds
```

The estimate holds for Sonnet and Opus; real sessions run a little dearer because they make about 200 calls, not
the ~100 the 14-turn model assumes. Haiku came out far cheaper than its row above: its weight on the meter is
the least certain number here.

So the lowest paid plan holds about seven Sonnet sessions a day, or three to four Opus sessions, every day of
the week.

### Detail: calls and misses

How many calls fit in 1% of the week (the range covers both read weights):

```
context   Sonnet 5.5   Opus 5.5
10%       70-100       35-50
30%       ~70          ~35
50%       50-70        25-35
```

What one cache miss costs (the whole context written again):

```
context   Sonnet 5.5   Opus 5.5
10%       ~0.3%        ~0.6%
30%       ~0.9%        ~1.8%
50%       ~1.5%        ~3%
```

Haiku is far below both; its weight on the meter was not measured separately here.

What this means:

- On a subscription, a fuller context makes each call at most about twice as dear between 10% and 50%, and
  perhaps not at all. The context curve is nearly flat while the cache is warm.
- What a call writes and outputs is what spends the week: big tool outputs, long replies. A tool that answers
  in one line saves the week; a quiet long session does not drain it.
- The cache miss is the expensive event, and it scales with the context: at 50% on Opus one miss is 2-4% of
  the week, as much as 75-150 normal calls. Do not leave a big session idle past the cache lifetime and then
  continue it; restart from its notes. Once the cache is lost, switch model freely (see caching.md).
- A week holds roughly 3,700-5,000 Opus calls or 5,000-10,000 Sonnet calls, at the measured call sizes.
- Watch it: note `7d%` and the context, work, and see when it ticks. That direct reading beats every estimate
  here, including these.

Sources for the meter's weights (third-party measurements, not Anthropic's):
[what each token type costs against the limit](https://www.ironin.it/blog/claude-usage-limit-token-costs.html),
[weights measured on Max differ from the API table](https://zenn.dev/tksfjt1024/articles/25c0ab111c277c?locale=en),
[Pro measured in tokens per week](https://wokey.ai/claude-usage-limits).

## Free turns

The cheapest call is the one never made. A hook can answer a known phrase without the model (see hooks.md); a
tool can answer in one line; a saved web result is not fetched again.

## The good numbers

```
# LABEL: ctx-bands
under 10%   cold: cheap, but the agent has not learned the place yet; more wrong turns
10-30%      the efficient band: warm enough to be good, cheap per turn
30-50%      the sweet spot for quality on a long piece of work; cost rising fast
over 50%    write the handoff and start fresh: a cache miss costs 1-4% of the week, attention spreads,
            compaction is near
```

The numbers are a guide, not a rule. A warm session at 40% that finishes the work in three turns is cheaper
than a fresh one that needs fifteen turns to relearn it. Judge cost per finished result, not per turn.
