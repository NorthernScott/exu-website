---
title: The Hollow Abbess (Bestiary)
date created: Saturday, October 17th 2026, 8:40:00 pm
date modified: Sunday, November 22nd 2026, 7:02:47 pm
aliases: [abbess-halvarde-statblock, hollow-abbess-statblock]
tags: [dm-only, miniboss, raven-monastery, statblock, undead]
references: ["[Raven Monastery Dungeon](../encounters/raven-monastery.md)"]
name: The Hollow Abbess
statblock: inline
---

# The Hollow Abbess (Bestiary)

*Refer to the [Raven Monastery dungeon key](../encounters/raven-monastery.md#13-sepulchre-of-the-abbesses) for the encounter and the Rite of Recall.*

```statblock
player: false
columns: 2
source: Exandria
bestiary: true

name: "The Hollow Abbess (Abbess Halvarde)"
size: Medium
type: undead
alignment: unaligned (soulless)
ac: 17
hp: 152
hit_dice: 16d8 + 80
speed: "30 ft."
stats: [16, 16, 20, 10, 18, 14]
saves:
  - constitution: +9
  - wisdom: +8
skillsaves:
  - athletics: +7
  - perception: +8
damage_resistances: "necrotic"
damage_immunities: "poison"
condition_immunities: "charmed, exhaustion, frightened, poisoned"
senses: "darkvision 60 ft., passive Perception 18"
languages: "understands Common and Celestial but can't speak"
cr: 8
traits:
  - name: "Legendary Resistance (2/Day)"
    desc: "If the abbess fails a saving throw, she can choose to succeed instead."
  - name: "Hollow Vessel"
    desc: "The abbess's soul is not in her body; it lingers at her hidden Name-Grave. She is helpless against the Rite of Recall (see the dungeon key): if it is performed correctly within 30 feet of her, combat ends and her soul returns. Legendary Resistance can't be used against the Rite."
  - name: "Bound to the Sepulchre"
    desc: "The necromancer's binding holds her to the Sepulchre of the Abbesses. She won't pursue creatures beyond its doors, and she stops attacking a creature that leaves the room."
  - name: "Turn Defiance"
    desc: "The abbess has advantage on saving throws against effects that turn undead."
  - name: "Undying Vigil (1/Day)"
    desc: "When the abbess is reduced to 0 hit points, she drops to 1 hit point instead. Every Skeleton within 30 feet of her crumbles to dust, and she gains 10 temporary hit points for each one."
actions:
  - name: Multiattack
    desc: "The abbess makes two Raven's Crook attacks."
  - name: "Raven's Crook"
    desc: "*Melee Weapon Attack:* +7 to hit, reach 10 ft., one target. *Hit:* 10 (2d6 + 3) bludgeoning damage plus 7 (2d6) necrotic damage. If the target is Large or smaller, the abbess can pull it up to 5 feet toward her."
  - name: "Mourning Toll (Recharge 5–6)"
    desc: "The abbess strikes the bronze bell at her belt. Each creature of her choice within 30 feet of her that can hear the toll must make a DC 16 Wisdom saving throw. On a failure, a creature takes 22 (4d10) psychic damage and is frightened until the end of its next turn. On a success, it takes half as much damage only."
  - name: "Call the Sisters (1/Day)"
    desc: "1d4 + 2 Skeletons (dead sisters of the order) claw their way out of the wall niches in unoccupied spaces within 30 feet of the abbess. They act immediately after her in initiative order."
bonus_actions:
  - name: "Feather Step"
    desc: "The abbess dissolves into a burst of black feathers and teleports up to 30 feet to an unoccupied space she can see."
reactions:
  - name: "Parry"
    desc: "The abbess adds 3 to her AC against one melee attack that would hit her. To do so, she must see the attacker and be holding her crook."
legendary_description: "The abbess can take 3 legendary actions, choosing from the options below. Only one legendary action option can be used at a time and only at the end of another creature's turn. The abbess regains spent legendary actions at the start of her turn."
legendary_actions:
  - name: "Feather Step"
    desc: "The abbess uses Feather Step."
  - name: "Echo of the Bell"
    desc: "One creature the abbess can see within 30 feet of her must succeed on a DC 16 Wisdom saving throw or be frightened until the end of its next turn. A creature frightened this way has a speed of 0."
  - name: "Crook (Costs 2 Actions)"
    desc: "The abbess makes one Raven's Crook attack."

disposition: [1/6,1/6,1/6]
description: "A tall, gaunt figure in the black-and-silver vestments of an abbess of the Matron of Ravens, gone grey with grave dust. Her face is hidden behind a white porcelain death mask, cracked across one eye; behind it there is nothing but dark. A long raven-headed crook rests in her grip, and a small bronze bell hangs at her belt. She moves with the terrible patience of someone who once kept vigil over the dying."
roleplaying: "There is no one home. The necromancer animated Abbess Halvarde's body but never found her name, so her soul still lingers at the Name-Grave. The husk is silent and methodical. Now and then it does something that echoes the living woman: it straightens a fallen skull in a niche, or pauses when someone prays to the Matron. These are clues that something can still be called back."
tactics: "She holds the stair. She opens with Call the Sisters to split the party, then uses Feather Step to reach whoever is casting or praying. Mourning Toll goes off as soon as three or more targets are in range. She uses Echo of the Bell to pin runners and protect herself. At 0 HP, Undying Vigil turns her sisters to dust and she rises again, which is the morale blow. She never leaves the Sepulchre, so a retreat always works."
```

## DM Notes

- **XP:** 3,900 (CR 8). For four level 5 PCs, the 2024 DMG puts High difficulty at 4,400 XP. With Legendary Resistance, legendary actions, and Undying Vigil, this fight runs harder than High. That is intentional; the dungeon key gives the party a way to skip it.
- **Scaling:** For five PCs, give her 180 HP and let Call the Sisters raise 1d4 + 4 skeletons. To soften the fight, drop Undying Vigil.
- **If the Rite of Recall works:** She stops. The mask cracks fully and falls away, and the face beneath is a calm old woman’s. See the key for what she says and the boon she gives.
