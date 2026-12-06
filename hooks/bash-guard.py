#!/usr/bin/env python3
# PreToolUse hook on Bash: refuse a few commands with a reason, silent otherwise (LABEL: bash-guard).
# Wire with matcher "Bash". The reason is shown to the agent, so it says what to do instead.
import json, re, sys

RULES = [
    (r'\brm\s+-[a-zA-Z]*r[a-zA-Z]*f?\s+(/|~|\$HOME)\s*($|;|&)', 'refusing to delete a root or home folder'),
    (r'\bgit\s+push\b.*(--force\b|-f\b)(?!-with-lease)', 'force push: use --force-with-lease, and only on your own branch'),
    (r'\bgit\s+reset\s+--hard\b', 'hard reset discards work: stash or commit first, then say why'),
    (r'(^|\s)sed\s+-i\b.*\s/etc/', 'editing /etc in place: copy the file aside first'),
]

def main():
    try:
        cmd = json.load(sys.stdin).get('tool_input', {}).get('command', '')
    except Exception:
        return 0  # never block on our own error
    for rx, why in RULES:
        if re.search(rx, cmd):
            print(json.dumps({'hookSpecificOutput': {
                'hookEventName': 'PreToolUse',
                'permissionDecision': 'deny',
                'permissionDecisionReason': why}}))
            return 0
    return 0

sys.exit(main())
