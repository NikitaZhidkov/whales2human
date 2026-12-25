#!/bin/sh
# read_page.sh PAGE_FILE > ANSWER : one page read alone by a fresh session, no tools, no web, no memory.
# PAGE_FILE holds "PAGE path", "LOG ROW:", the rows of LOG.md that link the page, and the page itself.
here=$(cd "$(dirname "$0")" && pwd)
{ cat "$here/rules.md"; cat <<'ASK'


====================
Judge the page below by these rules. Use only its text. First copy its title and first bold sentences to yourself, then follow the steps in order. End your answer with one line per claim, nothing after it, cells split by a vertical bar:
RESULT|in or out|claim in at most ten words|paper (author year)|data|class|reason|checked|at most 25 words of the page that decided
For out, leave data to checked empty and name the condition that fails in the last cell.
====================
ASK
cat "$1"; } | claude -p --model opus --tools "" --safe-mode --no-session-persistence \
  --system-prompt "You read research pages carefully and classify them by the written rules you are given."
