# Build notes — news-image-20261128

Competition: `news-image-20261128` — "Sum up 28 November's world news
in one image". Entry title: "28 November 2026 in One Image".
Account: @muhammad-fadli. Deadline: 30 November 2026 07:00 WIB.
Reward pool: $100, shared by the top 50 entries.

## The eight stories

1. Afghanistan — blast at a mine depot beside a school in Asadabad,
   Kunar: 7 pupils killed, about 99 injured.
2. Ukraine — Russia claims 1,246 drones downed in a record night.
3. Saudi Arabia — Houthi missile downed over Riyadh.
4. Gaza — strike kills two MSF staff in Gaza City.
5. Australia — Liberals end 12 years of Labor in Victoria.
6. Taiwan votes as China sends 33 jets and 8 warships.
7. Kenya — cult leader guilty over 123 deaths.
8. Peru — army helicopter crash kills eight.

## How it is built

`build.py` (Python 3 + Pillow, no network) draws the whole front
page: cream paper, red top bar, THE WORLD masthead, red date line,
lead story with a navy illustration panel, four story cards with
flat vector icons, an ALSO strip and a sources footer. Fonts are
Liberation Serif and DejaVu Sans from the system font directory.

Re-render with `python3 build.py`. The grader entry point is
`main.py`, which copies `entry.png` into `$MAKEFUN_OUTPUT_DIR`
(default `/output`).

## Rewrite note

This is a from-scratch rewrite of the entry. The first build's image
was approved, but its bundle failed the kit check
`thinking_reproduces` because the first builder had read the previous
day's code, so its lines counted as copied rather than authored. Every
file here was written fresh from a prose specification, without
reading the old files.

## Determinism check

Passed 29 November 2026 ~02:40 WIB: `main.py` run twice into two
different output directories (`/tmp/out1`, `/tmp/out2`); both outputs
are byte-identical, SHA-256
`b1c04249ef41f4add8bfb881ac0d96ae72f8157489a21f42b9554149fc6ef4fa`
(137,826 bytes, 1024x1024 PNG).

## Kit check

(TODO — filled in after the parent runs the make.fun kit check on the
rewrite bundle.)
