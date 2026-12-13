---
title: Ysolde Marrow, the Soul-Binder V2 (Bestiary)
date created: Sunday, December 13th 2026, 12:40:00 pm
date modified: Sunday, December 13th 2026, 12:40:00 pm
aliases: [necromancer-v2-statblock, ysolde-lich-statblock, ysolde-v2-statblock]
tags: [dm-only, raven-monastery, statblock, undead, villain]
references: ["[Ysolde Marrow V1](necromancer-bestiary.md)", "[Lich](lich-bestiary.md)", "[Raven Monastery Dungeon](../encounters/raven-monastery.md)"]
name: Ysolde Marrow, the Soul-Binder (Lich)
statblock: inline
---

# Ysolde Marrow, the Soul-Binder V2 (Bestiary)

*Ysolde after lichdom: the [2024 Lich](lich-bestiary.md) combined with her [original CR 6 stat block](necromancer-bestiary.md). See the [Raven Monastery dungeon key](../encounters/raven-monastery.md#soul-jars) for the soul-jar rules.*

```statblock
player: false
columns: 2
source: Exandria
bestiary: true

name: "Ysolde Marrow, the Soul-Binder (Lich)"
size: Medium
type: undead
subtype: wizard
alignment: neutral evil
ac: 20
hp: 315
hit_dice: 42d8 + 126
speed: "30 ft."
stats: [11, 16, 16, 21, 14, 16]
saves:
  - dexterity: +10
  - constitution: +10
  - intelligence: +12
  - wisdom: +9
skillsaves:
  - arcana: +19
  - deception: +10
  - history: +12
  - insight: +9
  - perception: +9
  - religion: +12
damage_resistances: "cold, lightning"
damage_immunities: "necrotic, poison"
condition_immunities: "charmed, exhaustion, frightened, paralyzed, poisoned"
senses: "truesight 120 ft., passive Perception 19"
languages: "All"
cr: 21
spells:
  - "Ysolde casts one of the following spells, using Intelligence as the spellcasting ability (spell save DC 20, +12 to hit with spell attacks). (C) marks concentration; † marks a spell from Xanathar's Guide to Everything."
  - At will: bane (C), chill touch, command, detect magic, detect thoughts (C), dispel magic, false life, fireball (level 5 version), gentle repose, invisibility (C), lightning bolt (level 5 version), mage hand, minor illusion, misty step, prestidigitation, ray of sickness, speak with dead, toll the dead, web (C)
  - 2/day each: animate dead, bestow curse (C), blight, circle of death, create undead, danse macabre† (C), dimension door, enervation† (C), fear (C), hold person (C), magic jar, mass suggestion, negative energy flood†, plane shift, soul cage† (takes her reaction), suggestion (C), summon undead (C), vampiric touch (C)
traits:
  - name: "Initiative and Gear"
    desc: "Initiative +17 (27). Component pouch, satchel of soul jars."
  - name: "Legendary Resistance (4/Day, or 5/Day in Lair)"
    desc: "If Ysolde fails a saving throw, she can choose to succeed instead."
  - name: "Spirit Jar"
    desc: "If destroyed, Ysolde reforms in 1d10 days if she has a spirit jar, reviving with all her Hit Points. The new body appears in an unoccupied space within her lair."
  - name: "Soul-Sight"
    desc: "Ysolde knows the direction and distance of every soul jar she has made within 1 mile of her, including her own spirit jar."
  - name: "Bound Retinue"
    desc: "While an Undead she controls is within 30 feet of her, Ysolde has Advantage on Constitution saving throws to maintain Concentration."
actions:
  - name: Multiattack
    desc: "Ysolde makes three attacks, using Eldritch Burst, Grave Lash, or Paralyzing Touch in any combination. She can replace two of these attacks with a casting of one of her spells that has a casting time of an action."
  - name: "Eldritch Burst"
    desc: "*Melee or Ranged Attack Roll:* +12, reach 5 ft. or range 120 ft. *Hit:* 31 (4d12 + 5) Force damage."
  - name: "Grave Lash"
    desc: "*Melee or Ranged Attack Roll:* +12, reach 5 ft. or range 60 ft. *Hit:* 23 (4d8 + 5) Necrotic damage, and the target can't regain Hit Points until the start of Ysolde's next turn."
  - name: "Paralyzing Touch"
    desc: "*Melee Attack Roll:* +12, reach 5 ft. *Hit:* 15 (3d6 + 5) Cold damage, and the target has the Paralyzed condition until the start of Ysolde's next turn."
bonus_actions:
  - name: "Puppeteer"
    desc: "Up to two Undead that Ysolde controls within 60 feet of her and that can hear her use their reactions to move up to half their speed and make one attack."
  - name: "Shatter Jar (Office Only)"
    desc: "Ysolde breaks one soul jar within 30 feet of her (see the soul-jar rules in the dungeon key). The soul is released, and its owner dies."
reactions:
  - name: "Living Shield"
    desc: "When a creature Ysolde can see hits her with an attack, she chooses a creature within 5 feet of her that is charmed by her or is an Undead she controls. That creature becomes the target of the attack instead. If it's a charmed monk (Commoner), assume the hit kills them."
  - name: "Protective Magic"
    desc: "Ysolde casts Counterspell or Shield in response to the spell's trigger, using the same spellcasting ability as her other spells."
legendary_description: "Legendary Action Uses: 3 (4 in Lair). Immediately after another creature's turn, Ysolde can expend a use to take one of the following actions. She regains all expended uses at the start of each of her turns."
legendary_actions:
  - name: "Deathly Teleport"
    desc: "Ysolde teleports up to 60 feet to an unoccupied space she can see, and each creature within 10 feet of the space she left takes 11 (2d10) Necrotic damage."
  - name: "Disrupt Life"
    desc: "*Constitution Saving Throw:* DC 20, each creature that isn't an Undead in a 20-foot Emanation originating from Ysolde. *Failure:* 31 (9d6) Necrotic damage. *Success:* Half damage. *Failure or Success:* Ysolde can't take this action again until the start of her next turn."
  - name: "Frightening Gaze"
    desc: "Ysolde casts Fear, using the same spellcasting ability as her other spells and without expending a daily use. She can't take this action again until the start of her next turn."

disposition: [2/6,2/6,2/6]
description: "Ysolde still wears the scholar's travelling coat over a nun's black habit, but the woman inside has withered to parchment skin and fine bone. The ink stains on her fingers have sunk in like tattoos, and bone needles hold what is left of her dark hair. Pale light burns in her eyes, the same light that glows in the jars in her satchel. Her voice hasn't changed at all: soft, reasonable, and patient."
roleplaying: "Ysolde has proved her own argument: the Matron did not come for her either. She still calls the jars a mercy, and now speaks of keeping souls as an office she holds. She is polite, and treats the party as intelligent people who will come round in time, which she has plenty of. She still cannot stand being ignored, and she never fights fair. She no longer fears dying, but she is terrified of losing her spirit jar, and that is the only thing that makes her bargain in earnest."
tactics: "Ysolde never stands alone. She casts mass suggestion and raises her dead in advance, then keeps two or three charmed creatures or Undead within 5 feet for Living Shield. On most turns she casts one spell and makes one Grave Lash against whoever most needs healing, then uses Puppeteer. She holds only one concentration spell at a time: danse macabre if there are corpses, hold person or web if there aren't. Living Shield, Protective Magic, and soul cage compete for her single reaction, so she saves it for spells that would break her control. Disrupt Life doesn't harm her Undead, but it kills charmed commoners, so she uses it only once they have stopped being useful. Below half HP in her office, she starts using Shatter Jar as leverage. If the fight is lost, she leaves by Dimension Door or Plane Shift, or lets the body fall."
```

## DM Notes

- **XP:** 33,000, or 41,000 in her lair (CR 21, PB +7), before counting her retinue. The CR is the lich's and hasn't been recalculated. Casting a spell *and* attacking on the same turn makes her hit harder than a standard lich.
- **Don't swap her into the Raven Monastery fight as written.** That encounter is built around the CR 6 version and a level 5 party. V2 suits a later return, or an appearance the party is meant to survive rather than win.
- **The monks are still the puzzle.** Her *mass suggestion* doesn't need concentration, so breaking her focus won't free them. *Dispel magic* (DC 16) does, and so does pulling a monk out of her 5-foot reach, for the purposes of Living Shield.
- **Slow spells:** *animate dead*, *create undead*, and *magic jar* take a minute or longer to cast. Treat them as preparation, not combat options.
- **Her spirit jar (optional):** It looks exactly like the others, hidden among the jars of the innocent. Smashing them all would destroy it, and would also kill every living person whose soul is on the shelf.

### What Changed From the Parent Stat Blocks

| Source | Change |
| --- | --- |
| Lich | Removed the 1/day spells: *chain lightning*, *finger of death*, *power word kill*, *scrying* |
| Ysolde | *Animate dead*, *fear*, and *mass suggestion* moved from 1/day to 2/day |
| Ysolde | *Command*, *misty step*, and *web* moved from 2/day to at will |
| Ysolde | *Counterspell* is now part of Protective Magic; *mage armor* removed (useless at AC 20) |
| Ysolde | Grave Lash scaled from +7, 11 damage to +12, 23 damage |

---

*Includes material adapted from the System Reference Document 5.2 by Wizards of the Coast LLC, available at <https://www.dndbeyond.com/srd>, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode).*
