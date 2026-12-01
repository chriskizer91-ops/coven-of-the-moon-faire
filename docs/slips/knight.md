# knight: the knight of light wears Envoi's new Halcyon

Branch: job/knight      Updated: December 1, 2026 (UTC)

## Report for the hub

**Chris, November 30:** "Yes this is the new model to use for the knight of light: Envoi (the newer doll, in the
paladin outfit, with a glow)." This job builds that, and changes only her fight.

**The closing checks were still running when this slip was written** (one batch behind the shared lock; log folder
below). Their results are not in this slip. The hub should read `summary.txt` there before merging.

### What changed, file by file

- `game/battle/models/knight-foe.js` (new): `makeKnightFoe()`. It plays the new Halcyon in the battle. She is still
  played as Halcyon (kind `halcyon`), so her five moves run through the battle's own Halcyon code as before. What it adds:
  a burning blow plays as being hit; when hit she rocks back a little (0.45 s, about 5 degrees), because the paladin model
  only changes her face, and the light over her face hides it; when her fight stops she turns, walks about 2 m away and
  fades into the dark (3 s), then is gone; her feet are set back on the ground (the doll keeps its own 4 cm offset).
  It also turns her light model's skin weights from bytes into plain numbers, so the battle's own measuring hook
  (`boxes()`, for the checks) no longer reads her as 400 m tall. She is drawn the same.
- `game/encounters/foes.js`: the knight is made by `makeKnightFoe` with her own look (1.65 m tall, the same light,
  colours, reach and fall as before). No move, number, level, Life, stop or reward changed.
- `game/battle/fights.js` (a copied file; each change marked "Coven (knight)"): old Envoi's Halcyon fight (kind
  `halcyon`, which no page offers), its look and its model maker are taken out, as the tidy job did for the finale.
  Its rules and sums in `rules.js` and `sim.js` stay (the balance tool uses them).
- `game/battle/models/doll/doll_tex.js` (copied, changed, marked "Coven"): (1) the 20 entries that are byte for byte
  the same as Io's own textures are read from `io_tex.js` instead of written out twice (1.49 MB less; checked in Node:
  the list it makes is the same as the original). (2) Five pictures only the doll's hidden full body wears are taken out
  (arms, hands, handsR, dollLegs, dollFeet; 0.50 MB). She always wears the paladin's light model, which carries its own
  pictures of all of her, so nothing that is drawn changes. Her face still reads `dollBody`, which stays.
- `game/battle/models/doll/doll_light.js` (copied, changed, marked "Coven"): its light model is made for each doll,
  not once per page. The battle makes a foe twice for one fight (as it is set up and as it begins); the second doll
  found the first one's light model already made and got none, and the fight would not start.
- Pages: zone 3 and the fights lab load the new files (after `io_tex.js`). `halcyon.js` is out of all nine pages that
  loaded it (zones 1 to 4, `battle.html`, the fights lab, the creatures lab, the creatures row, the peak creatures lab).
- `game/battle/models/halcyon.js` (old Envoi's Gloam Knight, the stand-in) is deleted, and its line is out of
  `assets/INDEX.csv`. Nothing drew it: `battle.html` offers no Halcyon fight, the labs no knight, and no check or
  `battle-balance.mjs` loads it (they use the rules only).

### Copied in (each with its line in `assets/INDEX.csv`; from `envoi-on-the-longest-night`, `main`, `d450c3f`)

| Here | There |
|---|---|
| `game/battle/models/halcyon-paladin.js` | `moon-faire-witches/src/halcyon-paladin.js` |
| `game/battle/models/doll/doll.js` | `moon-faire-witches/witches/doll/doll.js` |
| `game/battle/models/doll/doll_tex.js` | `moon-faire-witches/witches/doll/doll_tex.js` |
| `game/battle/models/doll/doll_light.js` | `moon-faire-witches/witches/doll/doll_light.js` |
| `game/battle/models/doll/hair_bun.js` | `moon-faire-witches/witches/doll/hair_bun.js` |
| `game/battle/models/doll/C8.js` | `moon-faire-witches/witches/doll/C8.js` |
| `game/battle/models/doll/C8_light.js` | `moon-faire-witches/witches/doll/C8_light.js` |

Nothing in this repo had the doll before (checked). Copied but changed here: `doll_tex.js` and `doll_light.js` (above).

### Her size and cost

- **Height:** 1.65 m (to the top of her bun, measured on her drawn body in the battle). The stand-in was 2.11 m.
- **On screen at 1280x720, resting shot:** 138 px tall, standing at her home about 10 m from the party (the witches
  stand nearer the camera). Close-up ("front"): about 440 px.
- **Triangles:** 49,999 (her light model). Drawn in the frame of the resting shot: 314,302 triangles, 139 draw calls
  (the stand-in's frame: 309,759 and 158).
- **Made in:** about 6 s in this machine's software browser (no graphics card), twice per fight. A laptop should be far
  quicker; not measured.

| Page (as a file) | Before | After |
|---|---|---|
| zone 3 | 90.2 MB (the hub's last build) | **94.4 MB** (under 95: no warning) |
| fights lab | 23.4 MB | 27.8 MB |
| zone 1 | 89.0 MB | 88.8 MB |
| zone 2 | 81.0 MB | 80.8 MB |
| zone 4 | 81.9 MB | 81.8 MB |
| `battle.html` | 18.4 MB | 18.2 MB |
| creatures lab, creatures row, peak creatures lab | | 20.1, 23.2, 17.8 MB (0.14 MB less each) |

The new model costs about 4.3 MB a page where she is drawn (6.4 MB of files, less the 1.49 MB shared with Io and the
0.50 MB of hidden pictures, less old `halcyon.js`). Nobody's pictures or sounds were recompressed.

### Which motion stands in for which move (all Io's own, through Envoi's `halcyon-paladin.js`)

| What the fight asks | What she plays |
|---|---|
| Flame Bolt (`gloamCleave`), Nightbloom Briars (`severance`), Moonlight (`blackNoon`) | Io's crescent cut: the sickle drawn, one wide cut, a crescent of gold light (4.7 s, lands at 2.38 s) |
| Crescent Blades (`duskArc`), a counter | Io's sickle lifted to the light (3.4 s) |
| Lunar Mend (`vowStance`), a falter (`stagger`) | a kneel (1.6 s, 1.2 s) |
| her coming (`appear`), "The light gathers" (`blackNoonCharge`) | Io's hover, floating cross-legged (2 s) |
| being hit, a block | her face's own hurt look, and here a small rock back made in code |
| a burning blow | as being hit (no motion of its own) |
| her stop (`retreat`) | here: she turns, walks off and fades (the paladin only walked on the spot) |

Her strikes take longer than the stand-in's (4.7 s against 1.8 s), so her fight takes a little longer. Her crescent
move shows Io's open spellbook in her left hand, as Envoi's model does.

### Checks

Done during the work (not the closing batch): the fight on the fights lab page, played by the battle's own player to
its stop: started, her blow played, she stopped at 3/10 and walked off, "Victory!" card, **0 page errors**. Balance
sums on the tree before the change: `battle-balance` 49 of 51 (the same two of old Envoi's), `encounter-balance` every
target met.

**The closing batch** (built from `f6fef79`): `frame-test-knight` (the frame check, the knight only, with the camera's
shots), `frame-test-lab`, `frame-test-3`, `zone-test-3`, `story-test-3`, `encounter-quick-3`, `big-fights-3`,
`battle-balance`, `encounter-balance`, and the pictures. **Its results were not in when this slip was written.**
Logs: `/tmp/claude-0/-home-user-coven-of-the-moon-faire/41576e32-9c97-530a-9c7c-c502d1946878/scratchpad/knight/final/summary.txt`
(the scratch folder; not in the repo).

### Not checked

- The frame rate, her motion, the glow in motion, and how long she takes to make on a real laptop or phone (only Chris's
  can show these).
- Whether she flashes unpainted for a frame as she appears (her pictures decode while she is made).
- Zones 1, 2 and 4, and the three creature labs, were built but not opened after `halcyon.js` came out (nothing in them
  named it but the deleted fight).

### My calls (each with the other choice)

1. The rock back when hit (made in code). Other: none, as Envoi had (her face changes, but the light hides it).
2. Her stop: turn, walk off, fade. Other: Envoi's walk on the spot, then she stands there.
3. Her strikes keep their full length (4.7 s). Other: cut them short after the blow lands (her fight goes quicker, but
   the sickle would snap back).
4. Envoi's own mapping of moves to Io's motions. Other: each of her spells played as Io's own motion for that spell
   (the last-foe job's idea); that would need the battle's Halcyon moves rewritten, and new sounds and effects.
5. The five hidden-body pictures taken out to stay under 95 MB. Other: keep them (zone 3 about 94.9 MB, still under).

### Where else Halcyon is drawn (nothing changed there)

- **Zone 3, on the land:** the knight is "a tall pale light, no body": two crossed glow cards (1.5 by 3.4 m) and a lit
  ring on the ground, on the crossroads' east road, while she is due (`game/people/zone-3.js`).
- **Zone 4, on the Moonwell's stair, and later at the ship:** the townsfolk body `fortune-teller` (Zofia the
  fortune-teller's body) in a column of pale light (`game/people/zone-4.js`).
- **The Faire ending:** the same `fortune-teller` body by the well (`game/people/faire-ending.js`). A picture of it was
  queued in the closing batch: `shots/land-faire.png` in the scratch folder.
- **New question for Chris:** give her the new model on the land too. Size: about 4.3 MB more on zone 4's page and the
  Faire page (zone 3's land would share the knight's files, nearly free). Effort: about half a day: the land's people
  use the townsfolk kit, so she needs a small walker of her own (idle, a turn to face the coven, talking), and her glow
  on the land. In zone 3 she has no body on the land today at all ("all light"), which is also Chris's call.

### For the hub

- `docs/assets-list.md`: the doll and `halcyon-paladin.js` are now in use; `halcyon.js` is gone.
- `docs/questions.md`: E10 (the knight) is answered; a new one: the new Halcyon on the land (above).
- Read the closing batch's results before merging.
