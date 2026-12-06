#!/bin/sh
# SessionStart hook: print the primed skills as context, one chunk per call (LABEL: primer-load).
# Wire one hook per chunk: primer-load.sh 1, primer-load.sh 2, ... Chunks stay under the size the tool keeps whole.
# The list of primed skills lives in ~/.claude/skills/primer/SKILL.md between "begin primes" and "end primes".
SK="$HOME/.claude/skills"
N="${1:-1}"
LIMIT=9000
names=$(sed -n '/begin primes/,/end primes/s/^- //p' "$SK/primer/SKILL.md" 2>/dev/null)
chunk=1; size=0; out=""
for s in primer $names; do
  f="$SK/$s/SKILL.md"
  [ -f "$f" ] || continue
  n=$(wc -c < "$f")
  [ "$n" -gt "$LIMIT" ] && warn="(primer: skill $s is $n bytes, over $LIMIT; shorten it)"
  if [ $((size + n)) -gt "$LIMIT" ] && [ "$size" -gt 0 ]; then chunk=$((chunk + 1)); size=0; fi
  size=$((size + n))
  if [ "$chunk" -eq "$N" ]; then out="$out
---
$(cat "$f")
${warn:-}"; fi
  warn=""
done
[ -n "$out" ] && printf '%s\n' "$out"
exit 0
