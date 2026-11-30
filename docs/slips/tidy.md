# tidy: Kore's cloth on the land, Noctara out, an old Envoi line out, the lab's end cards, the nine big fights again

Branch: job/tidy      Last commit: see the branch (after 6ce4482)      Updated: November 30, 2026

## Report for the hub

Done by a sub-agent of the hub's. Four items, in the order asked. Nobody could be asked while it worked: its own calls
are listed at the end, each with the other choice. No call of Chris's was settled: the last fight's difficulty, the
75 m, the creatures' sizes, the camera and the story's words are all as they were.

### Item 5 (asked later, first in importance): Kore and Europa wear their cloth on the land

**The cause, in two sentences.** Kore's veil, shawl, kerchiefs, front falls and skirt tiers hang in her model's
separate effects group (`fx`), not under her body (`root`), because the cloth is worked out in world space. The fights
put both groups on the screen, but the land only ever put her body there, so she walked in bodice and leggings.

- Confirmed as the hub found it: `game/witches/kore/jester_kit.js` line 1916 (`fx.add(clothGroup)`),
  `game/witches/europa/fox_lod.js` line 2526; `game/battle/screen.js` `addModel` adds `root` and `fx`;
  `game/engine/place/walker.js` adds and removes only `A.root` (the page's start, line 51; `setWho`, line 457).
- **The fix, in one land file:** `game/witches/walkers.js` (marked "tidy"). When a witch is made for the land and her
  model has an `fx` group, `fx` now follows `root`: when `root` is added to the scene, `fx` is added beside it (at the
  origin, unscaled); when `root` is removed, so is `fx`. three.js tells an object when it is added or removed, so
  every way in or out is covered (the page's start, `setWho` both ways) with no change to `walker.js`. Each time she
  is put in, `reset()` lays her cloth afresh on her next step. The battle is untouched (it builds its own models
  through `moon-jester.js` and `moon-fox.js`).
- **Jumps:** the kit's own `animate` already lays the cloth afresh whenever her body jumps more than 1 m between two
  steps (`jester_kit.js` line 3821; the fox's the same), so a save (`setIo`), a fight's end and a flight's landing
  cannot streak it; `setWho` adds the `reset()` above. Measured on zone 1 after the fix: every cloth sheet drawn lies
  within 0.5 m of her, beside Odile 160 m from where the page starts. (One sheet that is not drawn at "lightest"
  lies unstepped at the origin, as it did before; it is never shown.)
- **Stepped while she walks:** yes: `walkers.js` calls her model's `animate` each frame, and that steps the cloth
  (`stepCloth`), as before the fix (it was stepped all along, only not shown).
- **Her spell effects stay hidden:** in the pictures nothing of them shows; her spell light is still taken off; no
  light in `fx` is lit. A particle cloud (900 points, the kit's own) is in the scene with her, drawn at no size
  while she casts nothing, as in a fight.
- **Europa** is built from the same kit: on the land she was missing **four small cloth sheets** (90 points each,
  hanging within 0.3 m of her). In the pictures the change is hard to see, and I could not tell from them which pieces of her
  costume they are. She has them now.
- **Io and Callisto** keep nothing apart: Io's spell group (`ioSpells`) hangs under her `root`
  (`io_lod.js` line 2334) and her wrapper says `fx: null` (`moon-io.js`); Callisto's model has no `fx` group and
  her wrapper says `fx: null` (`moon-ranger.js`).
- **Cost on the land, at "lightest"** (counted on the page): Kore **+2,410 triangles** in 17 meshes (her body is
  17,141), **1,121 cloth points** in 14 sheets; Europa **+560 triangles** in 4 meshes (her body 30,190),
  **360 cloth points** in 4 sheets. The cloth was already being worked out each frame before the fix, so only the
  drawing is new. Page sizes: unchanged (about 1 KB more each).
- **Pictures** (in the scratch folder, `cloth/`): before and after for each, beside Odile, walking and running from
  behind and from the side, and just after a swap. One sheet: `kore-cloth.jpg`. **Seen in them:** standing, the
  veil hangs straight down her back; running, it swings out behind her. A still cannot show whether it trails
  smoothly. Also seen, the same before and after, not touched: just after a swap Europa shows no patchwork skirt
  in that picture (taken one step after the swap); in every other picture it is there.
- `leader-test --quick` after the fix: 51 good, 0 failed (with Kore leading a fight).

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
  "Noctara becomes night" ending): dead code now, never reached. Taking them out is a bigger cut in a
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

### Item 4: the nine big fights, played again on the zone pages

Built from this branch after items 1 to 3 (before item 5, which touches only the land's walkers, not a fight), with
`tools/big-fights-test.py`. Each fight was started the way the land starts it, the coven at the fight's level with
full Life, the battle's own **expert** player choosing for the coven, the last fight's card answered **Easy** (level
20). The nine are the ones the lab page and the left-overs slip name: the gate and big fights of each zone file and
zone 2's three road stones (a stone at level 7, as the lab page has it). Heights are each fighter's lowest point to
its highest on a **1280x720** screen, in the resting shot (the menu waiting for the coven's first move).

| # | Fight | Page | Level | Foes | Result | Turns | Smallest on screen | Biggest on screen | Page errors |
|---|---|---|---|---|---|---|---|---|---|
| 1 | The great wraith | zone-1 | 5 | the great wraith 5 | **won** | 65 | Io 169 px | the great wraith 443 px | 0 |
| 2 | The stone by the road | zone-2 | 7 | two frost wisps 5 | **won** | 9 | a frost wisp 52 px (witches 170 to 205) | Callisto 205 px | 0 |
| 3 | The stone in the ring | zone-2 | 7 | frost wisp 7, wraith 6 | **won** | 8 | the frost wisp 59 px (witches 170 to 205) | Callisto 205 px | 0 |
| 4 | The stone on the rise | zone-2 | 7 | frost wisps 7 and 5, wraith 5 | **won** | 14 | a frost wisp 50 px (witches 172 to 209) | the wraith 217 px | 0 |
| 5 | The night at the node | zone-2 | 10 | three wraiths 12 | **won** | 30 | Io 171 px | a wraith 223 px | 0 |
| 6 | The knight of light | zone-3 | 15 | the knight 16 | **won** (she stops at 49% and walks away, as written) | 39 | Io 184 px | Callisto 229 px (the knight 225) | 0 |
| 7 | The fire, first form | zone-4 | 20 (Easy) | the fire and its four helpers, all 20 | **won** (it stops at 43%, as written; all four helpers fell) | 41 | a frost wisp 64 px (witches 190 to 244) | the fire 415 px | 0 |
| 8 | The fire, final form | zone-4 | 20 (Easy) | the fire 20 | **won** | 34 | Io 158 px | the fire 574 px | 0 |
| 9 | The great bramble | zone-4 | 16 | the colossus 16 | **won** | 38 | Io 165 px | the colossus 582 px | 0 |

- **The last fight was WON** by the self-playing coven at Easy (level 20), both forms, with all four helpers. That
  is not the failure the board names for call E1: there `encounter-test --long-only` plays it with its coven at
  level 16 (the level it set for the great bramble before; I did not re-run that check). Nothing about the fight
  was changed. One run each: a fight with dice is not a rate.
- Between the fire's two forms the coven's moment on the land played, and the final form's battle was up and measured 29 s (of this machine's time) after the first ended.
- "Sol knows that stance." did not show in the knight's and the fire's endings by the code; the check did not
  read the words on the screen.
- **Smallest witch in a resting shot: 158 px** (Io, against the fire's final form; the camera job's floor is
  150 px). The frost wisps stand 50 to 67 px, the size they are (1.0 m).
- Pictures (scratch folder, `nine/`): for each fight its resting shot (`*-rest.png`) and a close-up at its first
  move (`*-close.png`), and the sheet `nine-fights.jpg`.
- **How the check plays them fast:** this browser draws one to four frames a second, and each witch's model takes at
  most 0.05 s of its own motion per frame (right on a real screen), so a sped-up fight still waited minutes on every
  move of Io's (one fight ran 40 minutes for 4 turns). While a battle plays itself, the check hands each model the
  clock's step in pieces of 0.05 s. That is in the check only (`tools/big-fights-test.py`); the game is not changed.
  The resting shot and the close-up are measured before that, in the big window.

### The checks (pages built from this branch's tip, with item 5)

| Check | Pages | Good | Failed |
|---|---|---|---|
| `big-fights-test` (new) | zones 1 to 4 | 18 (each of 9 fights: came to its end; no page errors) | 0 |
| `zone-test` | zones 1, 2, 3, 4 | 28, 21, 25, 19 | 0 |
| `story-test` | zones 2, 3, 4 | 61, 64, 76 | 0 |
| `journey-test`, whole | zone 1 to the ending, and the front door | 63 | 0 |
| `encounter-test --quick` | zone 1 | 36 | 0 |
| the frame check (`battle-frame-test`) | the fights lab | 276 | 0 |
| `leader-test --quick` | zone 1 (all four leading; one fight, with Kore) | 51 | 0 |

(`journey-test` and `leader-test` first failed only because the front door, `builds/index.html`, had not been built
here; it was built and both were run again: the numbers above are the second runs.)

### Page sizes (as files)

| Page | Before (the board) | Now |
|---|---|---|
| zone-1 | 89.1 MB | 89.0 MB (88,984,588 bytes) |
| zone-2 | 81.0 | 80.9 (80,920,728) |
| zone-3 | 90.2 | 90.1 (90,112,815) |
| zone-4 | 82.0 | 81.9 (81,905,169) |
| fights-lab | 23.5 | 23.4 (23,418,472) |

Every page is about 0.1 MB lighter (Noctara), and item 5 adds about 1 KB.

### What was NOT checked

- Motion, the frame rate, sound, touch, a real phone: this browser has no screen and draws 1 to 4 frames a second.
  Whether Kore's veil trails smoothly as she walks and runs, and hangs still when she stops, only Chris's laptop can
  show; the stills show it hanging when she stands and swinging out behind her as she runs.
- The frame rate with Kore's cloth now drawn on the land (+2,410 triangles; it was already worked out each frame).
- Kore after a fight's end and after a flight's landing, in pictures: covered by the kit's own reset after a jump
  (read in the code, and the far placement measured), not photographed.
- The lab pages' end cards in a browser: the fix is three lines of sums, checked by hand (the numbers above), and
  the lab page's frame check passed; no lab fight was played to its card.
- `encounter-test --long-only` on zone 4 (call E1) and `node tools/battle-balance.mjs`: not run; nothing they reckon
  with was changed.
- The battle page (`battle.html`) and the two creature labs were not built or opened; each only lost its
  `noctara.js` line (and the labs the reward sums).

### My own calls, each with the other choice

1. Old Envoi's whole `'finale'` fight came out of `fights.js` with Noctara (it could not run without her). Other
   choice: keep the dead branch and only drop her maker line.
2. Noctara's moves and ending inside `screen.js`, and her rules and sums in `rules.js` and `sim.js`, were left. Other
   choice: cut them too (bigger cut in copied files; the balance tool's two old targets would go with them).
3. Item 2 was fixed by guarding the two calls, not by deleting old Envoi's Sol code. Other choice: delete
   `recognize()`, `learnStoop()` and the Kestrel words.
4. The lab pages give a road stone the land's own sum too (it had the zone's bare reward). Other choice: only the
   slots, as asked.
5. The nine fights were played with the expert player, the stones at level 7, the fire at Easy. Other choice:
   the attentive ("sensible") player, or each fight at another level.
6. Item 5's fix sits in `walkers.js` only, by three.js's added/removed signals, plus a `reset()` each time she is
   put in. Other choice: add and remove `fx` by hand in `walker.js` at the start and in `setWho`.

### For the hub

- Nothing in the board, decisions or questions has to change because of this job's code. Worth writing on the
  board: Kore wears her veil, shawl and skirts on the land now (Chris asked, November 30); the nine big fights were
  played again on the joined game and all nine won; `noctara.js` is gone (and its line in `assets/INDEX.csv`).
- Call E1: the self-playing coven **won** the last fight at Easy (level 20) on zone 4's page this time. The failing
  check plays it at level 16. Worth a sentence beside E1 so the numbers are not read as a contradiction.
- `docs/assets-list.md` row 123 lists `noctara.js` under "leave out"; it still is. Nothing to change.
- The changed copied files with "Coven"/"tidy" comments: `game/battle/fights.js`, `game/battle/screen.js`. Made here
  (no comment rule, marked anyway): `game/witches/walkers.js`, the three lab files, the nine pages.
- New check: `tools/big-fights-test.py` (it could go in `tools/hub/all-checks.sh` as `big-fights-1` to `-4`; about
  15 minutes for zone 1, 15 for zone 2, 10 for zone 3, 30 for zone 4 here).
