# tidy: Noctara out, an old Envoi line out, the lab's end cards, and the nine big fights played again

Branch: job/tidy      Last commit: see the branch      Updated: November 30, 2026

## Report for the hub

Done by a sub-agent of the hub's. Four items, in the order asked. Nobody could be asked while it worked: its own calls
are listed at the end, each with the other choice. No call of Chris's was settled: the last fight's difficulty, the
75 m, the creatures' sizes, the camera and the story's words are all as they were.

### What changed, file by file

**Item 1: Noctara's unused model is out of the game.**
- `game/battle/models/noctara.js` (old Envoi's last foe, 107,547 bytes): **deleted**, and **its line taken out of
  `assets/INDEX.csv`** in the same commit (`1c7b484`).
- Nine pages loaded it and none drew it: `game/pages/zone-1.html`, `zone-2.html`, `zone-3.html`, `zone-4.html`,
  `battle.html`, `fights-lab.html`, `creatures-lab.html`, `peak-creatures-lab.html`, and the picture page
  `creatures-row.html`. The one `<script>` line is gone from each.
- `game/battle/fights.js` (copied from Envoi; each change marked "Coven (tidy)"): Noctara's look (`FOE_LOOK.noctara`),
  her maker line (`makeNoctara`), and old Envoi's whole `'finale'` fight (Noctara and Halcyon at the dead Moonwell)
  are out. The comment at the top that lists the fight kinds says so.
- **How I know nothing drew her:** only one thing ever built her model: `makeFoe('noctara')` in `fights.js`. Only
  old Envoi's `'finale'` fight put a `noctara` in a fight. No page and no check asks for that fight: the battle page
  lists eight fights (none is the finale), the land starts `'wild'`, `'story'` and zone 1's `'greatWraith'`, and the
  lab pages start the same. The game's last fight is the fire (`final-fire.js`, a `'story'` fight). No check under
  `tools/` names the model. After the change no file in `game/` or `tools/` names `makeNoctara` or `noctara.js`.
- **Left as they were, on purpose:** the battle's own rules and sums for old Envoi's finale (`rules.js`
  `FOES.noctara`, `sim.js` `FIGHTS.finale`): `node tools/battle-balance.mjs` still reckons with them (its two old
  failures are the finale and Dawnroost). And the finale's moves and ending inside `screen.js` (`NOCTARA_MOVES`, the
  "Noctara becomes night" ending): dead code now, about 9 KB, never reached. Taking them out is a bigger cut in a
  copied file than this item asked for.
- Each page is about 0.1 MB lighter (see the sizes below).

**Item 2: the old Envoi line at the end of a fight.**
- **The cause, confirmed:** in `game/battle/screen.js`, when a fight ends by its foe stopping rather than falling
  (the engine's outcome `'retreat'`), `retreatEnding` called `recognize()` whenever the knight was not yet "known".
  `recognize()` belongs to old Envoi's Halcyon fight (Sol knows her teacher's stance). This game's fights give no
  `knowLines`, so it fell back to its own words in the code: **"Sol knows that stance."**, with a slow camera shot
  and a cinematic. Two fights in this game end that way: **the knight of light (zone 3)** and **the fire's first form
  (zone 4)**. After it, `learnStoop()` was called too (Sol learns Kestrel Stoop); it did nothing here only because
  this game has no Sol.
- **The fix** (`screen.js`, three lines, each marked "Coven (tidy)"): `recognize()` runs only when the fight's own
  data gives `knowLines`, and `learnStoop()` only when it gives `stoopLines`, in `retreatEnding` and in
  `sparedEnding`. No fight of this game gives either, so neither runs. Old Envoi's Halcyon fight (still in
  `fights.js`, never started) gives both, so it would still work.
- **Every other old-Envoi name I found that a fight could show** (none of these is "Sol knows that stance."):

  | Words in the code | Where | Can a player see it here? |
  |---|---|---|
  | "Kestrel: once, Sol can call to her." | `screen.js` `recognize()` | No: only after `recognize()`, which no longer runs, and only mid-fight |
  | "Sol learns Kestrel Stoop", and the stoop lines | `screen.js` `learnStoop()` | No: guarded as above; and there is no Sol |
  | "Sol hangs in the air like a kestrel..." | `screen.js`, Sol's Kestrel Stoop move | No: only Sol has that move |
  | "Sol calls to her by the name she gave her: Kestrel!" | `screen.js`, the `kestrel` command | No: offered only to Sol |
  | "Sol needs 70 Heat" | `engine.js`, why Envoi's summon is not ready | No: `needJester` is on, so it says "the Jester is down" |
  | "Warden's Vow", "Warden's Oath" | `engine.js`, `rules.js`, Sol's moves | No: Sol's alone |
  | Halcyon's ambush and the finale: their intro, end titles and lines | `fights.js` (`'halcyon'` kind) | No: no page starts that fight. The finale's are gone (item 1) |

  Names that **are** this game's and were left: Lunara, Envoi the Letter Wyrm, the Elderwood Guardian, the Moonwell,
  Misthollow, Halcyon (the lore lists them all).
- The words that do reach the player in these two fights' ends now come only from the fight's data
  (`game/encounters/words.js`: "Io answers her, prayer for prayer." and so on). No new words were written.

**Item 3: the lab pages' end cards.**
- **Why:** not a save slot: a **creature slot** (each zone's slots A and B in `game/encounters/slots.js`). Since
  `fights-tune`, the land gives a meeting the zone's `reward` divided by how much more often meetings now come
  (`CovenDraw.reward(D)` in `game/encounters/draw.js`). The three lab pages still used the zone's own, undivided
  `D.reward`, so a slot's fight on a lab page gave more experience than the same fight on the land: at 75 m,
  **2.5 times in zone 1, 1.7 in zone 2, 1.5 in zone 3, 1.6 in zone 4** (`reward` 0.31, 0.27, 0.29, 0.70 against
  0.122, 0.162, 0.189, 0.446). The end card shows that experience.
- **The fix:** each lab page reckons a fight's worth exactly as the zone pages do:
  - `game/pages/fights-lab.html`: a slot's fight as `meetings.js` reckons it; a road stone (zone 2) as
    `land-fights.js` reckons it (it had the zone's bare `reward`, with no allowance for the stone's foes).
  - `game/battle/models/m7/creatures-lab.js` (the creatures lab) and `game/battle/models/m7/peak/peak-lab.js` (the
    peak creatures lab): a slot's fight, the same.
  - The big story fights give no `reward` on the land or on the lab, so nothing changed for them.
  - The zone pages are not touched by this item.

**Item 4, a new check:** `tools/big-fights-test.py`: the big fights of a zone page, read from the page's own data,
each started the way the land starts it and played to its end, with the fighters measured at 1280x720 (its top
comment says how). No other check plays the big fights on the zone pages one by one: `encounter-test` plays only
zone 4's two, and `encounter-fights-test` plays them on the lab page.

(The nine fights, the checks and the sizes follow when they are done.)
