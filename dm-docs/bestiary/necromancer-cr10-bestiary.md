---
title: Ysolde Marrow, the Soul-Binder CR 10 (Bestiary)
date created: Sunday, December 13th 2026, 1:00:00 pm
date modified: Sunday, December 13th 2026, 1:00:00 pm
aliases: [necromancer-cr10-statblock, ysolde-cr10-statblock]
tags: [dm-only, raven-monastery, statblock, villain]
references: ["[Ysolde Marrow V1](necromancer-bestiary.md)", "[Ysolde Marrow V2 (Lich)](necromancer-v2-bestiary.md)", "[Raven Monastery Dungeon](../encounters/raven-monastery.md)"]
name: Ysolde Marrow, the Soul-Binder (CR 10)
statblock: inline
---

# Ysolde Marrow, the Soul-Binder CR 10 (Bestiary)

*The living Ysolde, scaled for the current party. **Use this version in the Raven Monastery.** See the [dungeon key](../encounters/raven-monastery.md#the-necromancer) for her plans and the soul-jar rules. Other versions: [CR 6](necromancer-bestiary.md), [CR 21 lich](necromancer-v2-bestiary.md).*

```statblock
player: false
columns: 2
source: Exandria
bestiary: true

name: "Ysolde Marrow, the Soul-Binder (CR 10)"
size: Medium
type: humanoid
subtype: human, wizard
alignment: neutral evil
ac: 16
ac_class: "bound-soul ward"
hp: 187
hit_dice: 25d8 + 75
speed: "30 ft."
stats: [9, 14, 16, 18, 13, 15]
saves:
  - constitution: +7
  - intelligence: +8
  - wisdom: +5
skillsaves:
  - arcana: +8
  - deception: +6
  - insight: +5
  - religion: +8
damage_resistances: "necrotic"
senses: "passive Perception 11"
languages: "Common, Celestial, Abyssal, Marquesian"
cr: 10
spells:
  - "Ysolde casts one of the following spells, using Intelligence as the spellcasting ability (spell save DC 16, +8 to hit with spell attacks). (C) marks concentration."
  - At will: chill touch, command, detect magic, mage hand, minor illusion, misty step, speak with dead
  - 2/day each: animate dead, bestow curse (C), counterspell (takes her reaction), dispel magic, fear (C), hold person (C), mass suggestion (one use already spent on the monks), suggestion (C), web (C)
traits:
  - name: "Legendary Resistance (2/Day)"
    desc: "If Ysolde fails a saving throw, she can choose to succeed instead."
  - name: "Soul-Sight"
    desc: "Ysolde knows the direction and distance of every soul jar she has made within 1 mile of her."
  - name: "Bound Retinue"
    desc: "While an Undead she controls is within 30 feet of her, Ysolde has Advantage on Constitution saving throws to maintain Concentration."
actions:
  - name: Multiattack
    desc: "Ysolde makes two Grave Lash attacks, or she casts a spell that has a casting time of an action and makes one Grave Lash attack."
  - name: "Grave Lash"
    desc: "*Melee or Ranged Attack Roll:* +8, reach 5 ft. or range 60 ft. *Hit:* 18 (4d6 + 4) Necrotic damage, and the target can't regain Hit Points until the start of Ysolde's next turn."
bonus_actions:
  - name: "Puppeteer"
    desc: "Up to two Undead that Ysolde controls within 60 feet of her and that can hear her use their reactions to move up to half their speed and make one attack."
  - name: "Shatter Jar (Office Only)"
    desc: "Ysolde breaks one soul jar within 30 feet of her (see the soul-jar rules in the dungeon key). The soul is released, and its owner dies."
reactions:
  - name: "Living Shield"
    desc: "When a creature Ysolde can see hits her with an attack, she chooses a creature within 5 feet of her that is charmed by her or is an Undead she controls. That creature becomes the target of the attack instead. If it's a charmed monk (Commoner), assume the hit kills them."
legendary_description: "Legendary Action Uses: 3. Immediately after another creature's turn, Ysolde can expend one or more uses to take one of the following actions. She regains all expended uses at the start of each of her turns."
legendary_actions:
  - name: "Beckon"
    desc: "One creature within 60 feet of Ysolde that is charmed by her or is an Undead she controls moves up to its speed toward her without provoking Opportunity Attacks."
  - name: "Grave Lash (Costs 2 Actions)"
    desc: "Ysolde makes one Grave Lash attack."
  - name: "Dirge of the Jars (Costs 2 Actions)"
    desc: "*Constitution Saving Throw:* DC 16, each creature of Ysolde's choice in a 20-foot Emanation originating from her. *Failure:* 10 (3d6) Necrotic damage, and the target's Speed is halved until the end of its next turn. *Success:* No effect."

disposition: [2/6,2/6,2/6]
description: "A slight human woman in her late thirties, in a scholar's travelling coat over a nun's black habit she has no right to wear. Ink stains her fingers, and her dark hair is pinned with bone needles. She carries a satchel of glass jars stoppered with black wax, each stamped with a raven seal she has defaced. Pale, half-seen faces drift around her and turn toward anyone who raises a weapon. Her voice is soft, reasonable, and patient. She sounds like a teacher, never a villain."
roleplaying: "Ysolde believes she is a realist. The Matron of Ravens no longer comes for the dead; the souls linger, lost, and someone ought to keep them. She has convinced herself that the jars are a mercy. She is polite to the party and treats them as intelligent people who will come round to her view. She cannot stand being ignored, and she never fights fair. She bargains readily, because she values her own life above everything."
tactics: "Ysolde never stands alone. She has mass suggestion on the monks before the party arrives and keeps two or three within 5 feet for Living Shield, using Beckon to replace any that are lost. She opens with web or hold person plus one Grave Lash, then uses Puppeteer. Counterspell and Living Shield compete for her single reaction: she saves it for the party's casters while her dead still stand, and for herself once they fall. She uses Dirge of the Jars when three or more enemies are close. She misty steps out of melee, giving up Puppeteer that turn. Below half HP (93) in her office, she starts using Shatter Jar as leverage. At 45 HP or less she offers Shin's jar in exchange for her life."
```

## DM Notes

- **XP:** 5,900 (CR 10, PB +4). The CR is an estimate for homebrew, so watch the first two rounds and use the dials below.
- **HP dial:** Anything from 170 to 210 is fair. Settle on a number early in the fight.
- **Damage dial:** If the party is struggling, skip her legendary Grave Lash or stop using Puppeteer. If they're cruising, bring the next reinforcements in early.
- **Careful with *hold person*:** Melee hits on a paralyzed PC are automatic critical hits, so Puppeteer on a held target can drop someone in one round. Spread the attacks unless you mean it.
- **The Gemini clone:** Any failed save against Dirge of the Jars destroys it, as does any hit. Don't aim at it every round; let the players enjoy it.
- **The monks are the puzzle.** Pulling or shoving a monk more than 5 feet from her takes away a shield, though Beckon can bring one back. *Dispel magic* on a monk (DC 16) ends the spell for good.
