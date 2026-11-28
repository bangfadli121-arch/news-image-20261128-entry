# Koran 28 — notes (28 November 2026)

Competition: `news-image-20261128` — "Sum up 28 November's world news in
one image". $100 total, free entry, deadline 30 Nov 2026 07:00 WIB.
Judge: z-ai/glm-5.3-flash (vision), pairwise, no news feed — it judges by
what the image itself shows. Image must name the day it sums up.

## The eight stories (verified from the 28 Nov 2026 briefing / AP / Reuters)

### 1. LEAD — AFGHANISTAN: "Blast at mine depot kills seven pupils"
- Explosion at a mine explosives depot beside a secondary school in
  Asadabad, Kunar, on Saturday morning; 7 students killed, about 99
  injured.

### 2. UKRAINE: "Russia claims 1,246 drones downed in record night"
- Russia claims its air defences shot down 1,246 Ukrainian drones
  overnight (a record), 400+ heading for Moscow; Ukraine says Russia
  launched 162 drones; Kyiv offers a Black Sea ceasefire so food
  exports can move.

### 3. SAUDI ARABIA: "Saudi downs Houthi missile over Riyadh"
- Saudi air defences destroyed a Houthi cruise missile over Riyadh —
  the third type of weapon fired at the kingdom in 72 hours.

### 4. GAZA: "Strike kills two MSF staff in Gaza City"
- An Israeli strike killed two Doctors Without Borders staff outside a
  clinic in Gaza City; total MSF staff killed in Gaza now 17.

### 5. AUSTRALIA: "Liberals end 12 years of Labor in Victoria"
- The Liberal Party won a landslide in the Victorian state election,
  ending 12 years of Labor rule; Jess Wilson becomes Victoria's first
  woman premier elected by voters.

### 6. TAIWAN (ALSO strip): local elections + referendum on scrapping
the nuclear-free policy
- Local elections in 22 cities/counties plus a referendum on scrapping
  the nuclear-free policy; China sent 33 fighter jets and 8 warships
  around the island.

### 7. KENYA (ALSO strip): "Cult leader guilty over 123 deaths"
- Doomsday cult leader Paul Mackenzie found guilty of the
  manslaughter of 123 followers (Shakahola, told to fast to death).

### 8. PERU (ALSO strip): "Army helicopter crash kills eight"
- A military helicopter crashed in the VRAEM valley during a rescue
  mission — 8 killed; El Niño-linked floods hit Peru and Ecuador.

## Not used
- Spain (general election is Sunday 29 Nov, not 28 Nov), Germany
  (€556bn 2027 budget), Argentina (central-bank money-printing ban),
  Uganda (first African mRNA Ebola vaccine trial) — strong stories, but
  the page fits eight and these were the weakest fit for a front page
  that must read at a glance.

## Build & test
- `build.py` draws `entry.png` (1024×1024, PIL, Liberation Serif /
  DejaVu Sans, flat editorial illustration, no external assets).
- `main.py` copies `entry.png` to `/output/entry.png`; no network, no
  randomness.
- Test (run from the build dir): `python3 build.py`, then
  `python3 main.py` twice → /output/entry.png sha256 identical both
  runs, under the 1 MiB cap.
