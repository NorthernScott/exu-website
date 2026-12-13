---
title: Lich (Bestiary)
date created: Sunday, December 13th 2026, 12:26:00 pm
date modified: Sunday, December 13th 2026, 12:26:00 pm
aliases: [lich-statblock]
tags: [dm-only, statblock, undead, villain]
references: ["[Lich (D&D Beyond)](https://www.dndbeyond.com/monsters/5195106-lich)"]
name: Lich (2024)
statblock: inline
---

# Lich (Bestiary)

*The standard 2024 (5.5e) lich. See [D&D Beyond](https://www.dndbeyond.com/monsters/5195106-lich) or the 2024 Monster Manual, p. 196.*

```statblock
player: false
columns: 2
source: "SRD 5.2"
bestiary: true

name: "Lich (2024)"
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
  - history: +12
  - insight: +9
  - perception: +9
damage_resistances: "cold, lightning"
damage_immunities: "necrotic, poison"
condition_immunities: "charmed, exhaustion, frightened, paralyzed, poisoned"
senses: "truesight 120 ft., passive Perception 19"
languages: "All"
cr: 21
spells:
  - "The lich casts one of the following spells as an action, using Intelligence as the spellcasting ability (spell save DC 20):"
  - At will: detect magic, detect thoughts, dispel magic, fireball (level 5 version), invisibility, lightning bolt (level 5 version), mage hand, prestidigitation
  - 2/day each: animate dead, dimension door, plane shift
  - 1/day each: chain lightning, finger of death, power word kill, scrying
traits:
  - name: "Initiative and Gear"
    desc: "Initiative +17 (27). Component pouch."
  - name: "Legendary Resistance (4/Day, or 5/Day in Lair)"
    desc: "If the lich fails a saving throw, it can choose to succeed instead."
  - name: "Spirit Jar"
    desc: "If destroyed, the lich reforms in 1d10 days if it has a spirit jar, reviving with all its Hit Points. The new body appears in an unoccupied space within the lich's lair."
actions:
  - name: Multiattack
    desc: "The lich makes three attacks, using Eldritch Burst or Paralyzing Touch in any combination."
  - name: "Eldritch Burst"
    desc: "*Melee or Ranged Attack Roll:* +12, reach 5 ft. or range 120 ft. *Hit:* 31 (4d12 + 5) Force damage."
  - name: "Paralyzing Touch"
    desc: "*Melee Attack Roll:* +12, reach 5 ft. *Hit:* 15 (3d6 + 5) Cold damage, and the target has the Paralyzed condition until the start of the lich's next turn."
reactions:
  - name: "Protective Magic"
    desc: "The lich casts Counterspell or Shield in response to the spell's trigger, using the same spellcasting ability as Spellcasting."
legendary_description: "Legendary Action Uses: 3 (4 in Lair). Immediately after another creature's turn, the lich can expend a use to take one of the following actions. The lich regains all expended uses at the start of each of its turns."
legendary_actions:
  - name: "Deathly Teleport"
    desc: "The lich teleports up to 60 feet to an unoccupied space it can see, and each creature within 10 feet of the space it left takes 11 (2d10) Necrotic damage."
  - name: "Disrupt Life"
    desc: "*Constitution Saving Throw:* DC 20, each creature that isn't an Undead in a 20-foot Emanation originating from the lich. *Failure:* 31 (9d6) Necrotic damage. *Success:* Half damage. *Failure or Success:* The lich can't take this action again until the start of its next turn."
  - name: "Frightening Gaze"
    desc: "The lich casts Fear, using the same spellcasting ability as Spellcasting. The lich can't take this action again until the start of its next turn."

disposition: [1/6,2/6,3/6]
description: "A withered corpse in the remains of fine robes, its skin drawn tight over bone. Cold points of light burn where its eyes used to be."
roleplaying: "The lich thinks in centuries. It is patient, precise, and more curious than angry, and it treats mortals as tools, specimens, or interruptions. Death is only an inconvenience while its spirit jar is safe, so a threat to the jar is the one thing that rattles it."
tactics: "The lich keeps its distance, making three Eldritch Bursts a turn or opening with an area spell against clustered enemies. It saves its reaction for Counterspell or Shield. If cornered, it uses Deathly Teleport to escape, and Disrupt Life when several enemies are close. Paralyzing Touch sets up automatic critical hits from melee allies. If the fight turns, it leaves by Dimension Door or Plane Shift."
```

## DM Notes

- **XP:** 33,000, or 41,000 when encountered in its lair (CR 21, PB +7).
- **Not a fair fight at level 5.** One failed save against its level 5 *fireball* (10d6, average 35) can drop most of the party, and *power word kill* kills outright at 100 HP or fewer. Use it as a patron, a bargain, or a looming threat.
- **The spirit jar is the real objective.** Destroying the body only buys the party 1d10 days.

---

*Stat block text from the System Reference Document 5.2 by Wizards of the Coast LLC, available at <https://www.dndbeyond.com/srd>, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode). Reformatted; description, roleplaying, tactics, and DM notes are original.*
