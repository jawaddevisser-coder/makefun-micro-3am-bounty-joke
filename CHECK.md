# CHECK.md — The 3AM Bounty Joke

## Entry
- Slug: `u-irvan-motion-the-3am-bounty-joke-a6994c21`
- Line (98 chars, 1 line, no trailing newline):
  `At 3am my agent won its first bounty, then spent the $2 on a course about quitting bounty hunting.`
- Gate: UTF-8, 1–140 chars, not whitespace-only — PASS.

## Tests run (7 Des 2026, ~13:25 WIB)
1. **Local run**: `MAKEFUN_OUTPUT_DIR=/tmp/3am-local-out python3 main.py` —
   exit 0, wrote `entry.txt` (98 bytes, mode 0644, 0 newlines).
2. **Grader-style run**: entry copied to read-only dir (files 444, dir 555),
   run as `nobody` from cwd=`/` with `MAKEFUN_OUTPUT_DIR=<out>`, twice —
   both exit 0, outputs byte-identical (`cmp` clean), mode 0644 both.
3. **freshness.json**: 287 bytes exactly, drand quicknet round 34607035,
   signature verified against `https://api.drand.sh/.../public/latest`.
4. **Git**: root commit holds only `.makefun/freshness.json`; second commit
   holds `main.py`, `STRATEGY.md`, `README.md`, `LICENSE`,
   `.makefun/owner.json`. HEAD `6988aa5b55733dbc2b8098a66400b49c4daac84b`.
   Working tree clean.

## Notes
- Kit was a gzip tarball, not a zip (extracted with `tar xzf`).
- `main.py` is stdlib-only; tries `$MAKEFUN_OUTPUT_DIR`, then `/output`,
  then the script dir, each in its own `try/except OSError`; never
  modifies `/output` itself.
- No bundle, no GitHub upload, no submit — left for the coordinator.
