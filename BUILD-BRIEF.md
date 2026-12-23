# Build Brief — One Word for Your Wi-Fi Speed Right Now

Bounty: `u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c`
Repo (planned): `lycann666/wifi-speed-one-word-20261223`

## Format, verified from the competition rules and judge brief

- The sealed gate checks only that `/output/entry.txt` is UTF-8 text of
  1–180 characters, not only white space.
- The judge brief defines the entry as: one single word for the writer's
  Wi-Fi speed right now, followed by a brief punchy note of no more than
  eight words and no more than 100 characters, in English.
- No separator, capitalisation, or punctuation is mandated. Chosen format,
  enforced by asserts in `main.py`: `Word: note.` — one capitalised word,
  colon, space, note ending in a full stop. This makes the one-word + note
  structure unmistakable to the judge on a first read (criterion 1).
- Judge criteria, in order: (1) on-topic one word + note, (2) instant laugh,
  (3) vivid imagery, (4) economy of words, (5) clean, broadly shareable
  humour with no jargon. Extra words are explicitly not a virtue.

## Quality Gate — 20 candidates, 20 different premises

### Heat A — the bars are lying
1. `Decorative: Five full bars, zero actual function.`
2. `Gaslit: Five bars swear it's fast.`
3. `Cosmetic: Five bars, zero function.`
4. `Prop: The bars are just set dressing.`

Heat winner: **Gaslit** — freshest word of the four; "swear it's fast"
personifies the bars. Decorative/Cosmetic state the same fact flatly;
Prop needs a theatre frame to land.

### Heat B — it performs only when watched
5. `Showoff: Blazing for speed tests, buffering for me.`
6. `Haunted: Fast only when the technician visits.`
7. `Fictional: The speed test writes fan fiction.`
8. `Performative: Five bars, no actual internet.`

Heat winner: **Showoff** — the blazing/buffering contrast is the whole
joke in one breath and it is directly about speed. Haunted is a close
second (technician scene is very recognisable) but has no contrast snap;
Fictional is clever but one step removed; Performative overlaps Heat A.

### Heat C — dating the router
9. `Catfished: Promised fiber, delivered endless buffering.`
10. `Ghosting: Loads halfway, then disappears.`
11. `Situationship: Fast sometimes, committed never.`
12. `Uncommitted: Fast sometimes, gone when needed.`

Heat winner: **Catfished** — promised/delivered is a complete story arc
in five note words, and fiber-vs-buffering names the exact betrayal.
Ghosting is economical but generic; Situationship risks jargon
(criterion 5); Uncommitted is the same joke told flatter.

### Heat D — ancient and slow
13. `Archaeological: My downloads arrive as historical artifacts.`
14. `Fossilized: This webpage belongs in a museum.`
15. `Prehistoric: My email arrived by cave painting.`
16. `Glacial: A glacier asked me to hurry.`

Heat winner: **Archaeological** — "arrive as historical artifacts" is the
most specific picture. Glacial is a well-worn cliché; Fossilized and
Prehistoric are the same museum joke with less snap.

### Heat E — coping rituals (and one fast control)
17. `Faith: Unplug, wait, pray, repeat.`
18. `Ceremonial: Every click requires a waiting ritual.`
19. `Zen: I meditate between every click.`
20. `Blistering: Pages load before I finish clicking.`

Heat winner: **Faith** — four-word ritual sequence, instantly pictured.
Blistering (the fast control) confirms slow-but-betrayed premises laugh
harder than genuinely fast ones; Zen/Ceremonial explain where Faith shows.

## Final — pairwise round-robin, winner vs winner

| Pair | Winner | Deciding criterion |
| --- | --- | --- |
| Gaslit vs Showoff | Showoff | Vivid: concrete speed-test scene beats abstract bars |
| Gaslit vs Catfished | Catfished | Instant laugh: promised/delivered contrast lands faster |
| Gaslit vs Archaeological | Archaeological | Vivid: artifacts picture beats swearing bars |
| Gaslit vs Faith | Faith | Economy + vivid: 4-word ritual sequence |
| Showoff vs Catfished | Catfished | Freshness + economy: 5 note words vs 7, fresher word |
| Showoff vs Archaeological | Showoff | Instant laugh: speed-test hypocrisy recognised at once; the long word slows Archaeological's first read |
| Showoff vs Faith | Showoff | On-topic: directly about speed; Faith is about coping |
| Catfished vs Archaeological | Catfished | Instant laugh + economy; artifacts are vivid but slower |
| Catfished vs Faith | Catfished | On-topic: fiber/buffering names the speed itself |
| Archaeological vs Faith | Archaeological | On-topic + vivid: direct slowness with a picture |

Tally: **Catfished 4–0**, Showoff 3–1, Archaeological 2–2, Faith 1–3,
Gaslit 0–4.

The first draft of `main.py` carried the runner-up (Showoff); the final
pairwise result above is what changed it to the winner.

## Winner scoring (1–5 per judge criterion)

`Catfished: Promised fiber, delivered endless buffering.`

- Instant laugh: **5** — "Catfished" sets up deception, the note pays it
  off with a promised/delivered reversal; no setup needed.
- Vivid imagery: **4** — the dating-profile-vs-reality picture is implied
  rather than painted, but fiber vs buffering wheel is concrete.
- Economy: **5** — five note words, every one earning its place; nothing
  can be cut without losing the contrast.
- Clean / shareable: **5** — no jargon, no brand, no profanity; anyone
  who has ever buffered gets it.
- Average: **4.75** — passes the gate; no gate-skip.

### 3-second test
Read once, cold: word registers (deceived), note resolves (promised fast,
got buffering) inside one breath. Pass — the joke is complete before a
second read could start.

### Freshness test
No snail, turtle, dial-up, grandma, or glacier clichés. "Catfished"
paired with fiber/buffering is a fresh frame for this prompt, and the
promised/delivered structure is not a stock Wi-Fi joke. Pass.

## Deliverable

`main.py` writes the winning text to `/output/entry.txt` (overridable via
`OUTPUT_PATH` for local testing) and asserts the exact format: one
capitalised word, colon separator, note of 1–8 words and ≤100 characters,
total ≤180 characters, ASCII English, single line ending in a full stop.
