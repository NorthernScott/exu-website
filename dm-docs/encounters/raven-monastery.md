---
title: The Monastery of the Folded Wings
date created: Saturday, October 17th 2026, 8:45:00 pm
date modified: Sunday, November 22nd 2026, 1:55:24 pm
aliases: [folded wings, raven monastery, shin rescue dungeon]
tags: [dm-only, dungeon, encounters, raven-queen, undead]
references: [hollow-abbess-bestiary, lazy-dm-prep-guide, necromancer-bestiary, necromancer-cr10-bestiary]
party level: 5
---

# The Monastery of the Folded Wings

A remote mountainside monastery of the Matron of Ravens has been taken over by a lone necromancer. She has stolen Shin’s soul. The party climbs up through four levels: river caves, desecrated catacombs, a quiet undercroft, and a vast, mostly abandoned monastery. At the top, the necromancer hides behind the living monks she holds hostage, beside a wall of jars full of stolen souls.

> [!NOTE] Placeholder names
> The monastery, necromancer, abbesses, mother superior, ghost, and kobolds were named by me. **Rename any of them to match what you’ve established at the table.** The necromancer’s motive (see [The Necromancer](#the-necromancer)) is also a suggestion; swap in what you’ve already told the players.

## At a Glance

| Level | Map | Feel | Threat | Key Secret |
|-------|-----|------|--------|------------|
| 1. The Weeping Caves | [JSON](../maps/raven-monastery/level-1-caves.json) | Wet, dark, disorienting | Hazards, getting lost; kobold scouts | The Deep Way to the Underdark (area 6) |
| 2. The Catacombs | [JSON](../maps/raven-monastery/level-2-catacombs.json) | A slog through the desecrated dead | Many low-tier undead; the Hollow Abbess | The Name-Grave and the Rite of Recall (area 12) |
| 3. The Undercroft | [JSON](../maps/raven-monastery/level-3-basement.json) | A quiet breather that sets the tone | Almost none | The hiding novice; black candles |
| 4. The Monastery | [JSON](../maps/raven-monastery/level-4-monastery.json) | Vast, haunted, then tense | Wraiths and specters; the necromancer | The rune scroll (area 8); the soul jars (area 19) |

**Balance:** Four level 5 PCs, with Shin out of action. The NPC bard (level 5, with access to every Bard spell up to 3rd level) is their healer. The 2024 DMG budgets for four level 5 characters are Low 2,000 XP, Moderate 3,000 XP, and High 4,400 XP. **In play, the party fights well above that:** the NPC bard and the Gemini clone both take full turns, and the magic items add more. Budget them as six level 6 characters: **Low 3,600, Moderate 6,000, High 8,400 XP.** The final fights (areas 17 and 19) use this budget; difficulty labels on other rooms still use the original one, so expect those fights to run easier than labelled. If Shin’s player runs a stand-in character, add roughly 25% to each fight.

**Healing is scarce on purpose.** The catacombs drain resources, the undercroft lets the party recover, and the monastery is the final push. Potions are placed where they’ll matter (see [Treasure Summary](#treasure-summary)).

### Importing the Maps into Dungeon Scrawl

1. In Dungeon Scrawl, create a separate layer for each level and select it.
2. Open the plugin menu, choose **Import One Page Dungeon**, and drop in that level’s `.json` file.
3. Clean up afterwards:
	- **Level 4:** erase the Colonnade’s (18) south wall, which should be open to the valley.
	- **Level 1:** if the river water didn’t come through, paint it in.

Each level has a matching `.png` preview in [`maps/raven-monastery/`](../maps/raven-monastery/). If an import comes out wrong, you can use the PNG as a background image instead. To change a map, edit `build_maps.py` and run `uv run --no-project --with pillow python build_maps.py` in that folder. It rebuilds the files and checks every door.

1 square = 5 feet throughout.

---

## The Necromancer

**Ysolde Marrow, the Soul-Binder** ([stat block](../bestiary/necromancer-cr10-bestiary.md)), CR 10. She works alone, commands many undead, and relies on control spells and hostages rather than big damage.

**Her reasoning (suggested):** Since the Apogee Solstice, something has gone wrong with death. The Matron of Ravens no longer collects the souls of the dead (Alarise knows the reason: the Matron’s essence was severed from her body after the Rites of Catatheosis). Souls linger, lost. Ysolde noticed. Her plan:

1. **Run the Well of Souls in reverse.** The order once sent souls on to the Matron through it. Ysolde means to use it to pull every lingering soul in the valley into her jars. A thousand bound souls would make her something close to the keeper of the dead the Matron used to be.
2. **She needs a keystone:** a living soul touched by a god who still answers. Shin, a Life cleric of Avandra, is that soul. Without Shin’s soul, the reversal can’t start.
3. **She is looking for Avaliir.** Her notes show she knows the Matron’s laboratory exists somewhere in the Shattered Teeth, and that the ghost in the Observatory (8) holds part of the key. He refuses her. This makes her a direct rival to Alarise’s quest.

**The Alert Clock.** Track Ysolde’s awareness from 0 to 6:

| Trigger | Clock |
|---------|-------|
| A loud fight in the deserted wing (areas 2–13) | +1 |
| Forcing the barred door (14) noisily | +1 |
| A failed group Stealth check in the used wing (areas 14–19) | +1 |
| Being seen outside, against the cliff face (the Gatehouse crack or the Colonnade) | +2 |
| The Bell Tower (11) bell rings | +3 |
| A monk or hollowed servant raises the alarm | +2 |

- **0–2 (Unaware):** Ysolde works in her office (19). Prior Ansel (a Wight) walks the used wing.
- **3–5 (Wary):** She casts *mage armor* and moves to the Main Chapel (17) with two Ghasts, with her charmed monks already gathered. Patrols double.
- **6 (Ready):** She sets an ambush in the Main Chapel (17), using the monks as shields, with Shin’s jar in her satchel. If the party reaches the office first, the jars there are unguarded.

---

## Level 1: The Weeping Caves

![Level 1 preview](../maps/raven-monastery/level-1-caves.png)

The river runs out of the mountainside below the monastery. The monks once drew water here and carved a stair up to their catacombs. **The cave route is the stealthy approach.** The monastery’s windows face the valley, and anyone climbing the road is seen. **Main path:** 1 → 2 → 4 → 10 → 11 → 12.

**Light:** It is pitch dark throughout, except the Glowcap Grotto (5), which is dimly lit. Ada and Lucien have darkvision; Alarise and Helga need light.

**Getting lost.** Leaving the Three Throats (4) or passing through the Wormways (9) takes a DC 13 Wisdom (Survival) check, or DC 16 without bright light. On a failure, the party loses 30 minutes, comes out at a random connected area, and rolls on the Cave Hazards table.

**Cave Hazards (d6)**

| d6  | Hazard                                                                                                                      |
| --- | --------------------------------------------------------------------------------------------------------------------------- |
| 1   | **Rockfall.** Each creature makes a DC 13 Dexterity save, taking 2d10 bludgeoning damage on a failure or half on a success. |
| 2   | **Bad air.** A pocket of foul gas: DC 12 Constitution save or poisoned for 10 minutes.                                      |
| 3   | **Slick stone.** One creature makes a DC 12 Dexterity (Acrobatics) check or falls into the river (see area 2).              |
| 4   | **Cold.** Everyone is soaked: DC 11 Constitution save or have disadvantage on Ability checks until warm.                    |
| 5   | **Bats.** Two Swarms of Bats boil out of a crack. They scatter after 2 rounds.                                              |
| 6   | **False echo.** Someone hears a voice calling their name from the wrong passage. Nothing is there, which may be worse.      |

### 1. Cave Mouth

- **See:** A broad cave mouth with a cold, fast river spilling out of it to the valley below. Mist hangs in the entrance; ferns and moss give way to bare black stone ten paces in.
- **Feature:** Banks of shingle on both sides. Fresh boot prints head inside: one set, light, plus the dragging tracks of many bare feet that don’t step quite right (Survival DC 12 identifies them as the shuffling dead).

### 2. River Gallery

- **See:** A narrow gorge, with the river a churning channel down the middle. The banks are slick black stone.
- **Hazard:** Moving at more than half speed on the banks takes a DC 12 Dexterity (Acrobatics) check; on a failure, the creature falls in. The current carries it 20 feet downstream each round. Getting out takes a DC 13 Strength (Athletics) check, and each round in the rapids deals 1d6 bludgeoning damage.
- **Feature:** The western bulge is a dry shelf with old monks’ iron rings set in the stone, once used for hauling water buckets.

### 3. Drowned Sump

- **See:** A still, black pool, 20 feet deep and colder than the river. A flooded passage leads off underwater and goes nowhere: it is a 40-foot dead end.
- **Treasure:** At the bottom lies a drowned kobold, a scout who went missing earlier. Its belt pouch holds three moonstones worth 50 gp each and a *Potion of Healing*. Diving needs held breath and a DC 12 Strength (Athletics) check against the cold.
- **Clue:** The kobold’s presence is the first hint that something lives deeper in the mountain.

### 4. The Three Throats

- **See:** A junction cavern. Three passages open off it (west, east, and north along the river), and the sound of running water seems to come out of all three.
- **Feature:** The navigation check happens here. **The kobolds watch this room** from the West Throat. Any character with a passive Perception of 15 or higher glimpses yellow eyes in the dark before they vanish.

### 5. Glowcap Grotto

- **See:** A vast cavern of luminous fungus: blue-green glowcaps waist-high, puffball clusters, and dripping stone. The room is in dim light. It is beautiful.
- **Hazard:** Stepping on a puffball (Wisdom (Perception) DC 12 to avoid them) means a DC 12 Constitution save. On a failure, the creature is poisoned for 1 hour and sees passages that aren’t there; it has disadvantage on navigation checks.
- **Feature:** Glowcaps can be harvested for light (they glow for 24 hours, giving dim light in 10 feet).

### 6. Weeping Alcove

- **See:** A dead-end alcove whose back wall is a curtain of wet calcite flowstone that seems to weep. Nothing seems unusual.
- **Secret, the Deep Way (very hard to find):** Behind the flowstone, a narrow fissure breathes cold, dry air from far below.
	- **Without the kobolds’ hint:** Wisdom (Perception) DC 22, or Wisdom (Survival) DC 20 by testing the airflow.
	- **With the hint:** DC 15.
	- **Breaking through:** Strength (Athletics) DC 14, or 10 minutes with tools.
- **Beyond:** A tight passage and worn steps lead down toward the Underdark (D on the map). This is a seed for later; nothing here needs to be resolved.

### 7. Kobold Blind

- **Creatures:** **Skritch** (use the Scout stat block) and three Kobold Warriors, a scouting party from a warren deep below. They are hidden on the raised ledge (Stealth +4, so they win most contests in the dark).
- **Why they’re here:** The “bone-witch’s” dead keep falling into their tunnels. Ysolde dumps the remains of her failures down the Split Chasm (11). The kobolds’ Big Mother sent them to find out why.
- **Discovering them:** Following their tracks, spotting the eyes at area 4, or stumbling into the blind.
- **Making them talk:** Intimidation DC 13, Persuasion DC 13 with food or shiny things, or fighting them to half strength. Skritch says:
	- *“Deep Way is past the glowing garden, where the stone cries and the wind breathes cold. Not tell anyone. Big Mother eat Skritch.”* This sets the area 6 DC to 15.
	- *“Bone-lady upstairs rings bell, dead walk. Big dead lady with stick guards up-stair. Don’t fight stick-lady.”*
	- They don’t know about the Name-Grave, but they have heard “the old dead sing in the bone rooms” (the Choir, Level 2 area 9).
- **If attacked:** They scatter into the Wormways. Fighting them gains the party nothing, and they will remember it.

### 8. Guano Slope

- **See:** A steep, stinking slope carpeted in bat guano under a roost of thousands of bats.
- **Hazard:** Climbing or descending takes a DC 13 Dexterity (Acrobatics) check. On a failure, the creature slides 20 feet, lands prone, and takes 1d6 bludgeoning damage. A loud noise or bright light disturbs two Swarms of Bats.
- **Feature:** A tight crawl (squeezing) loops back to the Cave Mouth (1). It’s a way to get lost, or a way out.

### 9. The Wormways

- **See:** Twisting tubes 5 to 10 feet wide that loop back on themselves.
- **Feature:** The navigation check applies here. **The Swallow** (the dead-end spur heading west) has a strong draft from a crack too narrow for a fist. It is a red herring for the Deep Way; a successful check at area 6 can recognize that this draft is “wrong” (warm and damp, not cold and dry).

### 10. Falls of Sorrow

- **See:** The river pours out of a shaft in the ceiling 40 feet above into a churning plunge pool. Spray soaks everything.
- **Hazard:** The roar imposes disadvantage on hearing-based Perception checks. Reaching the Split Chasm means climbing the wet ledge to the west: Strength (Athletics) DC 12, or a fall of 15 feet into the plunge pool (1d6 bludgeoning damage, no worse).
- **Clue:** The water tastes faintly of grave soil and old incense. It drains from the Weeping Crypts (Level 2, area 6) above.

### 11. Split Chasm

- **See:** A 10-foot-wide crevice splits the cavern from north to south. The monks’ old rope bridge hangs in rotten tatters from iron pins.
- **Crossing:**
	- **Jump:** A running long jump needs Strength 10 or higher in the 2024 rules; Helga clears it easily. Otherwise it takes a DC 12 Strength (Athletics) check.
	- **Climb:** Down and up takes a DC 13 Strength (Athletics) check.
	- **Rope:** If someone rigs a line, everyone crosses safely.
- **Fall:** A creature that falls drops 20 feet onto a lower ledge (2d6 bludgeoning damage) and must climb back up (DC 13).
- **Feature:** Far below the ledge, the chasm floor is heaped with broken bodies: Ysolde’s discards. Some still twitch.

### 12. Monks’ Stair

- **See:** Worked stone at last. A square chamber with a stair carved into the rock leading up. Above the stair, a raven with folded wings is carved into the lintel, worn smooth by centuries of hands.
- **Feature:** Alarise recognizes the carving: **the folded wing is the Matron’s symbol for rest**. The stair climbs 60 feet to the Ossuary Landing (Level 2, area 1). The bronze gate at the top hangs open; Ysolde came this way.

---

## Level 2: The Catacombs of the Folded Wings

![Level 2 preview](../maps/raven-monastery/level-2-catacombs.png)

Five centuries of the order’s dead, in niche-lined halls cut into the mountain. Ysolde has thoroughly desecrated them: niches torn open, bones scattered, black candles in every alcove. **This level is a slog.** It should drain the party before they reach the abbess. **Main path:** 1 → 2 → 3 → 4 → 8 → 9 → 13.

**Every corridor is lined with burial niches** stacked three high. The Niche Warren (the passages west of area 4) is nothing but niches.

**The Desecration Clock.** While the black-candle circle in the Desecrated Shrine (4) burns, roll on the Wandering Dead table **every 15 minutes and after every loud fight**. Once the circle is broken, roll every hour instead.

**Wandering Dead (d6)**

| d6 | Encounter |
|----|-----------|
| 1–2 | Nothing. Bones shift in the niches as you pass. |
| 3 | 1d4 + 2 Zombies (novices in rotted habits) |
| 4 | 1d4 Ghouls, gnawing |
| 5 | 1 Specter drifts through a wall |
| 6 | A patrol: 1 Wight with 2 Skeletons |

**The Raven Trail (the path to the hidden grave).** By the order’s tradition, the way to an abbess’s Name-Grave is marked with ravens carved into the walls: *“the Matron alone knows where her daughters sleep.”*

- **Reading the ravens:** Alarise recognizes them automatically. Anyone else needs Intelligence (Religion) DC 13 to see that they are wayfinding marks.
- **Where they are:** areas **3 → 6 → 11 → 10**. Each raven’s beak points the way to the next.
- **The end of the trail:** In area 10, the raven’s eye is the latch of a secret door.

### 1. Ossuary Landing

- **See:** The stair opens into a chamber whose walls are built entirely of skulls and long bones, arranged in patterns of wings. Many have been pulled down.
- **Creatures:** Six Skeletons (300 XP) assemble themselves from the fallen bones once the party is halfway across: three in round 1, then three more in round 2.
- **Feature:** A side archway (north) leads to the flooded Weeping Crypts (6).

### 2. Gallery of the Novices

- **See:** A long, pillared gallery where novices who died before taking their vows are interred. Their niches are small. Too small.
- **Creatures:** Eight Zombies (novices) and two Ghouls (800 XP, Low). The zombies come out of the niches in a shambling wall while the ghouls flank through the pillars.
- **Tone:** This should be the first fight that feels sad rather than scary.

### 3. Hall of Bones

- **See:** An ossuary chapel whose vaulted ceiling is built of bones. Chandeliers of pelvises and skulls hang above, and black candles burn in the eye sockets.
- **Creatures:** **Brother Otann** (a Wight), the old ossuary-keeper, and four Skeletons (900 XP, Low).
- **Hazard:** Any thunder damage, or a creature slammed into a wall, brings down a section of bone-wall: DC 13 Dexterity save or 2d6 bludgeoning damage and restrained (escape DC 12).
- **Raven Trail:** A raven carved above the west archway, its beak pointing west toward the crypts.

Helga massacres Brother Otann.

5 Novitiate Zombies appear from the Gallery of the Novices. Alarise destroyed them in darkness with aid from Lucien, Ada’s broom, and Helga.

### 4. Desecrated Shrine

- **See:** A shrine to the Matron, defiled. The altar has been smashed and the raven statue beheaded. A circle of thirteen black candles burns on the floor around a bowl of grave dust, and the flames lean toward anyone alive.
- **Creatures:** Two Ghasts (900 XP) guard the circle.
- **The Circle:** On initiative count 20 each round, 1d4 Zombies rise from the floor while the candles burn (50 XP each). A creature can use an action to snuff 1d4 candles; water, wind, or thunder snuffs them all within an area. Snuffing the last candle stops the zombies and slows the Desecration Clock.
- **Clue:** The candles are made of something greasy and grey. The rest of the batch is in the Chandlery (Level 3, area 5).

Helga mercs the first Ghast that was eating the heart of a priestess.
Helga's Gemini Duplicate takes the second ghast to half hit points. Alarise then scorpion kicks its head off.

### 5. Embalmers’ Hall (Optional)

- **See:** Stone slabs, drainage channels, and racks of ancient embalming tools and jars of preserving salts.
- **Creatures:** One Ghast and three Ghouls (1,050 XP), feasting on a fresh body: a traveller from the valley, not a monk.
- **Treasure:** An embalmer’s kit and a sealed jar of preserving salts. Rubbed on a corpse, the salts act as *gentle repose* for 10 days.

### 6. Weeping Crypts

- **See:** A low hall of stacked crypts, flooded knee-deep with icy water that seeps from the walls. This is the source of the waterfall below.
- **Hazard:** Difficult terrain. Five Zombies lie submerged (250 XP); they grab at legs (+3 to hit, grappled, escape DC 11) before rising.
- **Raven Trail:** A raven on a pillar, its beak pointing north toward the Collapsed Stair.

### 7. Charnel Pit (Optional)

- **See:** A round chamber around a 20-foot-deep pit of bones. Ysolde’s rejects were thrown here before she started using the chasm.
- **Creatures:** One Ghast and two Ghouls (850 XP) at the bottom of the pit. Anyone climbing down is in their reach.
- **Hazard:** The bone slope is difficult terrain, and climbing out takes a DC 12 Strength (Athletics) check.
- **Treasure:** Among the bones is an abbess’s ring of office, an iron ring set with a black pearl (250 gp). Returning it to Mother Agathe (Level 4, area 16) earns her deep trust.

### 8. Brothers’ Long Gallery

- **See:** A double colonnade 120 feet long, lined with the tombs of senior brothers, each with a stone effigy on its lid. Some effigies have been dragged off; some tombs stand empty.
- **Creatures:** A Mummy (a former prior, preserved in honour) and four Skeletons (900 XP, Low). The skeletons fire from behind the columns (use their ranged attacks).
- **Feature:** The western passage leads down to the Reliquary (10) and the Collapsed Stair.

### 9. Choir of the Silent

- **See:** A choir hall lined with tiers of skulls, the order’s cantors, arranged as if singing. When the party enters, they begin to sing: a low, wordless funeral hymn.
- **Haunt:** Each creature that starts its turn in the room makes a DC 13 Wisdom save. On a failure, it is frightened of the skulls until the end of its next turn. Alarise has advantage on this save. Singing the hymn’s response (Alarise knows it, or Performance DC 14) silences the choir for 10 minutes.
- **Creatures:** Three Specters (600 XP) rise out of the tiers if the singing is interrupted violently.
- **Feature:** The iron door to the east leads to the Sepulchre. It is cold to the touch.

### 10. Reliquary

- **See:** An iron-bound vault. The door is locked (thieves’ tools DC 15, or Strength DC 18). Inside are shelves of reliquaries: finger bones in silver, a saint’s skull in a glass bell, and prayer books bound in black leather.
- **Trap:** The third shelf is warded. Removing anything from it without speaking the Matron’s name triggers a necrotic pulse: DC 14 Constitution save or 3d8 necrotic damage, half on a success.
- **Treasure:** 300 gp of silver reliquaries (sacrilege to sell; Alarise will object), a *Spell Scroll of Lesser Restoration*, and a *Potion of Healing*.
- **Raven Trail (the end):** A raven in relief on the north wall. **Its eye is the latch.** Pressing it opens the secret door (Wisdom (Perception) DC 12 if following the trail, DC 20 if not).

### 11. Collapsed Stair

- **See:** A stair down to the crypts, half-buried by a ceiling collapse. A gap at the top lets a Medium creature squeeze through.
- **Hazard:** Squeezing through takes a minute. A loud noise brings more rubble down: DC 12 Dexterity save or 2d6 bludgeoning damage.
- **Raven Trail:** A raven scratched into the rubble-side wall, its beak pointing up toward the Reliquary.

### 12. The Name-Grave

- **See:** A narrow secret passage climbs to a small, cold, perfectly undisturbed chamber. One stone coffin lies here, far too small for a body. The air is still. Breath fogs. Someone is listening.
- **Feature:** **This is where Abbess Halvarde’s soul lingers.** By tradition, an abbess gives up her birth name when she is elected. At death, her heart and her true name are entombed in secret, apart from her body, so that no one can call her back against the Matron’s will. Ysolde raised the body in the Sepulchre, but she never found this room.
- **Inside the coffin:** Her heart in a black glass reliquary, and her **prayer beads**: obsidian beads carved as tiny ravens, cold as snow. If someone takes the beads, a whisper says: *“Who calls?”*
- **The lid:** The inscription is the key to the abbess fight. See the [Coffin Lid handout](#handout-1-the-coffin-lid).

#### Deciphering the Lid

The lid is written in **Old Ravenhand**, the order’s liturgical script.

| Who | What They Learn |
|-----|-----------------|
| **Alarise** (monk of the Matron) | She reads it fluently and **knows the convention: the first letter of each line spells the sleeper’s true name.** She recognizes the last lines as the order’s **Rite of Recall**, a funeral rite for calling a wandering soul back to rest. No check is needed. |
| **Others: reading the script** | Intelligence (Religion) DC 15 or Intelligence (History) DC 17, or *comprehend languages*. |
| **Others: seeing the acrostic** | Intelligence (Investigation) DC 16, or DC 12 once someone says “it’s a hidden name”. |
| **Others: knowing the rite** | Intelligence (Religion) DC 15 once it has been read. |

**The true name is MAREN.**

### 13. Sepulchre of the Abbesses

- **See:** A great round tomb ringed with columns. Between them stand the sealed sarcophagi of forty abbesses, their lids carved with folded wings. At the centre, one sarcophagus lies open and empty. Before the stair up stands a tall figure in a cracked white death mask, leaning on a raven-headed crook. A bronze bell hangs at her belt.
- **Creature:** **The Hollow Abbess** ([stat block](../bestiary/hollow-abbess-bestiary.md)), CR 8 (3,900 XP), with two Skeletons already beside her (4,000 XP total). This is between Moderate and High for four level 5 PCs, but only just above Low for the party’s real strength. It is meant to break their momentum.
- **Combat outs:**
	- She never leaves the Sepulchre, so retreating always works.
	- She stops attacking anyone who backs out of the room.
	- If she drops a PC, she straightens their limbs and folds their hands, then turns to the next target. That is chilling, and it gives the others a chance to drag the PC out.
- **The Rite of Recall (the circumvention):** One creature performs the rite as an action, within 30 feet of her. The result depends on what they have:

| What the Party Has | Result |
|--------------------|--------|
| The rite + the true name + the prayer beads | She stops instantly. The fight is over. |
| The rite + the true name, no beads | She makes a DC 15 Wisdom save, without Legendary Resistance. On a failure, she is recalled. On a success, she is stunned until the end of her next turn, and the rite can be tried again. |
| The rite, no name | She is stunned until the end of her next turn. This works only once. |

- **Who can perform it:** Alarise needs no check. Anyone else who has learned the rite makes a DC 13 Intelligence (Religion) check as part of the action.
- **Best case:** If the party performs the rite as they enter, there is no fight at all.

**The words** (from the lid, spoken to her):

> *“Sister, the night is long, but the Matron’s wings are wide. By wing, by thread, by winter’s end, **Maren**, come home.”*

Maren: 0/145
[x] [x] [0]   -- Legendary Actions


**When she is recalled:**

- The mask cracks and falls away, and the face beneath is a calm old woman’s. Her voice is dry as paper: *“Child of the Raven. You remembered me.”*
- **She knows** what the husk saw:
	- *“She keeps the stolen ones in glass, in Agathe’s room, past the chapel walk.”*
	- *“She puts the living between herself and harm. Take them from her and she is only a woman.”*
	- *“The well is empty. The Matron has not come for us in two years. Do not let that woman fill it.”*
- **Boon, the Blessing of the Folded Wing:** Until their next long rest, each PC can, once, choose to drop to 1 HP instead of 0. She asks Alarise to *“close the doors”* behind them, then lies down in her sarcophagus.
- **XP:** Award full XP for the abbess either way.

**The stair up** climbs 40 feet to the Undercroft Landing (Level 3, area 1).

---

## Level 3: The Undercroft

![Level 3 preview](../maps/raven-monastery/level-3-basement.png)

Small, dry, and quiet. **This level is for recovery and tone.** The party can take a short rest safely in the Quiet Shrine (6). Everything here hints at what waits above: ordinary monastic life, interrupted and twisted.

**Hollowed Servants.** Twice a day, at dawn and dusk, two **hollowed monks** come down from the kitchen with ghast escorts who wait at the barred door, to fetch supplies. A hollowed monk is a living person whose soul is in one of Ysolde’s jars. They walk and work, but their eyes are like glass and they don’t speak. They use the Commoner stat block and never fight. **If someone speaks a hollowed monk’s name, they stop, and a single tear runs down their face.**

### 1. Undercroft Landing

- **See:** A plain stone landing. The heavy door to the catacomb stair has its bar lifted and set aside; Ysolde goes up and down freely.
- **Feature:** Barring the door behind the party (if the abbess still stands, or the dead follow) makes this level safe.

### 2. Storeroom

- **See:** Sacks of grain, barrels of salt fish, hanging herbs, and lamp oil. It is well stocked; the dead don’t eat.
- **Supplies:** Rations for a week, 4 flasks of lamp oil, 50 feet of rope, 2 healer’s kits, and blankets.
- **Treasure:** A crate stencilled with the raven seal holds **4 flasks of holy water**, the order’s own blessing. Behind the grain sacks (Investigation DC 12) is a novice’s stash: **2 *Potions of Healing***.

### 3. Cistern

- **See:** A vaulted cistern around a square pool of clear spring water. It is cold, clean, and safe to drink.
- **Feature:** Bathing grave filth off in the cistern ends any lingering poisoned condition from the catacombs.

### 4. Root and Wine Cellar

- **See:** Racks of wine, bins of turnips and onions, and cured hams hanging from the beams.
- **Creature:** A single **Ghoul** (200 XP), gnawing on a ham and annoyed at the interruption. This is the level’s only fight, and it’s a little funny.
- **Treasure:** Three bottles of the order’s black-cherry wine (25 gp each). It’s good.

### 5. Chandlery

- **See:** Vats, moulds, and drying racks for candles. The ordinary beeswax tapers have been pushed aside to make room for **black candles**: hundreds of them, greasy and grey, made from rendered tallow you would rather not identify.
- **Feature:** These candles fuel Ysolde’s circles and her *animate dead*. **If the party destroys them** (fire takes 1 minute; they burn with a stench), Ysolde has no reinforcements in the final fight: remove the “Reinforcements” line from the set pieces in area 17.
- **Clue:** A ledger in Ysolde’s tidy hand: *“Circle candles: 13 per circle. Shrine circle burning. Well circle: 108 required. Keystone acquired.”*

### 6. Quiet Shrine

- **See:** A tiny chapel, untouched, with a plain raven carving, two pillars, and a dish of old ashes. A wax seal on the door is unbroken.
- **Feature:** **Consecrated ground.** Undead won’t enter, so a short rest here is safe.
- **For Alarise:** When she enters, a single candle on the altar lights itself. If she prays, she gets the faintest sense of the Matron: far away, like someone in another room. She gains Heroic Inspiration.

### 7. Penitents’ Cells

- **See:** Three tiny cells for monks doing penance, each with a cot and a kneeling stone.
- **NPC: Novice Megyn Pell** (Commoner), a 15-year-old novice, starving and terrified, hiding under a cot. They ran when Ysolde came and have been living on stolen turnips.
- **What Pell knows (if calmed: Persuasion DC 10, or food):**
	- *“Her name is Ysolde. She came about a month ago, alone, and the dead got up when she sang.”*
	- *“Mother Agathe and the others are locked in the main cloister. Some of them went quiet after she ‘took them into the glass’. They work in the kitchen now.”*
	- *“Prior Ansel died years ago. Now he walks around giving orders for her.”*
	- *“The bad things unbar the kitchen door at dawn and dusk to send the quiet ones down here.”*
	- *“Nobody goes into the old wing. It’s haunted. Don’t ring the bell in the old tower. Mother always said never to ring it.”*
	- *“Last week she came back with a new jar. It glowed gold, like sunrise.”* This is Shin.
- **Pell’s request:** Pell asks to be taken to Mother Agathe. Bringing Pell along makes the monks trust the party at once. Leaving Pell here keeps Pell safe.

### 8. Servants’ Stair

- **See:** A narrow stair climbing to the main floor. The door at the top is swollen and stuck: Strength DC 10, which is quiet; on a failure by 5 or more, the door bangs open loudly.
- **Feature:** The stair opens into the **deserted wing**, at the Servants’ Stairhead (Level 4, area 1).

---

## Level 4: The Monastery of the Folded Wings

![Level 4 preview](../maps/raven-monastery/level-4-monastery.png)

The monastery is enormous: built for four hundred, home to fourteen. The **deserted wing** (areas 1–13) has been empty for decades or centuries and is haunted by incorporeal undead. The **used wing** (areas 14–19) is built into the cliff face along the south edge of the map. Its tall windows look out over the river valley, so anyone approaching from outside is seen. Ysolde holds the used wing.

**Getting from the deserted wing to the used wing:**

- **The barred door (14):** It is barred from the kitchen side. Forcing it takes Strength (Athletics) DC 15 and is noisy (+1 Alert). Alternatively, wait for the dawn or dusk supply run, when the ghasts open it.
- **The bricked-up arch (10 → 16):** It is hidden in the Chapter House. The monks know about it; otherwise finding it takes Intelligence (Investigation) DC 15. It opens straight into the monks’ cloister.
- **Outside:** Through the Gatehouse crack (13) and along the cliff. The party is seen (+2 Alert).

### The Deserted Wing

#### 1. Servants’ Stairhead

- **See:** A dusty landing. The only footprints are small and bare: Pell’s, from weeks ago.

#### 2. Old Cloister

- **See:** A great square walk of arches around a dead garden: brittle hedges, a dry fountain, and a raven statue with its head missing. Leaves have drifted knee-deep in the corners.
- **Creature:** A lone Specter (200 XP) drifts around the walk, a monk still walking his rounds after death. He attacks only if someone touches the fountain.
- **Minor interest:** The raven statue’s missing head is in the Old Dormitory (4). Replacing it makes the fountain run clear for one minute. A creature that drinks sees a vision of the cloister full of living monks, centuries ago, and gains 1d8 temporary HP.

#### 3. Mortuary

- **See:** Washing slabs, shroud racks, and shelves of funerary oils turned to amber. A tall shape in a leather apron stands at the far slab, endlessly washing a body that isn’t there.
- **Creatures:** **Brother Vey, the Last Mortician** (a Wraith) and one Specter (2,000 XP, Low). Vey speaks: *“Lie down. You are late. Everyone is late.”* He takes living visitors for corpses that won’t keep still.
- **Treasure:** Brother Vey’s mace, *“the Quietus”*, a ***Mace of Disruption***. It suits Alarise or Helga.

#### 4. Old Dormitory

- **See:** A long hall of monks’ cells, the “cloisters” where the brothers and sisters once slept, empty for eighty years. Cots stand stripped, and there are tally marks on the walls.
- **Clues:**
	- Children’s ravens are carved into the bed frames; this hall once housed orphans the order took in.
	- A plague-year notice is nailed to the door: *“By order of Abbess Halvarde, the east wing is closed. The sick will be tended by the Abbess and those who volunteer. Pray for us.”*
- **Treasure:** A footlocker (locked, DC 12) holds ***Boots of the Winterlands*** and the **raven statue’s head** for the fountain in area 2.

#### 5. Abandoned Infirmary

- **See:** Rows of beds, each holding a shrouded shape. Herb jars and bone saws lie under a blanket of dust. A wooden screen is painted with the Matron gathering souls under her wings.
- **History:** This is where the plague ended eighty years ago. Abbess Halvarde shut herself in here with the dying and was the last to die. *She was the woman who closed the doors.* This is why she is honoured, and it gives her recall more weight.
- **Creatures:** Two Specters (400 XP), patients who never left. They rise if anyone disturbs a shroud.
- **Treasure:**
	- The infirmarian’s skeleton, slumped at the desk, wears a ***Periapt of Wound Closure***.
	- **2 *Potions of Healing*** sit in a locked cabinet (DC 12).
	- The infirmary ledger notes *“Sister Maren, infirmarian”* before Halvarde’s election, a second clue to the true name. Use it if the party missed the Name-Grave but plans to go back down.

#### 6. Well of Souls

- **See:** A great round chamber ringed with pillars, around a circular shaft in the floor that seems to have no bottom. Ravens are carved on every surface, all facing the well. **It is utterly silent and empty.** Dust lies undisturbed on the rim.
- **Lore:** Here the order once performed the rite that sent the souls of the dead on to the Matron. The well “drew” souls down like a slow breath. **It stopped two years ago** (the Apogee Solstice). The monks have prayed over it since, and nothing comes.
- **For Alarise:** She feels the absence here like a missing tooth. Insight or Religion DC 12: this is not desecration; the god on the other end is gone. This connects directly to her quest to restore the Matron.
- **Ysolde’s preparation:** Chalk lines for a 108-candle circle have been marked around the rim but not yet lit. Scuffing them out (1 minute) sets her plan back by weeks.
- **Restoring souls here:** See [Soul Jars](#soul-jars).

#### 7. Library

- **See:** Tall stacks and reading desks, and a fallen ladder. Books are bound in black and silver. The air is thick and dry, and the shadows between the shelves are too deep.
- **Creatures:** Three Shadows (300 XP) in the stacks. They target whoever carries the light.
- **Clues:**
	- *The Chronicle of the Folded Wings* records the founding of the order in the Age of Arcanum by survivors who “would not let the dead wander”. The order kept the Well and watched the sky for “the Red Moon’s nearing”.
	- *The Calendar of the Red Moon* records Ruidus’s closest approaches over thousands of years, with notes in a cramped hand. The last entry predicts 843 PD.
- **Treasure:** A ***Pearl of Power*** set in an orrery-shaped bookend. It is ideal for Ada or Lucien.

#### 8. Observatory Tower

- **See:** A round tower climbing to a domed roof with a slit open to the sky. Brass star charts line the walls. A great telescope stands in the centre with its lens housing empty. A translucent figure in an astronomer’s robes peers through it at nothing.
- **NPC: Brother Halcyon Mereth** (Ghost), the order’s astral astronomer, dead for three hundred years. He is polite, distracted, and delighted to have visitors who are alive and not Ysolde. He is non-hostile unless attacked, and he possesses only in self-defence.
- **What he knows about the Apogee Solstice:**
	- *“The Red Moon came nearest in 843, as my calendar foretold. I watched it from this tower; I have nothing but time. It opened like an eye.”*
	- *“Something came out, something old, and the gods themselves came down to meet it. The mountains shook for days. Whole slopes came down.”* This is a moment for Helga, whose father died in an avalanche during the Solstice.
	- *“Afterwards the Matron’s threads went slack. I felt her hand slip. She is not dead, mind you. Absent. Elsewhere. Like a weaver who has left the loom.”*
- **The rune scroll, the Star-Key of Avaliir:** A long scroll of star-runes that fixes the position of the Necropolis of Avaliir against the night sky. Read beneath the right stars, it shows where the shifting ruins will be. It is also **one of the keys to the Matron’s laboratory**. Ysolde has demanded it twice; Halcyon hid it and laughed at her.
- **Persuading him (any one of these):**
	1. **Bring him his lens.** The “Eye of Night” is in the Scriptorium (9). He wants to finish his last observation; set the lens and he gives the scroll gladly.
	2. **Persuasion DC 15.** Alarise has advantage if she tells him about the Matron’s appearance to her.
	3. **Promise to stop Ysolde’s ritual.** He gives the scroll as payment in advance.
- **Treasure:** The ***Star-Key of Avaliir*** (a rune scroll; a quest item).

#### 9. Scriptorium

- **See:** Writing desks under high windows, dried inkpots, and half-copied texts. One desk has been used recently. It is covered in Ysolde’s papers.
- **Clues (Ysolde’s notes):** These are her research into Avaliir and the Matron’s laboratory: *“The Raven’s workshop lies in the Teeth, but the Teeth will not hold still. The dead astronomer has the Star-Key. He will not deal. Find another way, or make him.”* This confirms she is Alarise’s rival.
- **Treasure:**
	- ***The Eye of Night***, the telescope lens, wrapped in velvet under the precentor’s desk (Investigation DC 13). Ysolde took it to pressure Halcyon.
	- A ***Spell Scroll of Protection from Evil and Good***.

#### 10. Chapter House

- **See:** A round council room with a ring of carved stone seats. Portraits of the abbesses hang on the walls, centuries of stern women in black and silver.
- **Clues:**
	- **Abbess Halvarde’s portrait** shows a kind, tired face and a bronze bell at her belt, the same bell the husk carries.
	- **One portrait has been cut out of its frame.** If you use Ysolde’s optional backstory, the small brass plate beneath reads *“Novice Ysolde, expelled,”* scratched in by another hand.
- **Secret:** A **bricked-up arch** in the south wall leads straight into the Main Cloister (16), where the monks are held. Finding it takes Intelligence (Investigation) DC 15, or the monks can describe it. Opening it quietly takes 10 minutes; opening it fast takes Strength DC 14 and adds +1 Alert.

#### 11. Ruined Bell Tower

- **See:** A square tower, open to the sky. A huge bronze bell hangs over a floor that has partly fallen in.
- **Hazard:** Crossing the broken floor takes a DC 12 Dexterity (Acrobatics) check. On a failure, the creature knocks the bell rope and **the bell tolls (+3 Alert)**; on a failure by 5 or more, it also falls 20 feet to the rubble below (2d6 bludgeoning damage).
- **Tactical option:** Ringing the bell on purpose draws Ysolde’s undead toward the deserted wing. That clears the used wing for a while, but Ysolde reaches **Ready** at once.

#### 12. Pilgrims’ Hall

- **See:** A great hall where visiting pilgrims once slept, filled with mouldering pallets, offering boxes, and pilgrim badges nailed to the pillars by the hundred.
- **Creatures:** A Specter (poltergeist variant: it is invisible and hurls furniture, +4 to hit, 2d6 bludgeoning damage, 30 ft.) and two Shadows (400 XP).
- **Treasure:** The offering boxes hold 180 gp in old coins, a ***Potion of Greater Healing***, and a **Feather of the Last Flight**.
	- **Feather of the Last Flight** (homebrew, uncommon, consumable): when a creature within 30 feet of you would drop to 0 HP, you can use your reaction to crumble the feather, and that creature drops to 1 HP instead.

#### 13. Collapsed Gatehouse

- **See:** The monastery’s ancient main entrance, buried by an avalanche centuries ago. The 843 tremors widened a crack through the rubble, and cold daylight leaks in.
- **Feature:** A climber (Strength (Athletics) DC 15) can squeeze out onto the cliff. From there they can see the whole valley, and the used wing’s windows can see them (+2 Alert). This is an emergency exit, or a way to scout the used wing’s windows from outside.

### The Used Wing

Monks are at work here under guard. The tall south windows look over the valley. **Group Stealth (DC 13, or DC 15 in daylight) applies in every room;** each failure adds +1 Alert.

#### 14. Kitchen

- **See:** A great hearth and copper pots. A barred door in the north wall leads to the deserted wing. Three hollowed monks stir gruel in silence.
- **Creature:** A Ghast warden (450 XP). It sends the hollowed monks down to the undercroft at dawn and dusk.
- **Feature:** The bar on the north door can be lifted from this side without a check.

#### 15. Refectory

- **See:** A long dining hall with a wall of tall windows over the valley. The monks are marched in to eat twice a day, at dawn and dusk.
- **Creatures (at mealtimes):** **Prior Ansel** (a Wight) and four Zombies (900 XP), standing guard over twelve monks eating in silence. At other times the hall is empty.
- **Feature:** Prior Ansel was the order’s prior in life. If Mother Agathe or Alarise commands him by his old vows (Intimidation or Religion DC 16), he hesitates for one round.

#### 16. Main Cloister

- **See:** The living monks’ cloister: a covered walk of arches around a small herb garden, with cells off it. The monks are confined here under a portcullis.
- **Creatures:** Two Ghouls (400 XP) guard the portcullis on the refectory side.
- **NPCs:** **Mother Agathe Ravel** (Priest stat block, but her spells are suppressed while her monks are hostages) and **twelve monks and nuns** (Commoners). Five of them are **hollowed**; their souls are in jars.
- **What Mother Agathe knows:** She is steady, grim, and furious. She can tell the party:
	- The layout of the used wing.
	- The meal and supply schedule.
	- That the chapel walk (the Colonnade) leads to her office, *“where she keeps the jars”*.
	- The bricked-up arch, if the party didn’t come through it.
	- **Her one request:** *“Don’t fight her near the glass. If it breaks, they die.”*
- **Feature:** Every monk here is under Ysolde’s *mass suggestion* (from the 3–5 Alert stage onward, or if she has been warned). If summoned, they walk calmly to her side. They are not hostile to the party; they simply stand where she wants them.

#### 17. Main Chapel

- **See:** A soaring nave with two rows of columns and a vast window behind the altar, framing the valley hundreds of feet below. The altar to the Matron has been draped in black, and Ysolde’s candles burn on it.
- **Final fight here (if the Alert Clock is at 3 or higher):**

| Combatants | XP |
|------------|----|
| Ysolde (CR 10) | 5,900 |
| Prior Ansel, if he’s still standing (Wight) | 700 |
| Two Ghasts | 900 |
| **Total** | **7,500 (between Moderate and High for six level 6 characters)** |
| **Reinforcements:** 1d4 Zombies on initiative count 20 each round, unless the black candles in the Chandlery (Level 3, area 5) were destroyed | 50 each |
| **Shields:** Six charmed monks around Ysolde (see Living Shield) | — |

- **Battlefield:**
	- Pews give half cover.
	- The great window can be shattered (AC 13, 10 HP). A creature shoved through it falls several hundred feet unless it catches the frame (DC 15 Dexterity save).
	- Ysolde uses *web* across the aisle and *hold person* on Helga.
- **Pacing:**
	- Start with Ysolde, Prior Ansel, and the monks in view. The ghasts come in from the Colonnade at the start of round 2.
	- If the party is cruising, bring the ghasts in during round 1. If they’re struggling, stop the zombies.
- **Ysolde’s opening line:** *“Please don’t make this ugly. They’re good people. Sit, and let’s talk about your friend.”*

#### 18. The Colonnade

- **See:** A narrow covered walkway 100 feet long running from the chapel to the Mother Superior’s office. It is **open on the south side to a sheer drop** to the river valley several hundred feet below, with nothing but a knee-high balustrade between the columns. The wind is constant.
- **Hazard:**
	- A creature knocked prone or shoved toward the open side must make a DC 13 Dexterity save or go over. It can catch the balustrade (DC 15 Strength (Athletics) to climb back up, or an ally’s help).
	- Strong gusts impose disadvantage on ranged attacks along the walk.
- **Visibility:** Anyone here can be seen from the valley, and from the chapel’s great window.

#### 19. Mother Superior’s Office

- **See:** A book-lined study with a desk under a window over the valley. Mother Agathe’s things have been swept aside for Ysolde’s. **The whole east wall is shelving holding twenty-one soul jars:** glass vessels stoppered with black wax, each glowing faintly from within.
- **Ysolde’s plans:** Her journal and ritual diagrams are on the desk. See the [Ysolde's Journal handout](#handout-2-ysoldes-journal).
- **Final fight here (if she’s caught at Alert 0–2, or retreats here):** Ysolde and two Ghouls (6,300 XP, Moderate), plus the jars.
- **The jars in combat:**
	- Once Ysolde is below half HP, or whenever she feels cornered, she uses her bonus action for **Shatter Jar**, and says whose soul it was: *“That was Brother Tomas. Shall we keep going?”*
	- A PC adjacent to a jar can use their reaction to snatch or cover it; Ysolde must then target a different jar.
	- **Shin’s jar is in her satchel**, not on the shelf, so she can keep her leverage.
- **Her bargain:** At 45 HP or less, she offers Shin’s jar for safe passage. Whether the party accepts is the moral question of the dungeon. She’ll keep her word, because she wants to live.

---

## Soul Jars

There are **twenty-one jars on the shelf** in area 19, plus **Shin’s jar** in Ysolde’s satchel:

- **Five** belong to the hollowed monks.
- **Nine** belong to travellers and villagers from the valley; their bodies are kept in a trance in the monks’ cells.
- **Seven** hold lingering souls of the long dead, gathered from the catacombs. They have no bodies to return to.

**Shin’s jar** is warm to the touch. Its light is the gold of sunrise, and it smells faintly of road dust and wildflowers: Avandra’s mark.

**How the jars work:**

- **Shattered or uncorked away from its body:** The soul is released and wanders free. If its owner is alive, the owner dies. *Revivify* won’t work, because the soul has nowhere to go. More powerful magic might, which could become a quest of its own.
- **Uncorked within 30 feet of its owner’s body:** The soul returns, and the owner wakes after 1 minute. This is how Shin is saved: **carry her jar to her body intact.**
- **At the Well of Souls (area 6):** Alarise (or someone who succeeds on an Intelligence (Religion) DC 15 check) can lead a 10-minute rite there. It returns every jarred soul to its body anywhere on the monastery grounds.
	- **The seven bodiless souls** fall gently into the Well. For the first time in two years, something goes down. Alarise feels it: the Matron isn’t there to receive them, but **the way still works.** This is a powerful moment for her quest.

---

## Treasure Summary

| Item | Where | Notes |
|------|-------|-------|
| *Potion of Healing* ×6 | L1-3, L2-10, L3-2 (×2), L4-5 (×2) | Healing to make up for having no cleric |
| *Potion of Greater Healing* | L4-12 | |
| 4 flasks of holy water | L3-2 | Weapons against the undead |
| *Spell Scroll of Lesser Restoration* | L2-10 | |
| *Spell Scroll of Protection from Evil and Good* | L4-9 | |
| *Mace of Disruption* (“the Quietus”) | L4-3 | Rare; the dungeon’s major item |
| *Periapt of Wound Closure* | L4-5 | Uncommon |
| *Pearl of Power* | L4-7 | Uncommon; for Ada or Lucien |
| *Boots of the Winterlands* | L4-4 | Uncommon; mountain monastery |
| Feather of the Last Flight | L4-12 | Homebrew consumable |
| Blessing of the Folded Wing | L2-13 | Only if the abbess is recalled |
| **Star-Key of Avaliir** (rune scroll) | L4-8 | Quest item for the Matron’s laboratory |
| Coins and valuables (~950 gp total) | Various | Moonstones 150, abbess’s ring 250, wine 75, offerings 180, reliquaries 300 |

---

## Handouts

### Handout 1: The Coffin Lid

*Carved in Old Ravenhand on the lid of a small stone coffin. Give the players this text once they have read the script. Bold the first letters only once someone spots the acrostic.*

> HERE THE WINGS ARE FOLDED.
>
> **M**ark well: the Matron keeps no soul she has not claimed.
> **A**ll who wander, wander home beneath her wing.
> **R**aise not the sleeper. Call her, and she will come.
> **E**very thread is cut in its season, and every season ends.
> **N**ame me at the threshold, and I shall rest.
>
> *Sister, the night is long, but the Matron’s wings are wide.*
> *By wing, by thread, by winter’s end, come home.*

### Handout 2: Ysolde’s Journal

*Excerpts, in a neat scholar’s hand.*

> **Day 3.** The well is dead, exactly as I thought. The monks pray over it like children over a cold hearth. Since the Solstice, nothing has gone down. The dead of this valley are simply *lingering*. No one is coming for them. Someone has to.
>
> **Day 11.** The old abbess makes a superb door-warden, but I can’t find her name. Wherever they hid it, they hid it well. It doesn’t matter; she obeys.
>
> **Day 19.** The keystone is acquired: a cleric of the Changebringer, glowing with her goddess’s favour. I’m sorry about the friends. They’ll come, of course. Let them climb.
>
> **Day 20.** 108 candles for the Well. With the keystone set, the well will breathe *in* again, and every lost soul for fifty miles will come to me rather than to nothing. Is that cruelty? I’d call it housekeeping.
>
> **Day 24.** The astronomer still refuses. Without the Star-Key I can’t find the Raven’s workshop in the Teeth. Once the well is full I won’t need his permission.

---

## Quick Reference: Combat Outs

- **Kobolds:** They flee into the Wormways. Never a fight to the death.
- **Catacomb fights:** The dead don’t pursue past consecrated ground (Level 3, area 6) or beyond a slammed and barred door.
- **The Hollow Abbess:** She is bound to the Sepulchre, so retreating always works. The Rite of Recall ends the fight.
- **Deserted wing:** The specters and the wraith are tied to their rooms and don’t leave them.
- **Ysolde:** She bargains at 45 HP or less. *Mass suggestion* doesn’t need concentration, so breaking her focus won’t free the monks. *Dispel magic* on a monk (DC 16 ability check) does: that monk wakes and runs. If she loses all her shields, she may surrender.
- **If things go badly:** Mother Agathe, freed, can cast *sanctuary* on a downed PC once her monks are safe.
