# Releasing private work

Work built inside a personal setup is full of private detail: names, hosts, addresses, quotes. A release is a
clean snapshot, never the working history.

```
# LABEL: publish-release
export   the source repo's current files into a fresh folder
         drop globs (private files), regex substitutions (hosts, addresses), hand edits as a patch that fails
         loudly if the source drifted, and an overlay of release-only files (README, LICENSE, docs)
check    a gate that fails on: IP addresses, emails, home paths, key shapes, quoted people, a private word list
         kept outside every repo; hits are grouped by kind and value, and each is decided by a person
push     one commit from the clean folder; a new private repository first; the human reads the file list and
         makes it public
later    each re-release adds one commit
```

What the gate cannot see is read by hand: personal data that looks like ordinary data (a place name, real
numbers used as defaults), and pictures, which a person approves by eye.
