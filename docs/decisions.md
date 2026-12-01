# Chris's decisions

Newest first. Every line is something Chris said, except the lines marked **Hub's call**. Those are small calls the
hub made so the work could go on, as Chris asked on November 18. He can change any of them with a word.

- **Stands** means nothing later changes it.
- **Hub's call** means the hub decided it, not Chris. It is easy to change.
- **Replaced** means a later decision changed it, and the line says which.
- **Carried over** means he decided it for one of the old games, nothing since has changed it, and it bears on this
  game. Whether it still holds for the merged game is his call; the ones that pull against each other are in
  `docs/questions.md`.

The full older record stays in the old repos and is not copied here:
`envoi-on-the-longest-night` `docs/project-notes/decisions.md` and `moon-faire` `docs/project-notes/decisions.md`.

## December 1, 2026, 00:25: the knight of light wears Envoi's new Halcyon (in `main`)

- **Built on Chris's word of November 30** ("this is the new model to use for the knight of light": Envoi's newer
  doll, in the paladin outfit, with a glow). The `knight` job copied in seven files from `envoi-on-the-longest-night`
  (`halcyon-paladin.js` and the doll's six, each with its line in `assets/INDEX.csv`) and made
  `game/battle/models/knight-foe.js`, which plays her in the fight. Only her fight changed: no level, Life, stop,
  reward or word. Zone 3's page is 94.4 MB as a file (it was 90.2); the fights lab 27.8 MB.
- **Hub's call:** the old stand-in (`game/battle/models/halcyon.js`, old Envoi's dark Gloam Knight) is deleted with
  its line in `assets/INDEX.csv`, and old Envoi's unused Halcyon fight is out of `game/battle/fights.js`. Nothing
  drew either. Both are still in the old repo.
- **Hub's calls, each Chris's to change** (they are G1 to G7 in `docs/questions.md`): she stands 1.65 m tall, the
  doll's own height (the stand-in was 2.11 m); when hit she rocks back a little; when her fight stops she turns,
  walks about 2 m off and fades into the dark; her strikes play at full length (4.7 s); her moves use Io's motions,
  as Envoi's own file maps them; five pictures that only the doll's hidden body wears were left out (0.5 MB).
- **Hub's call:** `tools/encounter-test.py` forgets what the page was told before it puts the coven at the big
  fight's spot, not after. In this slow browser the page was told in between and the check lost it (zone 3, once).

## November 30, 2026, 20:27: Chris answers four calls (the last fight, the leader, how often foes come)

- **Chris, on the last fight's four helpers (E1): "It should still be hard but less so."** He also asked whether
  "helpers" meant buff items: they are the four small foes that stand with the fire's first form (two wraiths, two
  frost wisps).
  - **Hub's call, Chris's to change (one number, `helpersUnder` in `game/battle/last-fight-data.js`):** the four
    helpers stand 2 levels under the fire. A careful level-20 coven now wins Easy 78 times in 100, Medium 41, Hard 11,
    Crazy 5 (it was 44, 14, 4, 1); an expert 91, 57, 27, 10 (it was 70, 29, 10, 2). Moon Faire's own plan measured
    Easy at 80 for the careful player. `node tools/last-fight-balance.mjs --under N` tries another number.
- **Chris, on who is drawn (F1): "When you are walking around only the witch you have selected as your leader which
  can freely be swapped is drawn walking around."** **Stands.** The other three are not drawn on the land.
- **Chris, on how often foes come (B1): "I think foes at every 58 m off the road and less on the road."** Built:
  `every: 58` off the road in `game/encounters/plan.js`. This replaces the hub's 75 of November 26.
  - **Hub's call, Chris's to change (one number, `road` beside it):** on a road, meetings are 1.5 times as far
    apart, so about every 87 m.
  - What it comes to: 377 fights in the whole game, about 10.1 hours of fighting (at 75 m it was 329 and 8.9). A
    meeting gives less in step, so the coven is the same level at each big fight. The woods round Wickhollow stay
    the kindest ground (about every 79 m), as zone 1's own file sets its shares.
- **Chris, on the knight of light (E10), after the hub asked again in plainer words: "Yes this is the new model to
  use for the knight of light: Envoi (the newer doll, in the paladin outfit, with a glow)."** **Stands.** The `knight`
  job is bringing Envoi's new Halcyon in for her fight in zone 3 (started November 30).

## November 30, 2026, 17:41: Kore wears her veil and shawl on the land

- **Chris asked:** "Do you know why the jester witch isn't wearing her cloaks". The cause: her cloth is a second part
  of her model that a fight showed and the land never did. Put right in `job/tidy`, in `main` (`701014b`). Europa had the
  same fault in a small way and is put right too.
- **Hub's call:** Noctara's model is deleted from this repo, with its line in `assets/INDEX.csv`: nothing has worn
  it since the fire took Moon Faire's final boss (November 25). It can be copied in again from Envoi if wanted.
- The nine big fights were played again on the joined game and all were won, the fire at Easy with a level-20 coven.

## November 30, 2026, 12:45: any of the four witches can lead

- **Chris, November 25 (built now):** "all four witches from the beginning, any of them can lead, so there has to be
  a thing in the menu to change who's the walking-around model." `job/leader` is in `main` (`f1bef69`): "Who leads",
  four buttons at the top of the menu's Coven tab. The choice is kept in the save and carried from page to page.
- **A correction by the hub:** the witch who walked every page until now was **Io**, not Kore.
- **The job's calls, each Chris's to change** (part F of `docs/questions.md`): the row sits at the top of the Coven
  tab; each witch has a colour and an initial, not a portrait; a new game starts with Io; the menu stays open after
  choosing; Kore and Europa take quick small steps so their feet do not slide; Io's run plays slower for the same
  reason; the other three are not drawn following the leader.
- The row's words ("Who leads", "Leading", "Kore leads now.") are stand-ins in `game/menu/menu-words.js`.
- The week's usage ran out on November 26 and came back on November 30. One job at a time from here.

## November 26, 2026, 06:10: foes are met more often; the tiniest foes stand bigger

- **Hub's call:** `job/fights-tune` was brought into `main` (`bc187d6`). What Chris felt in zone 1, measured: his
  first fight came on average 316 m (106 seconds of running) after the start, and then one every 260 m in the woods
  round Wickhollow. Now the first comes 15 to 45 m after she leaves safe ground, and one about every 75 m after.
- **Hub's call, Chris's to change (one number, `every` in `game/encounters/plan.js`):** 75 m. The job chose 58 m
  (424 fights in the whole game, about 11.5 hours of fighting); 75 m is 329 fights and 8.9 hours; it was 181 and 5.1.
  A meeting gives less in step, so the coven is the same level at each big fight. This replaces "about 180 fights".
- The grace after a fight is 25 m (it was 70). Roads have always had meetings of their own and still do; camps and
  towns are safe.
- The Forge-Spark stands 0.75 m with a stronger glow; the Wickstoat 0.80 m (the hub's call); the Glowcaps stay.
- **Not built, for Chris (B1):** more fights wear the coven down more between rests.

## November 26, 2026, 04:55: the fight camera is in `main`

- **Hub's call:** `job/fight-camera` (the Fable 5.2 sub-agent Chris asked for) was brought into `main` (`c5235d5`).
  A move has three camera beats: close on whoever begins it, the hit, back out. A giant foe looms and may be cut by
  the picture's edge; the party is no longer pulled back to fit it (beside the Great bramble a witch stood about 80
  px tall on a 1600 by 750 screen; now 183 to 229). The arena's ground runs on into the painting; numbers keep apart.
- **Hub's calls, Chris's to overturn** (`docs/questions.md`, E11): a cut, not a glide; 0.9 s close, 0.8 s on the hit.
- **A correction to the entry below:** the four helpers with the fire's first form are Chris's own Moon Faire plan
  ("the big body with four helpers"), not the job's choice. With them the game's own check of zone 4, which comes to
  the fire at level 16, loses the last fight. How hard it should be stays Chris's call (E1).

## November 25, 2026, 23:15: the game is published; the fire wears its own model

- **The game is published as linked pages** at the repo's GitHub Pages address (the second run of
  `.github/workflows/pages.yml`, 21:07, succeeded; Pages was already turned on). It updates on every change to
  `game/` in `main`. The hub's machine cannot reach that address, so Chris is the one who can see it.
- **Hub's call:** `job/last-foe` was brought into `main` (`c644a0f`). The fire's two forms wear Moon Faire's final
  boss (`game/battle/models/final-fire.js`, copied as it is, with its line in `assets/INDEX.csv`). Before the last
  fight a card asks Easy, Medium, Hard or Crazy: levels 20, 21, 22 and 22.8, as Chris decided.
- **Hub's calls, all Chris's to overturn** (`docs/questions.md`, part E): where Moon Faire's plan for the last fight
  and this game's story differ, the story's way is kept (the first form stops at 45%; only Kore's Sealed Fate ends
  the final form). The first form's helpers are two wraiths and two frost wisps. With them a careful level-20 coven
  wins Easy 44 times in 100: nothing was tuned, and how hard it should be is Chris's call.
- **The knight:** not built. The only finished one in the four sources is the new Halcyon in Envoi. Asked of Chris.

## November 25, 2026, 21:05: every page is under 100 MB; the recordings are in; the pages can be published

- **Chris, about 10:20:** he sent the last 20 recordings (the held Warden's 2 lines, the narrator's 18 for zone 4)
  and asked for files to test as a folder on his laptop, with `index.html` as the front door. Both done.
- **Chris, about 10:40:** the last fight's scaling must be in: level 20 is the player's top; before the fight the
  player picks easy, medium, hard or crazy, and the boss is level 20, 21, 22 or 22.8. **Stands** (it was decided
  before and had not been built). The `last-foe` job builds it from Moon Faire's final-fight plan.
- **Chris, 15:00:** the 5-hour window was full again and 24% of the week's usage was left. **Hub's call:** two or
  three jobs at a time, and jobs are finished before more are started.
- **Hub's call:** `job/left-overs` was brought into `main` (`60c8584`). The four zone pages are 89.0, 81.0, 90.2 and
  81.9 MB as files. Nothing seen or heard was made lighter.
- **Hub's call, for Chris to overturn:** flames lean north-east, as the story's lines say (the board had said
  north), 3 degrees for each of Odile's fingers. The lanterns' glass is see-through now, with a small flame inside.
- **Hub's call:** the pages are published by a workflow that builds them on GitHub from this repo alone. No built
  page is kept in git. It needs Pages turned on by Chris once.

## November 25, 2026, 09:15: Chris played it on his laptop

All from Chris's messages of November 25, about 09:15 to 09:45, after he opened the second set of builds.

- **Stands. Every page is under 100 MB as a file,** "so that we can make it all GitHub hosted web page connected
  pages game system ... That way you can push it to GitHub and give me a link and I can have all of it, but I could
  also download it and run it on an offline browser." GitHub takes no file of 100 MB or more. So: the game is
  published as linked pages on GitHub, and each page is still one file that runs from a download with no internet.
  Today's sizes: zone 1 124.8 MB, zone 2 110.4, zone 3 108.9, zone 4 100.5. The `left-overs` job makes them smaller.
- **Stands. The laptop comes first.** "We're focused on it working perfect on a laptop." The phone "is fine for now,
  as long as it's working".
- **Stands. The fight camera cuts in close.** "I want it to get close-ups on the person attacking. So I guess their
  attack begins, the camera zooms in on them, and then the camera backs out maybe ... the angles are good. It's just
  I think it needs to be automatically kind of cutting in closer and choosing them differently." The angles work on
  small creatures; with a giant foe (the Great bramble) the party was tiny: "based off size we need to maybe work
  camera angles". **He asked for a Fable 5.2 sub-agent at high effort for this**, and the `fight-camera` job is one.
- **Stands. Foes are met more often in the wilds.** "It just was way more running than I thought. I think that the
  foes should pop up in the wilds more often." This replaces "about 180 fights" where the two pull apart.
  **Hub's call:** about every 50 to 65 m in place of 100 to 130 m, each meeting giving less so the levels still fit.
- **Stands. The tiniest foes stand bigger; the Glowcaps stay small** ("I think it's actually kind of cute that
  they're that small"). **Hub's call:** the Forge-Spark about 0.75 m with a stronger glow; the Wickstoat about 0.8 m.
- **Stands. The fire wears Moon Faire's final boss, not Noctara's model.** "I would like that to be swapped out ...
  the final boss has already been built." The knight's model "was being built": where is not yet known.
- **Stands. All four witches from the beginning, and any of them can lead:** "there has to be a thing in the menu to
  change who's the walking around model."
- **Stands (said again). Moon Faire's fights with four witches, on Envoi's battle** (its arenas, sound, music and
  Kore's fate rules).
- **What he saw:** the fights page ran at 30 frames a second on his laptop. The front door said "file not found"
  until every file in his folder had its exact name (a second download had been given another name by the browser).
  He had not seen zone 4 yet.
- **He asked for one file with the 20 lines still to record** (the held Warden's 2, the narrator's 18 for zone 4).
  Sent at 09:35. He will go through the questions list.
- **Hub's call:** five jobs run at once: `fight-camera` (Fable 5.2, high), and on Opus 5.5 at high effort
  `fights-tune`, `leader`, `last-foe` and `left-overs` (now also: every page under 95 MB). The nine big fights are
  played again only after the camera and the last foe are in.

## November 25, 2026, 08:00: the small-things repair job is in `main`

- **Hub's call:** `job/small-things` was brought into `main`. Put right: the talk box on a phone (384 px on a 412 px
  screen), the end card's button (one line, clear of the frame-rate pill), the front door's line after the ending,
  the corner map (painted while the Begin screen shows), the flight's edge labels, the ship's lamps on zones 2 and 3
  (lanterns now), the loading words under the Begin screen, zone 3's flight out (it starts over the slip).
- **Hub's call, a stand-in for Chris's:** the leaving lines of a zone are said after "Set course", not on the land
  before she boards. No word changed. `docs/questions.md`, D8.
- **Hub's call:** a third repair job, `left-overs`, started at 07:10 (Opus 5.5, high): small people's bent knees,
  the nine big fights played again, flames that lean north, and a report on what a zone page's 100 MB are made of.
  It makes nothing of a creature or a voice lighter.
- The hub made the two small fixes the job asked for: the airship game's twelve lines in `assets/INDEX.csv` name the
  branch they were really read from; `docs/lore/story-voices-z4.html` says 142 lines, not 144.

## November 25, 2026, 07:05: the fights repair job is in `main`

- **Hub's call:** `job/fights-polish` was brought into `main` (`31fee0f`). A fight on an upright phone now fills
  the screen: a witch stands 125 to 206 px tall on a 412x880 screen, where she stood 60 to 70. A laptop and a phone
  on its side keep the numbers they had.
- **Hub's call, a stand-in:** zone 4's white sage heals the whole party as Lavender does. Until now it could be
  picked and carried but not used. What it should do is Chris's call (`docs/questions.md`, B9).
- **Hub's call:** on an upright phone the fighters are big and the painted place does not show behind them. The
  other way round is one number (`FRAMING.tall.wide.rise` in `game/battle/screen.js`). Chris's call (B10).
- **Hub's call:** one maker for every creature (`makeM7Foe`); `makePeakFoe` is kept as another name for it.

## November 25, 2026, 03:50: the whole game is in `main`; Chris sees it as it is built

- **Chris, November 24, about 20:40: "As it gets built I do want to see the whole game as you put it together."**
  **Stands.** A set of builds (the front door and the four zones) goes to him at each stage, not only at the end.
  The first went at 20:46 on November 24, before the checks were done and marked so. The checked set went at 03:50
  on November 25.
- **`main` moved to `fb4699e` at 03:45, on his word of November 24 ("you can merge to Main").** It holds the four
  jobs joined (`fights`, `creatures`, `peak-creatures`, `journey`) and what the hub's two checking sub-agents put
  right. The checks and their numbers are on the board.
- **Hub's call.** *Checks that were wrong were changed, not the game:* `flight-test` asks for the four ships that
  fly; `journey-test` waits longer for the ship to change at zone 3; `encounter-test` and
  `encounter-fights-test` expect the real creatures, the slots that are on, and count a meeting by its worth.
- **Hub's call.** *Zones 1 to 3 load their six creatures* (the joining had left that out), *zone 4's page no longer
  loads the Skiff, and the end card hides the talk box.*
- **Hub's call.** *Nothing of a creature is made lighter or bigger without Chris's word.* The Hoarmantle is
  2.18 MB against a ceiling of 1.5; the Forge-Spark is 0.49 m tall and hard to see on a phone. Both are in
  `docs/questions.md` (C3, C7).
- **Hub's call.** *Two repair jobs start,* `fights-polish` (a fight on an upright phone first of all) and
  `small-things` (the rough spots seen in the pictures), each a sub-agent on Opus 5.5 at high effort. Neither
  settles a call of Chris's.
- **Hub's call.** *The hub's whole-game check and its browser bridge are kept in `tools/hub/`,* so a new hub on a
  new machine can run every check again.

## November 24, 2026, 19:55: the two upgraded ships are approved; a new hub; the four jobs come in

- **Chris, on the picture of the four ships side by side: "Yes they look good."** So the Skiff fitted out (zone 2,
  and zone 3 until the refit) and the Cutter for the peaks (zone 4) stand as the journey job made them: built with
  the ship kit's own parts, by recipe. He saw them as they are and said yes, so they are not made again as a sculpt
  and a bake unless he asks.
- **Chris: a new hub conversation carries on** (started about 14:15). "You can merge to Main." And, on usage: "We
  have all of the fable usage of this account either get through the rest of this project or get through as much
  of it as we can."
- **Hub's reading.** *Sub-agents stay on Opus 5.5 at high effort,* as he said when he started the new hub; the hub
  itself runs on Fable and keeps its own steps few.
- **Chris, 19:55: all four sub-agents are done.** The hub brought the four jobs together in the handoff's order
  (fights, creatures, peak-creatures, journey) on its own branch first, to be checked whole before `main` gets it.
- **Hub's call.** *The journey job's three marked changes to the flight's code stand* (`game/flight/src/ships/index.js`,
  `game/flight/src/ship/build.js`, `game/flight/flight-frame.js` built again). Its brief said to change nothing
  there, but the two approved ships cannot fly without them.

## November 24, 2026, 12:00: which ship lies where; how a model is built

- **Chris: the ships.** "Have the skiff for the first two zones and have them differentiated by changing the skiff
  model to look slightly upgraded, and then the cutter for the last two zones with the same treatment. Like doing
  some slight modification to the model so it looks better." This takes the place of the hub's reading of November
  23 (Skiff, Cutter, Brig, Frigate, one at each gate). The Brig and the Frigate are not used.
- **Hub's reading, fitted to the recorded lines.** *Zone 1: the Skiff. Zone 2: the Skiff, slightly upgraded. Zone 3:
  she arrives and goes up the slip as that Skiff* (Tock, before the work: "That skiff is held together by
  stubbornness and blue thread") *and comes off it as the Cutter* (the Grey Hat: "Refit's done. She'll fly higher";
  Tock: "New ribs, new keelson, same old ship"). *Zone 4: the Cutter, slightly upgraded,* with her twelve lamps and
  the spare. Every version keeps twelve lamp hooks. The journey job makes the two upgraded looks as its third part.
- **Chris: how a model is built, from now on.** A sub-agent that builds a model is Opus 5.5 at high or extra high
  effort. It makes "a model that's like a million triangles or more, a highly detailed model", and bakes that onto
  a simpler model; and it uses "model painting in places where we already have images". That is how Aethermoor M7
  builds its creatures. Passed on at 12:03 to the peak-creatures job (the sculpt, the bake, and painting from his
  sheets) and to the journey job (new ship parts, if the baking tools run here by then).
- **A plain fact for the record:** not everything in this game is built that way. M7's six creatures were, in M7.
  The two new creatures are to be, if Blender can be made to run on this machine (the peak-creatures job's first
  task). The ships are built in code by Skies of Aethermoor's own ship kit. The people are template shapes painted
  from Chris's pictures by position.

## November 24, 2026, 10:52: the great bramble stays as it is; Briarmaw is left out

- **Chris: "The great bramble on the frozen pass is an important lore piece. If the Briarmaw doesn't fit elsewhere,
  it doesn't need to go in."** So the great bramble keeps its own body and its place, and the hub's suggestion of
  10:31 (Briarmaw as its body) is dropped.
- **Hub's reading.** *Briarmaw does not come into this game:* all eight slots are taken (the Rotwarden and the
  Glowcap; the forge-spark and the Thornhound; the Sapwight and the Rot-Stag; the Wickstoat and the Hoarmantle).
  The `creatures` job brings in six of M7's creatures, not seven, and takes out anything of Briarmaw's it had copied.

## November 24, 2026, 10:46: Chris's sheets for the Wickstoat and the Hoarmantle; the building starts

- **Chris sent both character sheets,** made from the hub's words: each shows the creature front, side and back on
  plain grey, with every part asked for. So the two designs stand as he pictured them. Their names and stories are
  still proposals until he says.
- **Hub's call.** *One sub-agent (Opus 5.5, high), the `peak-creatures` job,* builds both the way Aethermoor M7
  builds a creature from a sheet, on a branch made from `job/creatures`, so they come into the game by the same
  loader as the seven. Started 10:48. Its first task is to find out whether M7's tools run on this machine.

## November 24, 2026, 10:31: two new creatures for the frozen peaks; "the Rotwarden" stays

- **Chris: "let's make a new creature for the Frozen peaks. Maybe two new creatures that fit those slots and then
  all of the foe slots are filled."** The way of it, in his words: the hub writes a character sheet prompt for each
  (designing them itself, or through an Opus 5.5 agent); he makes the character sheet pictures; an Opus 5.5
  sub-agent builds them.
- **Chris: the Rotwarden's name can stay.**
- **Hub's proposal, his to change** (`docs/lore/zone-4-creatures-proposal.md`; the words went to him at 10:34):
  *the Wickstoat,* a white stoat of the high snow that steals flames and carries them in ice spines on its back
  (zone 4, slot A, the light-thief); and *the Hoarmantle,* a great shaggy ox with a mantle of frost that has never
  melted (zone 4, slot B, the big one). Both go on four legs, so they can be built and moved as M7's beasts are.
- **Hub's suggestion, his call:** with zone 4's two slots taken, *Briarmaw becomes the body of the great bramble,*
  the big fight on the frozen pass. Until he says, Briarmaw is brought in and improved and placed nowhere.

## November 24, 2026, 09:25: the seven creatures from Aethermoor M7

- **Chris: the creatures to bring over.** "The rot stag and the thorn hound. And the rot warden and sapwight and
  the briarmaw. Forge spark. Glowcap. I was picking the ones that look the best, and I would like to use Opus sub
  agents to improve them with your instructions." So Aethermoor M7 is now a source to copy from, for these seven
  (`CLAUDE.md`, part 1). All seven are built in M7 in full detail. Three are bosses there (Briarmaw, the Rotwarden,
  the Rot-Stag). The Thornhound fails M7's own no-stretching check: mending it here is part of the work.
- **Hub's call.** *One sub-agent (Opus 5.5, high), the `creatures` job, on a branch made from `job/fights`,* brings
  them in by one shared way and makes each its best here by eight instructions: true to its M7 look (the trial came
  out darker here); readable at night on a phone; standing right and at its true size; alive when still; every
  move readable; nothing stretching; one small effect of its own; light enough for a phone (1 MB each, aimed at).
- **Hub's proposal, Chris's to change** (each is one line of data). *Where each lives:* zone 1, the Rotwarden (A,
  the heavy one) and the Glowcap (B, the swarm); zone 2, the forge-spark (A, the one that weakens, on the Ember
  Line) and the Thornhound (B, the pair); zone 3, the Sapwight (A, the armoured one) and the Rot-Stag (B, the
  leaper, on the moor); zone 4, Briarmaw (B, the big one, by the pass), with slot A left a stand-in and switched
  off, since no pick is a creature of the frozen peaks. *When beaten, a creature is let go, not killed.*
- **For Chris to weigh:** "the Rotwarden" is a foe's name in a game whose Wardens are the people the coven saves.
- **Hub's call.** *`assets/INDEX.csv` names the branch a file was really read from* where a source has no `main`
  (the airship game, Aethermoor M7). `CLAUDE.md`'s table says so now.
- **What happened at 09:25, plainly:** the machine restarted and ended both Opus sub-agents mid-work (the journey,
  the fights' checking). Their work was committed up to 08:58 and 08:53. Both were taken up again from their saved
  state at 09:29.

## November 24, 2026, 07:58: Opus 5.5 for most tasks; the townsfolk's bodies wait; the joining starts

- **Chris: his week's Fable usage is at 74%.** "You can use Opus 5.5 effort high for most tasks. You are the
  coordinator. Whatever is running currently is ok to keep it going." So: new side work runs on Opus 5.5 at high
  effort; zone 4 and the fights (Fable) run on to their end; the hub coordinates and keeps its own steps few.
- **Chris: "I thought the NPC people models were already made."** They are: the Faire's eleven painted people (some
  on two sets of shapes) and the Grey Hat, all in the game. The 18 townsfolk of zones 1 to 3 wear those same bodies
  again (three people on the pie seller's, three on the night-watchman's, three on the baker's, and so on).
  **Hub's reading.** *The townsfolk keep the bodies they have for the first draft.* The townsfolk job's first part
  (23 new shapes, the guides, the words for 46 pictures) is kept in `main` and waits: nothing more is spent on it
  unless he asks. This takes back the hub's reading of 05:56, that new bodies were part of the first draft.
- **Chris: the phone questions wait** for "the next safe stopping point". **Hub's reading.** *That point is:* zone 4
  and the fights in `main`, the zones joined into one journey, everything checked, and one set of builds sent.
- **Chris: the flight** (made again from stage 5, or not): "let me think about the flight." Open.
- **Hub's call.** *The joining is a sub-agent's job, `journey`, on Opus 5.5 at high effort,* started at 08:01: the
  ship as the gate, the map to choose on, the next page playing the flight in, one save across the pages, a small
  front door, the ships at the other landings, and the fix for small people standing bent. Its first piece is a
  two-page trial for his phone: can one downloaded page open the next by itself, and does a save last.

## November 24, 2026, 06:58: the sky's names are approved; the five narrator lines; his Fable usage

- **Chris: yes to the sky's names.** "I like all the names you suggested in sky names." And: "lore wise I appreciate
  what you have created." What he read was the short page of first choices, so these are lore now:
  - the twin suns: **the Cresset** (the big gold one) and **the Taper** (the small blue-white one that circles it).
    In plain talk people still say "the sun";
  - the far red star: **the Vigil**;
  - the four other planets, from the suns outward, each with the fair folk's name for it: **Brasa** (the
    Fire-Eater), **Saffren** (the Outrider), then Thareia and Auros, then **Pavane** (the Hoop-Dancer) and
    **Glaswen** (the Straggler);
  - the band of free crystal: **the Amberwake**. Lamplighters say the Taper spilled it, carrying fire out to light
    the Vigil. Captains still call it "the Drift".
- **Hub's reading.** *What is still a proposal:* the exact words on each card of the star map, and the things the
  short page did not carry (the ring as "the Hoop", the storm as "the Rosette", the four planets together as "the
  High Faire", and the three ideas the proposal left out). They stay as written in
  `docs/lore/sky-names-proposal.md` until he says more. The cards' words are data and easy to change.
- **Chris sent the five narrator lines made again** (one zip). All five are new recordings with the new words'
  lengths (4.9 to 8.4 seconds), and are in the game: every narrator line of zones 1 to 3 now has a voice, 48 of 48.
- **Chris: zone 4's voices are being made now.**
- **Chris: "we are already at 60% of my weekly Fable usage."** **Hub's call.** *Nothing new is started on Fable
  without his word.* The sub-agents already at work (zone 4, the fights, the townsfolk's first part, the maps
  job's last checks) are the big spenders; whether any is stopped is his to say. The hub keeps its own work small.

## November 24, 2026, 05:56: what the first draft holds; the fights; the sky's names; the Fire button

- **Chris: a sub-agent does the rest of the fights job.** "You can use a sub agent to do the rest of the fights
  conversation." The fights conversation is done with; `job/fights` is now a sub-agent's of the hub's.
- **Chris: the first whole draft has more in it than the hub had said.** The foe picks "will have to get made", and
  "the townsfolk's own bodies and the star and planet names will have to get come up with". So all three are part of
  the first draft, not left for after it.
- **Chris: the sky's names.** The planet's name and its moon's name stand (Thareia; Auros). "We need to name the
  three stars and the other planets and any other features from that star map, using the lore that we have and
  making logical and beautiful lore continuations." He offered a fresh conversation or a sub-agent: the hub chose a
  sub-agent (the `sky-names` job). Its names are a proposal until he says yes.
- **Chris: the flight's Fire button must also aim.** On his phone the flight "does not work the same as the airship
  game originally did ... the fire button is also a joystick, so you can fire and aim at the same time, and then the
  other joystick is the steering the ship." Done the same morning, in `main`.
- **Hub's call.** *The townsfolk's bodies are made the way the eleven fair folk were,* which Chris approved: shapes
  on the shared template, then two pictures a person that only he can make, then the painting. A sub-agent readies
  everything up to his pictures. If he would rather they were painted without his pictures, that is his to say.
- **A fact found, and a call that is Chris's.** The flight was built from the oldest version of Skies of Aethermoor
  (the repo's main folders, commit `1887984`). The versions he plays, stage 4 and stage 5, are in folders of their
  own on other branches of that repo (`stage5/` on `claude/keen-thompson-qm6iz2`, commit `289e47c`). That repo has
  no branch named `main`. The hub read those branches to find out why the Fire button differed, and copied no file
  from them. Whether the flight is made again from stage 5 is his call, asked on November 24.

## November 24, 2026, 05:39: zone 4 starts

- **Chris: "zone four can get started".** He has voice tokens for zone 4's dialogue and for the narrator.
- **Hub's call.** *Zone 4 is built to fit its written lines, not the lines to fit the land.* Its 144 spoken lines
  (written November 19) go to be recorded as they stand; a sub-agent builds the land, the people and the story so
  each is true where it is said, and may not change a word. The narrator's zone 4 lines are written only after the
  land stands. This is the lesson of the five narrator lines that had to be made again.
- **What happened overnight, plainly:** the machine this work runs on stopped at about 22:30 on November 23 and
  nothing ran for seven hours. The maps job was cut off at its last checks; its work was already pushed. It was
  taken up again at about 05:40.

## November 23, 2026, 22:25: the flight is in, and the real ship lies at the jetty

- **The flight job's work is in `main`,** checked by the hub: one flight between two landings, made from Skies of
  Aethermoor, over Chris's night map; and the Skiff, baked, lying at zone 1's jetty in place of the hub's stand-in.
- **Hub's call.** *The stand-in ship is taken out of the repo,* now the real one is there.
- **The flight job's calls, each one line of data, for Chris to overrule** (`game/flight/flight-data.js`,
  `game/places/jetty-ship-real.js`): the first flight is under calm skies, gentler than any of the airship game's
  three; raiders give up after 60 seconds; long flights are hurried, up to 1.6 times; no wind; the player may turn
  back; no shards are paid; at the jetty the ship rides in the lake like a boat at a pier, not hanging in the air.
- **Still the hub's reading, for Chris to correct:** which ship goes with which gate (Skiff, Cutter, Brig, Frigate).
- **Hub's call.** *`tools/flight-test.py` and `tools/flight-ship-test.py` join the checks the hub runs.*

## November 23, 2026, 21:50: the pause menu and three save slots are in

- **The menu job's work is in `main`,** checked by the hub. One menu button on the land; the game pauses; three save
  slots; a save can be written to a file and read back.
- **The menu job's calls, each one line of data, for Chris to overrule** (`game/menu/menu-data.js`): the land has
  one button, not two; settings stay with each device and are not in a save; a save puts the coven back where she
  stood; the slot being played has no Delete (New game does that); Save to a file saves the game being played; the
  menu does not open during a fight.
- **Hub's call.** *`tools/menu-test.py` joins the checks the hub runs before sending a build.*

## November 23, 2026, 20:57: the narrator's sound is B; a list of foes to suggest

- **Chris: "option B for the narrator sound".** B is close and warm: more body low down, a little less hiss up top,
  evened out. Done the same night: all 43 recorded narrator lines are made that way, in `main`. The narrator's sound
  is settled unless he says otherwise when he hears it.
- **Chris: yes to a list of foes to suggest from Aethermoor M7,** and a sub-agent may look more thoroughly. A
  sub-agent (Opus 5.5, extra high) is reading both games and writing the list, with pictures. It only reads.
  Which creatures come in, and where, stays his call.
- **The narrator's five changed lines are still to record.** The two packets he sent (30 files) are the same
  recordings as before, file for file, with the old words for those five.

## November 23, 2026, 19:40: the great wraith's place, the four ships, Aethermoor M7 to read

- **Chris: the great wraith is moved into the fen's dark heart.** Done the same evening: the fight is offered in the
  middle of the heart's square, before the drowned hall's steps. It is one line of the fights job's data; the hub
  changed that line on his word, and nothing else of that job's.
- **Chris: "the four ships you get in the airship game are the four ships you get as travel upgrades."** This answers
  "which ship he flies first". **Hub's reading, for him to correct:** they come in the airship game's own order, one
  at each gate: the Skiff (the Zephyr) at zone 1's jetty for the flight to zone 2, the Cutter (the Gale) from zone 2,
  the Brig (the Tradewind) from zone 3, the Frigate (the Tempest) last. The flight job has been told.
- **Chris: Aethermoor M7 may be read, and only read.** "If you look at the M7 3D repo you'll see what's planned to
  be built. Just don't write there. Only read from it." So `Aethermoor-m7-` is a read-only source from now, like the
  others: never pushed to, and nothing is copied from it until a creature is wanted in this game.
  What the hub read there (its board, its bestiary's notes): 93 foes are planned (39 people, 54 beasts). About 29
  beasts are built in full detail so far, each as a sculpt of 600,000 to a million triangles baked down to a light
  one of about 50,000 that moves. Among them, of this game's zone 1 country: the thornhound, the briarling and
  Briarmaw (thorn country); the boglurcher, the marsh-light, the mire-leech, the blackwater-gar and Old Jaws (fen).
  **Which of them come into this game, and where, is Chris's call.**
- **The narrator's "sound A, B, C or D"** was the last hub's page for choosing how the narrator's voice is treated
  (A as recorded, B close and warm, C by the fire, D all round you). Chris had not seen it as a choice to make. The
  page went to him again with one line on what it is. The game uses A, as recorded, until he says otherwise.
- **The narrator's five changed lines are still to record.** The page Chris sent (48 recordings) holds the 43 already
  in the game, byte for byte, and five that speak the words as they were before the hub changed them on November 23
  to fit the land. Nothing new was taken in. The five, with their words as they now are, went back to him as a list.
- **Hub's call.** *The moth rises on the great wraith's own spot* when the camera has it in view, now that the spot
  is settled; where the camera looks when it has not.

## November 23, 2026, 16:53 and 19:00: the save menu, the maps, flying, the creatures, sub-agents

- **Chris: three save slots,** "if we can". This replaces "one save" in the plan for the whole game.
- **Chris: the star map and the 3D map of Aethermoor go into the save menu.** The hub's reading: the menu has a Maps
  part with three views, the zone's own map, the 3D map of Aethermoor, and the star map of the Thareia system.
- **Chris: the 3D map of Aethermoor is to look at, and to choose where to fly.** Flying is the airship game (Skies
  of Aethermoor). **The ships are the gates between zones, as in Envoi.** This stands with his word of November 16
  in the old Envoi's notes: a dotted line from here to there, then Skies flies the ship, with as many raiders as the
  flight is long; his four ships; moving up to the next ship is part of each gate.
- **Chris: the new creatures are being built now, in his project Aethermoor M7** (the repo `Aethermoor-m7-`).
  The hub has read nothing of it. It becomes a source when he says a creature is ready.
- **Chris: the hub may give side tasks to sub-agents,** Opus 5.5 at extra-high effort or Fable 5.2 at high effort.
- **Chris: he has more narrator lines to send.** The hub takes them in when the files come.
- **The hub read Skies of Aethermoor for the first time** (19:05). It was refused at 15:00, when Chris had named
  three repos; after his word on the flight it was allowed, to read only.
- **Hub's call.** *Three side jobs, each a sub-agent on its own branch:* `menu` (the pause menu and the three
  slots), `maps` (the two maps and choosing where to fly), `flight` (one flight, from Skies; then the real ship).
  The hub joins them and merges. Their texts are on the board.
- **Hub's call.** *A zone's flight in is played on that zone's own page,* before its landing, because the recorded
  lines for a flight belong to the zone being flown to.
- **Hub's call.** *One landing for each zone* (`game/travel/landings.js`): the jetty, the Warm Roads camp, the
  northern camp, the frozen camp. The old Envoi's three landings inside zones are left out: a zone is walked.
- **Hub's call, for Chris to overrule.** *The menu button takes the place of the two round buttons* ("who walks"
  and "numbers" move inside it), so the land has one button, not three.
- **Hub's call.** *A save slot is a copy of everything the game already keeps in the browser,* so the fights job's
  party file and the story engine do not change. *And a save can be written to a file and read back,* to carry it
  between laptop and phone: the browser's own storage stays on one device, and on some phones may not last.

## November 23, 2026, 14:57 to 15:45: the new hub; the four small things zone 1's lines speak of

- **Chris, 14:57: the new conversation is the hub.** He gave it this repo to write to and the two old repos to read,
  on `main`, and said to read the handoff and carry on from the next step.
- **Hub's call.** *Steps 1 to 4 of the handoff each wait on Chris* (the narrator's sound, its five new lines, the
  voices to edit, the fights job's step 4), *so the hub went on to step 5.*
- **Not done, and why:** the hub did not read Skies of Aethermoor. It is a source by the rules (November 18), but
  this conversation was given three repos and not that one, and adding it was refused. Chris adds it when he wants
  the flight and the real ship worked on.
- **Hub's call, for Chris to overrule.** *A stand-in ship at the end of the jetty's pier,* made new here, nothing
  copied: a plain hull 15 m long with a cabin, a mast, a tail fin, a dim amber sunstone and twelve iron lamp hooks,
  six a side. It is marked as a stand-in in its file and on the board. Which of his ships the Grey Hat flies is
  still Chris's call, and this does not settle it.
- **Hub's call.** *Each of the captain's lamps hangs lit on a hook from the moment it comes home,* the pier's side
  first. The count is the one already decided (one for every four fights won, the twelfth with the great wraith).
- **Hub's call.** *The cottage's lines are said at its gate:* within 15 m of the lane's two pillars, 12 m of the
  garden gate, or 9 m of the door. **This replaces** "coming within 34 m of Io's cottage" (November 23, below): at
  34 m a rise hides the lane, and the lamp and the gate the lines speak of could not be seen.
- **Hub's call.** *The jetty's line is said down on the quay,* where the ship can be seen, not at the top of the
  lane. **This replaces** "the first time the coven comes to the jetty" as it was built (10 m outside its ground).
- **Hub's call.** *"The gate lamp" is the cottage's own four gate lanterns:* the lane's two and the garden gate's
  two. They were there and lit already; each now has a wide warm glow.
- **Hub's call.** *Old Bridie's lantern is one of the Faire's own lantern posts,* beside her, its arm toward the
  road. She is the Faire's lamplighter.
- **Hub's call.** *The moth rises where the camera is looking, 6.5 m from the coven,* so it is seen; circles up for
  twelve seconds; then flies west and somewhat north, toward the moon, and is gone into the fog within two minutes.
  Once only. It is a pale shape in a soft light, about 0.9 m across, so it can be followed in the dark.
- **For Chris.** *The great wraith's spot is not where the lines say.* The lines he approved, and the narrator's,
  put it in the fen's dark heart where the boardwalk ends; the fight is offered 20 m out of Bogmire's north gate.
  The hub suggests the heart's square. Placing it is his call (the fights job said so), so nothing was moved.

## November 23, 2026, 13:15: the hub moves to a new conversation

- **Chris: the hub is moving to a new session.** The board gets a "Hub handoff" section: where things stand, what is
  in progress and on which branch, what is waiting on him, and the next steps in order. His decisions from this
  conversation go here.
- **Checked for this:** every word of Chris's in this hub's conversation is in the sections below, from
  November 18, 21:04 (the land is the map of Aethermoor, at one third size) to November 23, 12:13.
- **Hub's call.** *The hub's own helper tools are now in the repo* (`tools/hub/`): the place copier used for zones
  2 and 3, and three small ones for measuring and picture sheets. They were only in the old hub's workspace.

## November 23, 2026, 12:13: the narrator's recordings; the narrator should sound like a storybook

- **Chris: the narrator's lines that are still good are handed over** (three packets, 48 files). He is having the
  five changed lines made again.
- **Chris: the narrator's voice should sound like a storybook. Not off in the distance, but different in direction
  from the people's and the coven's voices.**
- **Chris: some of the voices will need sound editing, and he has to judge it by ear,** because the hub cannot hear.
- **Hub's call.** *43 of the 48 go in as recorded now;* the five whose words changed (`z2.narrator.04`,
  `z3.narrator.09`, `.10`, `.12`, `.13`) wait for the new recordings.
- **Hub's proposal, for his ear.** *The people stay one voice in the middle. The narrator is made close, warm and
  wide,* by changing the narrator's files themselves, so the game plays them the way his phone already plays the
  rest. Four ways to try on `listen-narrator.html`: A as recorded, B close and warm, C by the fire, D all round
  you. He picks a letter; the hub makes all the narrator's lines that way.

## November 23, 2026, afternoon: hub's calls made giving zones 2 and 3 their people and story

No new word from Chris here. Every line below is a **Hub's call**, made under his "let's continue on with the plan".

- **Hub's call, for Chris to overrule.** *Zone 3's story runs in the order the map gives.* The lines were written as
  if the shipyard were near the camp. On the map it is at the far end: camp, Eldergrove's edge, the cold moor, the
  crossroads, the shipyard. So the coven walks through to the shipyard first, hears the shipmaster and the Grey Hat,
  and meets the knight when it goes back up to the crossroads. Then back to the shipmaster for the name. No line was
  changed; a few are heard at a different point than the story job planned.
- **Hub's call.** *The knight stands on the crossroads' east road,* the way toward the mountains, as a tall pale
  light. She has no body on the land yet.
- **Hub's call.** *Zone 2's three dark road stones are the three old stones the Ember Line road already has,* and
  Io lights each by walking up and pressing "Light the road stone". No fight guards them yet.
- **Hub's call.** *Until the fights job reaches zones 2 and 3, the two big fights are stood in for:* walking up to
  Dawnroost's living node, or to the knight, counts as the fight met. The words before and after are all said.
- **Hub's call.** *Five of the narrator's lines were changed to fit the map,* before any was recorded:
  `z2.narrator.04`, `z3.narrator.09`, `z3.narrator.10`, `z3.narrator.12`, `z3.narrator.13`. The recording order in
  `game/people/recording/` has the new words.
- **Hub's call.** *Where each person stands, and which of the fair folk's shapes each wears for now.* In Dawnroost
  and the shipyard they stand where the new Envoi stood them, except the shipmaster (by her tall house) and the
  Grey Hat (by the slip).

## November 23, 2026, midday: hub's calls made putting zones 2 and 3 on the map

Chris's word for this (10:15 and 10:36): "I really want to get those first three zones situated", and "let's continue on
with the plan as it's been". No new word from Chris here. Every line below is a **Hub's call**.

- **Hub's call.** *Each zone is its own page for now* (`zone-1.html`, `zone-2.html`, `zone-3.html`), with its first
  camp at the middle of its own land. The flight between them joins the pages later.
- **Hub's call.** *Zone 2 is the new Envoi's five places for it, on their pins:* the Warm Roads camp, the Ember Line
  road, the forest road, Dawnroost, Dawnroost's living node. *Zone 3 is its five:* the northern camp, Eldergrove's
  edge, the cold moor, the northern crossroads, the shipyard.
- **Hub's call, for Chris to overrule.** *The shipyard stands 280 m south of its pin, out in the bay.* Its pin is on
  a headland 25 m above the sea, and the place is a rock in the sea at the end of a long bridge from the south. On
  the pin it would have stood in a pond on a hilltop. It is one number to move it back.
- **Hub's call.** *The way to the shipyard is a stone causeway over the bay,* 330 m long, sloping down from a shelf
  above the shore to the shipyard's own bridge. The coast is steep all round; the only other way was 1.9 km round
  the inlet through cuttings 34 m deep.
- **Hub's call.** *Ways out that lead off a zone stay closed* (the crossroads' east and south, to "the world").
- **Hub's call.** *Zone 3's ground is frosted grass and heather, its night cold and blue; zone 2's is meadow and
  heath with warm earth roads.* Both use the pictures their own places already bring.

## November 23, 2026, 10:36: room for new creatures

- **Chris: a placeholder for one or two extra creatures in each zone.** The game is balanced so that it works as long
  as one of them is added, and is easy to rebalance if two come in for each zone. Otherwise, carry on with the plan.
- **Hub's proposal.** *Two slots in each zone, A and B.* A is on and the game is balanced with it in; B is off, and
  turning it on is one switch and one run of the checks. Each slot has a job in a fight that the foes already there
  do not have (zone 1: a heavy one, a swarm; zone 2: a cold-bringer, a pair; zone 3: an armoured one, a leaper;
  zone 4: a light-thief, a big one). Until Chris's models come, each is a plain dark shape with two pale eyes, shown
  as "a strange creature". What each is in the story, and its name, are Chris's.
- **Hub's call.** *The rule that keeps the balance steady:* a new creature is worth, in experience and in danger,
  the same as the fights it takes the place of. Slot A takes about one fight in five in its zone.
- **Hub's call.** *The fights job builds it* (its step 4), with the whole game's levels as one plan and the
  meetings for zones 2 to 4 written ahead of their land.

## November 23, 2026, 10:15: the hub writes the narration; the first three zones; a note on balance

- **Chris: the hub writes the narration for zones 1, 2 and 3,** as a text document he takes to the ChatGPT
  conversation that made the other voices. Done: 48 lines (18, 15, 15), about 4.6 minutes, in
  `game/people/narration.js`, with the recording order in `game/people/recording/`. A proposal: his to change.
- **Chris: he wants the first three zones situated.** Next for the hub: zones 2 and 3's land, places and people.
- **Chris, a minor note: the leveling balance may have to be redone.** He has found a way to make strange creatures
  in 3D and is building models for another game on the same continent at another time; some look very good. See
  the board's note. That other repo is not a source yet.
- **Hub's call.** *What the narrator is:* a calm storyteller who sets the scene (where the coven is, what has just
  happened, what is in front of them) and never explains the story or says what anyone feels. One voice for all
  zones, not a voice already used for a person. The voice note suggests a woman of about sixty; Chris casts it.
- **Hub's call.** *When the narrator speaks in zone 1:* first at each of the coven's seven set moments; and when the
  Grey Hat has asked for his lamps, the first wisp is released, a lamp comes home, eleven are home, the coven wakes
  after a lost fight, and the first time the coven comes to Wickhollow and to the jetty. Three more lines are
  written and not yet wired (the first wisp appearing, resting at the camp, coming to the great wraith too soon):
  they need a hook in the fights job's code.
- **Hub's call.** *The narrator's sound files go beside the others,* `game/talk/audio/z1/z1.narrator.01.mp3` and so
  on, in zips `z1-narrator.zip`, `z2-narrator.zip`, `z3-narrator.zip`.

## November 23, 2026, 09:40: Chris hears zone 1

- **Chris: a person speaks only when the coven walks right up to them,** to arm's length. The first time, they speak
  by themselves and the words show; then the player taps to carry on a longer talk.
- **Chris: no spoken word from anyone at a distance,** unless the story wants someone shouting from far off, which
  would be its own circumstance.
- **Chris: a narration voice for the story's set points.** ("Maybe we should make a narration voice for narrative
  points that happen in specific situations.")
- **Chris: the opening did not make sense:** the whole party speaking, and townsfolk too, with nothing to say what
  is happening.
- **Chris, unsure: the party may speak too much.** "I don't know. Maybe not less." Not changed. Put to the story job.
- **Hub's call.** *Arm's length is 1.5 m; the Talk button shows within 2.3 m.*
- **Hub's call.** *A start screen with one button,* so nothing speaks before the player is ready (and so a phone
  will play the sound).
- **Hub's call.** *Someone already met says their short call when the coven walks right up to them again.* Chris
  did not ask for this; it uses the calls already recorded and is easy to take out.
- **Hub's call.** *Stand-in narration, in words only,* before the coven speaks at five of the set moments, until
  the story job's narrator lines are written and recorded.

## November 23, 2026: the story job's work is in; zone 1 speaks

- **From the story job's slip (Chris's words there, November 19 and 20):** he approved the story page and its calls,
  the fair folk's names, zone 1's lines and voices, calls 12 to 18 for zones 2 to 4 ("go straight on"), and zone 2's
  voices. The details are in `docs/slips/story.md` ("What Chris said here") and `docs/lore/story-page.md`.
- **The hub brought `job/story` into `main`** on Chris's "continue with the next step", since the next step was
  taking in the recorded lines and they were already there.
- **Hub's call.** *How the stage of zone 1's story moves on:* 1 when the Grey Hat's first talk is said through; 2
  when Nettie's first talk is; 3 when Old Wenna has told of the great wraith; 4 when the great wraith is released.
- **Hub's call.** *Lamps home:* one for every four fights won in the wilds, up to eleven; the twelfth with the great
  wraith.
- **Hub's call.** *What starts each of the coven's set moments:* the opening when the game begins; then coming within
  34 m of Io's cottage, 30 m of the Thornwood, 60 m of Bogmire, 40 m of the great wraith's spot; after the great
  wraith is released; and the leaving after Europa sews the flames.
- **Hub's call.** *The recordings stay as the MP3 files they came as* (64 kbps, one channel). Zone 1's add 11 MB to
  the one-file build, which is now 97 MB.
- **Hub's call.** *The townsfolk wear the fair folk's other shapes for now,* and Pell is the farm lad's body made
  small. The Grey Hat wears his own.
- **For Chris:** Tully's body is a man's and Tully's voice is a woman's. One of them should change.

## November 19, 2026, later in the morning: hub's calls made placing the people

- **Hub's call.** *Where each of the fair folk stands:* nine in the camp at their own stall, cart, booth, fire or
  gate; Old Bridie on the south road two thirds of the way to Io's cottage; Jory by the lake on the jetty road.
  All in `game/people/zone-1.js`.
- **Hub's call.** *Talking is one button at the foot of the screen,* with the person's name on it, and the words
  just over it. No choices. Nothing over the middle of the picture.
- **Hub's call.** *Stand-in words until the story's lines come,* one or two a person, several leaning on Moon
  Faire's own stand-ins. They are not lore and every one is replaced.

## November 19, 2026, 08:05: every person speaks aloud

- **Chris: every person in the game speaks aloud,** with ElevenLabs voices.
- **Chris: everyone has at least five or six lines. A few people have many more, and the story leads the player to
  them.** The size of the sound has to be thought about, so some dialogue may have to be kept small.
- **Chris: a fresh Opus 5.5 conversation at extra-high effort writes the story's dialogue,** from a brief the hub
  puts together: the lore, and what the dialogue should be.
- **Chris: the fights job's second round is done.** The hub brought step 3 (fights on the land) into `main`.
- **Chris: next for the hub is the people in the Moon Faire's camp.**
- **Hub's proposal, not approved:** `docs/lore/story-brief.md`. It marks what is Chris's settled word and what is
  proposed: these are Aethermoor's last moonlit years; the fire at Misthollow was lit by Halcyon, Io's older sister;
  the Grey Hat's twelve lamps fly on the first night and he will not fly dark. Nine calls in it are Chris's, each
  with the hub's pick. The story job's first step stops for his yes before the lines are written.
- **Hub's call.** *Zone 1 has about 236 spoken lines, about 17 minutes:* four people with 20 to 28 lines (the
  lamp-seller, the Grey Hat, Nettie, Old Wenna), fifteen with 6 to 8, and 46 for the four witches. About 11 MB
  inside the one-file build at MP3 64 kbps. The whole game should stay near an hour of speech.
- **Hub's call.** *The Grey Hat stands at the jetty,* where his ship is moored, not in the camp.
- **Chris, 08:30: the names can be made up now** (by the hub or the story job), so the people can be placed by name
  while the lines are written. **And how the sound is made:** he gives the finished lines to ChatGPT, which uses
  ElevenLabs to record them and hands back zip files labelled for the game.
- **Hub's call.** *The fair folk's names:* Odile the lamp-seller, Bashir the ribbon-dyer, Zofia the fortune-teller,
  Linnet the ballad-singer, Otto the baker, Corwin the night watchman, Ros the pie-seller, Tully the gate keeper,
  Kofi the chestnut roaster, Old Bridie the lamplighter, Jory the farm lad. The Grey Hat's own name is not said.
  Chris's to change before anything is recorded.
- **Hub's call.** *A sound file is named by its line's id* (`z1.odile.03.mp3`), one zip for each speaker and zone
  (`z1-odile.zip`). A name is said aloud only where it adds warmth, so a changed name means few new recordings.

## November 19, 2026, morning: Chris tries the rebuilt land; the fights job's steps 1 and 2 are in

- **Chris: the rebuilt land looks "so very beautiful"** and he wants to continue. The frame rate is the same as
  before on the laptop and the phone.
- **Chris: the Flipbook look on the phone** falls from 45-50 frames a second to 20-35 for the second it takes to
  cross from a town into the woods. Only on the phone, only in that look.
- **Chris: battle steps 1 and 2 are done.** The hub brought `job/fights` into `main`. The second conversation is
  ready for more work.
- **Hub's call.** *The second conversation's next work is step 3, fights on the land* (milestone 3): the party, unseen
  meetings in the wild, the join, rest at the camp. Its text is on the board.
- **Hub's call.** *A first try at the Flipbook stutter, not measured* (only the phone can show it): leaving a town,
  the fog draws back and a ring of new land was wanted all at once; now that ring is made over a few seconds, and
  when frames are already under about 54 a second the land makes less each frame. The numbers panel now shows how
  many pieces of land are waiting, so Chris can say whether the stutter comes with a high number.

## November 18, 2026, 21:04: the land you walk is the map of Aethermoor

- **Chris: the 3D world the player explores is built and mapped to match the 3D world map of all of Aethermoor.** It
  is the map he has used for all his stories, so every place stands where the map has it. **Stands.**
- **Chris: the walkable world is one third the size of the map.** A metre in the game is three metres on the map,
  across and in height. Wickhollow to the Thornwood is 1.2 km. Crossing the whole map (46 km) is about 15 km: about an
  hour and a half at a jog. Towns stay real size. (He chose it from four sizes the hub offered: true, half, a third,
  a sixth.)
- **Replaced by the two lines above:** each zone about 1.5 km by 1 km; the hub's call that zone 1 is the map squeezed
  with its places pinned; the hub's call that the long roads are 6 km at true size. The long road toward zone 2 is now
  simply the map between them, about 2.2 km.
- **Hub's call.** *The land walked for zone 1* is the map from atlas pixel (1215, 1700) to (1960, 2650): 2.5 km by
  3.2 km in the game.
- **Hub's call.** *Roads find their own way and are graded:* the easiest way by slope between the gates, never
  steeper than 18 m in 100, cutting through a rise and banking over a dip.
- **Hub's call.** *The road toward zone 2 leaves Io's cottage by its west gate* (2.6 km to where the Warm Roads camp
  will be).
- **Hub's call.** *The jetty keeps Envoi's pin, in the lake north-east of Wickhollow;* its road runs round its west
  side because its gate faces the cliffs. Moving the pin a little to a kinder shore is Chris's call.
- **Hub's call.** *The lake and rivers the hub drew by hand round Wickhollow are gone;* the map's water is the water.
- **Chris: in the Flipbook look on his phone the frame rate fell to 17 for a moment while moving from one area to
  another;** with the look off it was 60 again. To be looked into.

## November 18, 2026, late: Chris's word, and hub's calls made putting zone 1 on the map

- **Chris: a mini map,** to see where he is as the full map is wired in. Then: have an Opus 5.5 sub-agent build a
  better one than the first plain one. (It is the job `minimap`.)
- **Chris: the order.** Who walks (all four), then zone 1's hills and shores from the 3D map, then the fen's own
  ground round Bogmire, then the long road toward zone 2.
- **Hub's call.** *The map's look* is the sub-agent's design, accepted by the hub: dark blue paper, the land in
  moonlit inks, a small drawing for each place, a gold arrow for her. The small map shows 290 m across and follows
  her; the big one shows the whole zone, or the whole long road when she is on it.
- **Hub's call.** *How zone 1 lies on the 3D map.* On the map zone 1's places are up to 8 km apart; in the game they
  are within 1 km (Chris's size for a zone). So each place is pinned to its own spot on the map and the land between
  is stretched to fit: round a place the land is the map shrunk 6 times. The map's heights are divided by 8.
- **Hub's call.** *The long road is the map at its true size:* 6.07 km from the zone's west edge to where zone 2's
  first place will be, over a forested hill about 165 m high. It leaves from the jetty road.
- **Hub's call.** *Running speeds stay the place engine's:* a walk 1.3 m a second, a jog 3.0, a sprint 5.2. Four
  zones and three long roads are then about 80 minutes at a sprint and over two hours at a jog. (The earlier note
  said 4.4 m a second, which was Moon Faire's.) If the crossing should be an hour and a half at a jog, the long
  roads should be about 3.5 km: Chris's call.
- **Hub's call.** *Bogmire and the fen's dark heart stand in the fen's water,* and a road crosses water on a raised
  bank of earth until there are bridges.
- **Hub's call.** *The three other witches' light models are copied in by the hub* (Kore's from the new Envoi,
  Europa's and Callisto's from Moon Faire), so the `fights` job uses them and does not copy them again.

## November 18, 2026, night: hub's calls made while pitching the Moon Faire's camp

The reasons are in `docs/slips/zone-1.md`.

- **Hub's call.** *Where the game starts.* The Moon Faire's camp stands 70 m west and 128 m south of Wickhollow's
  square, in a meadow off the south road, between the lake and Io's cottage. A lane runs from the road to its gate.
- **Hub's call.** *How the camp is laid out.* The big top at the north, a round tent either side, two square tents, a
  half ring of four stalls to the south, two wagons drawn up behind, the well in the middle, the gate to the east.
- **Hub's call.** *Io's cottage and the jetty moved 30 m further south,* and the lake's south shore was drawn in, to
  make room for the camp.
- **Hub's call.** *A second conversation can take the fights* (the job `fights` on the board), since none of its files
  are the hub's.

## November 18, 2026, night: Chris tried zone 1 with six places

- **Stands.** With all six places on one land it still runs at **144 frames a second on his laptop** (88 to 90 with the
  Flipbook look) and **60 on his phone** (45 to 50 with the Flipbook look). His phone opens the 70 MB file. His words:
  "this is looking so good".
- **Hub's call.** *So building every place when the page opens stays,* and no lighter phone build is needed yet.

## November 18, 2026, late evening: hub's calls made while setting zone 1 on one land

The reasons are in `docs/slips/zone-1.md`.

- **Hub's call.** *Every place of a zone is built when the page opens, and kept.* It keeps walking free of stalls. It
  costs a longer wait at the start (12 seconds for six places on the hub's machine) and a bigger file (70 MB).
- **Hub's call.** *Where zone 1's places stand.* Wickhollow in the middle; the Thornwood 226 m east across the bridge;
  Bogmire 463 m east; the fen's dark heart 159 m north of Bogmire; Io's cottage 205 m south; the jetty 190 m west of
  that. They join the way their roads join in the old Envoi, with 62 to 112 m of road between neighbours.
- **Hub's call.** *The Thornwood keeps its thorn hedge and its two gates.* Everywhere else she can leave a place's
  ground anywhere.
- **Hub's call.** *One night for the whole zone.* One moon, sky and fog, which come round to each place's own as she
  nears it.
- **Hub's call.** *A place's lake or fen stays inside its own ground;* only water that reaches the edge (the
  Thornwood's stream, Wickhollow's lake and river) is carried on across the land.

## November 18, 2026, evening: Chris tried the first test

- **Stands.** The first test runs at **144 frames a second on his laptop** and **60 on his phone**, in town and in the
  woods alike. With the Flipbook look on: 90 to 100 on the laptop, 45 to 50 on the phone. He saw 90 squares of land and
  about 1,190 trees past the town on the laptop, 930 on the phone.
- **Hub's call.** *What those numbers mean for zone 1.* 144 and 60 are almost certainly the most each screen can show,
  so the test is not near either machine's limit. Zone 1 keeps the test's thickness of trees and width of view, and
  every place of the zone is built when the page opens and kept, rather than built as she comes near. If a later build
  drops under 60 on the laptop or 40 on the phone, that is the sign to thin something.

## November 18, 2026, evening: hub's calls made while building the first test

All of these are the hub's, not Chris's. Each is easy to change. The reasons are in `docs/slips/first-test.md`.

- **Hub's call.** *The land's code is new; its method is Moon Faire's.* Squares of 32 m round the walker, four levels
  of detail, skirts on the seams, rules for height and ground. It is written inside the place engine's light, textures
  and trees, so the town and the land are one picture. Moon Faire's own land files were not copied: they are lit by a
  different shader and read Moon Faire's painted map.
- **Hub's call.** *The test's land is made up.* The lake to the west, the river past the east side, the Thornwood
  across the bridge, the stone ring and the pool are the hub's layout. The real zone 1 takes its broad shape from the
  3D map of Aethermoor.
- **Hub's call.** *The town is open on every side.* Io can leave Wickhollow's ground anywhere that is not water or
  solid, not only by its three roads.
- **Hub's call.** *The camera's zoom is gentler than Moon Faire's:* 1.2 times as far walking, about 1.5 times running
  (Moon Faire: 2.15 and 4.9). The fog here is close, and she would be lost in it.
- **Hub's call.** *Walking speeds stay the new Envoi's for now:* walk 1.3, run 3.0, sprint 5.2 metres a second.
- **Hub's call.** *The herbs on the ground are Moonpetal and Lavender,* Envoi's two healing herbs. Their look is a
  small picture painted in code: a stand-in until Chris wants to paint them.
- **Hub's call.** *The fog by place:* the town keeps its own; the woods are thicker (it ends at 92 m); the Thornwood is
  thickest and paler (it ends at 62 m), in the Thornwood's own colours.
- **Hub's call.** *How the game's files are laid out:* `game/` holds the pieces (`engine/`, `places/`, `witches/`,
  `pages/`), `tools/` the builder and the checks, `builds/` the built files, which are not kept in git.
- **Hub's call.** *Left out of the first test:* the keepsake shimmers, the two fonts, the painting-from-above button.

## November 18, 2026, afternoon: Chris's answers to the 13 questions

He said yes to all 13 suggestions in `docs/questions.md`, and added the following in his own words. Where his own
words go further than a suggestion, or differ from it, his own words are what is written here.

How the work goes from here:

- **Stands.** Build the game. The hub makes the small calls itself, writes each one here marked "hub's call", and keeps
  going. It stops to ask only for something that can't be undone, or a big change to the story.
- **Stands.** The hub is the creative director for how the game goes together. He answers questions when asked.
- **Stands.** The order: the first test (the Thornwood with Wickhollow), then the rest of zone 1, then the fights
  joined on, then the people, then zones 2 to 4.
- **Stands.** One HTML file at each milestone for him to try. Push often. Keep `docs/BOARD.md` up to date so a new hub
  can pick up at any point.
- **Stands.** The hub may use Opus 5.5 sub-agents to write lore and dialogue, or for any task where they help. The hub
  may also give him prompts to take to another AI to make pictures.

The world (questions 1, 5, 6, 7, 11, 12):

- **Stands.** The world is Aethermoor: the 3D continent map from the Envoi repo is the world. He is proud of how that
  map looks and wants to stick with it. It may be altered slightly to fit the Moon Faire's camp where the game starts.
- **Stands.** Moon Faire's open land is used to add the wilds you explore.
- **Stands.** Each zone becomes one open land of about 1.5 km by 1 km, with its towns at real size and the distances
  squeezed. Walking into a town is seamless: no fade.
- **Stands.** Flying should be strongly encouraged, so walking far must really be far. Running the straight road
  across the whole map, with no fights, should take about an hour and a half. Not three hours.
- **Stands.** Air travel uses his airship game, Skies of Aethermoor. It may be copied into this repo so it can be
  used. (So it is now a third read-only source. Its repo is `chriskizer91-ops/airship-game-in-aethermoor-`.)
- **Stands.** The game is a number of pages in this repo that call each other. He is not sure of the wording and
  leaves how to the hub.
- **Stands.** One final fire, at Misthollow's dead Moonwell.
- **Stands.** The moon's name is **Auros**.
- **Stands.** The setting is dusk to night. The wilds should look a little different from the towns: tree cover and
  heavy fog, so you cannot see as far.
- **Stands.** Laptop first.

The party and the story (questions 3, 8):

- **Stands.** All four witches are in the party from the beginning. (His own words. This replaces the suggestion of
  one witch joining per zone.)
- **Stands.** Who you walk as is selectable: any of the four, from the start of the game.
- **Stands.** The game starts at the Moon Faire's tent centre. The hub picks where that is; it has to be in zone 1.
- **Stands.** Some lore has to be made up for this. A first thought of his: Io's cottage is her family's cottage.

The fights and the levels (questions 2, 4, 9):

- **Stands.** The fight is Envoi's new battle. Bring in Europa's and Callisto's moves. Moon Faire's wild-plant herbs
  beside Envoi's shop herbs. The eight pretend players are a second check.
- **Stands.** Envoi's four zones, with gate fights at levels 5, 10, 15 and 20.
- **Stands.** Level 20 is the highest a player can reach. The final boss is harder than that, with a choice of easy,
  medium, hard or crazy: levels 20, 21, 22 and 22.8.
- **Stands.** About 180 fights should be what it takes to reach level 20.
- **Stands.** Foes are met Moon Faire's way (unseen, only in the wild) at Envoi's rate.
- **Stands.** Io has to be able to find herbs growing on the ground in the wilds.

The people (question 10):

- **Stands.** The fair folk are themselves at the Faire's camp. Townsfolk stay on the fair-folk bodies. The doll plays
  a few important people. The Grey Hat captains the ship. Whether the lines are redone is left to the hub.

The first test (question 13):

- **Stands.** Io walks out of Wickhollow's square into open land and back, with no fade. The land is Moon Faire's kind
  of land (drawn in squares round the camera, far hills, fog), wearing Envoi's zone 1 textures and the Thornwood's
  thorny trees.

### Hub's calls made with these answers

- **Hub's call.** *All four from the start, and any of them can lead.* His message said both "yes to all 13 as
  written" and, in his own words, "you start with all 4 at the beginning". The two disagree on question 3 (and on
  question 8, where the suggestion was Io first). The hub took his own words. To change: say "one witch per zone".
- **Hub's call.** *How 1.5 km zones and a 90-minute crossing fit together.* Each zone's own land is about 1.5 km by
  1 km. The zones are joined by **long wild roads of about 6 km each**, about 22 minutes at a run. Four zones and
  three long roads come to about 24 km, which is about an hour and a half at the land's running speed (4.4 m a
  second). The long roads are what make flying the easy way.
- **Hub's call.** *What "pages that call each other" means here.* In the repo the game is separate pieces, each in its
  own folder: the land, each town, the battle, the map, the flight. A build for Chris packs the pieces it needs into
  one HTML file. Whether the finished game is one file or a few that open each other is decided when the fights are
  joined on.
- **Hub's call.** *The hub builds too.* When the hub builds a piece itself it still uses a branch `job/<name>` and a
  slip, then merges into `main`, so the record reads the same whoever did the work.
- **Hub's call.** *Lines.* Every line is written new, after the opening lore is agreed. The 480 Moon Faire lines are a
  model of the voice only.

## November 18, 2026: the new repo and how it works

- **Stands.** The game is **Coven of the Moon Faire**, a game made from two: the new Envoi and Moon Faire. Its repo is
  `chriskizer91-ops/coven-of-the-moon-faire`.
- **Stands.** The two old repos are read-only sources, on their `main` branch. Never push to them.
- **Stands.** One conversation is the hub. Only the hub edits `docs/BOARD.md` and merges into `main`. A job
  conversation works on its own branch `job/<name>` and writes only `docs/slips/<name>.md`.
- **Stands.** An asset is copied in only when the game uses it: the finished piece, not its references or tools, with
  a line in `assets/INDEX.csv` (source repo, branch, commit, path, what it is, date).
- **Stands.** The game never loads anything from the old repos.
- **Stands.** His newer word beats older notes. Lore is not final until he says so.
- **Stands.** Plain words, pictures and simple numbers for him, and uncluttered phone screens. Builds are single HTML
  files he can open on his laptop and phone.
- **Stands.** The repo is public: no keys and no private details.
- **Stands.** Don't build the game yet. First the rules, the board, the asset list and the questions. Building starts
  after his answers.
- **Stands.** The first build is a test: Moon Faire's open land around the Thornwood, with Envoi's Wickhollow in it.

## November 18, 2026: the merge (from the old repos' notes)

- **Stands.** The 3D Envoi and Moon Faire become one game.
- **Stands.** No new claude.ai project for it. The rules, the knowledge and the game notes live as files in this repo.
- **Stands.** The plan: use Envoi's zones, 3D world map, combat and everything else already built for the 3D Envoi.
  Bring in Moon Faire's NPCs, lore and open map. Use the open map to make the wilds of the Aethermoor 3D map walkable,
  everywhere or at least much more of it. Then keep building from there.
- **Stands.** The lore, the NPCs' minds and the combat balance across the whole game all need reworking. Moon Faire's
  gating is different from Envoi's.
- **Stands.** He feels Envoi is further along, because he already made a 2D version of it, though his more recent work
  went into Moon Faire.

## Carried over from the new Envoi (November 15 to 17)

The world and travel:

- The four zones are the game's four level bands: Wickhollow and the fen; the Warm Roads; the northern wilds; the
  northeast peaks.
- Every area that looks walkable must be walkable. He likes little pockets to walk into. Many items exist only as a
  shimmer, with a card when found.
- The wild zones are larger open fields, with creepy thorny trees, more to explore, and heavy fog so less is drawn.
- Flying between zones uses his airship game, Skies of Aethermoor, with its own four ships. Raiders attack on every
  flight: one, two or three by distance. A zone opens on the party's level, and the crystals or ship upgrade for that
  flight. Skies' Crystal Shards and Envoi's shards are one currency. Flights use the night map.
- The map of Aethermoor is a real 3D model of the land, not the painting on a shape. It shows where you are whenever
  you travel.
- The star map of the Thareia system is the game's star map: twin suns, a far star, Thareia and its moon, four other
  planets. Aether crystal and the airships' amber sunstone are the same stone.
- The laptop is the main screen for the 3D world, as detailed as it can draw. The phone is secondary.
- No see-through buildings. The camera may go to right above the walker when it has to.
- Two looks to switch between: as painted, and a very fine Flipbook look with a slider.
- On a laptop, tapping a direction twice runs, Shift sprints, and there is no on-screen joystick.

The fights, the people and the story:

- Moon Faire's Io and the Jester are the heroes of Envoi's places. The Jester is named **Kore**.
- The four are the coven quartet: Io the Herbal Witch, Kore the Jester, Europa the Fox, Callisto the Ranger. His bigger
  story is how the four come to know each other.
- Io and Kore are very close friends, not sisters.
- Kore plays by Moon Faire's Fate rules. She gets very high HP, goads foes into hitting her, and her Fate move is
  overwhelmingly powerful. Kore never misses. Nothing in her numbers is final.
- Keep Envoi's levels, foes and how often they come. Only the final boss comes from Moon Faire.
- Halcyon is a woman on Moon Faire's base doll in the paladin outfit, with a glow made in code.
- Noctara is replaced by Moon Faire's final boss, so darkness can mean something different.
- Moon Faire's fair folk, at their lightest, play the townsfolk. Their words must be written new.
- Still deciding: whether the base doll's outfits, with face coverings, should play some people instead.
- It is an alternate universe to the first Envoi and does not have to agree with it.
- Both witches get a trance glow made in code. Curtain Call glows purple, with mist or pixel motes.
- The battle's sounds are all new and made in code. The six dark music pieces are locked in, with where each plays.
  His own songs are on hold, to come back to.
- Every saved asset stays labeled, so it can be used again in later games.

## Carried over from Moon Faire (November 10 to 16)

- Everywhere is a 3D open world to walk and explore. Meeting a foe while walking cuts to a fight.
- Foes in the open are unseen chance meetings, only away from lamps and people.
- The camera zooms by itself: closest standing, further walking, furthest running.
- The fair folk each have a mind and about 40 lines, which depend on how often you have talked, whom else you have
  met, how far the game is and your level.
- Combat is turn-based, "like chess", with no penalty for slow clicking. Numbers grow 20% a level.
- 20 levels, about 180 fights, level 20 the top.
- Fights start with the HP and MP the party has. Io's herbs, picked from wild plants, refill them between fights. A rest
  spot refills everything.
- Before the final fight: easy, medium, hard or crazy (levels 20, 21, 22, 22.8). The final boss has two forms, helpers
  first and then alone, with the party refilled between them.
- Finds are at half strength.
- Which weight of model where: Lightest for walking and fight distance, Light for close-ups and talks, Full only in a
  viewer in the menu.
- Power order, strongest magic first: the Jester, the Fox, Io, the Ranger. The Jester has the highest HP.
- The Moon Faire is a normal fair that follows the moon round the planet. The moon goes round once every 500 years.
- Moon phases are not part of the witches' magic.
- The airship captain (the Grey Hat) is a friend of the Moon Faire, and is done as a model.
