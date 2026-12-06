# Layout

Everything starts from the home directory. Claude Code loads a CLAUDE.md from the user's config folder in
every session, and the one in the folder it was started in. The setup uses that to give each kind of work its
own folder and its own brief.

```
~/.claude/CLAUDE.md     global rules, every session (see rules.md)
~/.claude/skills/       skills (see skills.md)
~/.claude/hooks/        hook scripts, wired in ~/.claude/settings.json (see hooks.md)
~/asks.md               the asks list (see asks.md)
~/tracker/              the root meta session
~/tickets/NN-slug/      one folder per assigned ticket
~/tasks/NN-slug/        one folder per fluid piece of work
~/labels/               the label registry (see labels.md)
```

## Three kinds of work folder

```
# LABEL: work-folders
tracker   one folder, one long-lived session, at the top
          writes the briefs for new tasks and tickets
          does high-level work: metadata, skills, the rules themselves
          gives a daily update: what moved, what is stuck, what is next
          tracks outside items: an email from someone, a request from a colleague, a deadline
tickets   assigned work with one objective; the ticket id comes from an outside tracker (Jira) or your own
          one folder per ticket; done when the objective is met
tasks     fluid work: an idea, an investigation, a release; the scope may change as it goes
          the best place to start on your own: one folder, one brief, type "start"
```

Use tasks alone if that is all you need. Add tickets when someone else assigns the work and it has a clear
objective. Add the tracker when there are enough folders that something has to look across all of them.

## Inside each folder

```
CLAUDE.md   the brief: goal, why, what exists (paths), approach, constraints, what done looks like,
            and what to do on "start". Loaded automatically when the session starts in this folder.
NOTES.md    kept current by the working session; its "RESUME FROM HERE" section is the handoff
```

Code never lives in these folders; it lands in the real repositories. The folder is the record of the work.

## Starting a session

```
cd ~/tasks/07-search-speed && claude
start
```

"start" is enough. The session reads the brief, the RESUME section, looks around (git status, the tools the
brief names), and then begins. See [handoff.md](handoff.md).

## Numbering

Folders are numbered in order of creation with a short slug in plain words. The number is what people say
out loud ("task 7"). A finished folder stays, with a "DONE date: one line" at the top of its brief.
