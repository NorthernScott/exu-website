---
title: Caliban (Bestiary)
date created: Sunday, March 1st 2026, 12:55:00 pm
date modified: Sunday, March 1st 2026, 8:47:36 pm
aliases: [caliban-statblock]
tags: [bbeg, dm-only, statblock]
references: ["[Caliban](docs/npcs/caliban)"]
name: Caliban (Weakened Djinni)
statblock: inline
---

# Caliban (Bestiary)

*Refer to [Caliban](docs/npcs/caliban.md) for NPC information.*

```statblock
player: false
columns: 2
source: Exandria
bestiary: true

image: docs/assets/images/caliban.png
name: "Caliban (Weakened Djinni)"
size: Medium
type: djinn
subtype: djinni
alignment: chaotic evil
ac: 15
hp: 94
hit_dice: 9d10 + 45
speed: "30 ft., fly 60 ft. (hover)"
stats: [18, 14, 20, 14, 16, 18]
saves:
  - dexterity: +5
  - wisdom: +6
  - charisma: +7
damage_immunities: "lightning, thunder"
damage_resistances: "bludgeoning, piercing, and slashing from non-magical attacks"
senses: "darkvision 120 ft., passive perception 13"
languages: "Common, Auran"
cr: 5
spells:
  - Caliban’s innate spellcasting has been weakened by his attempt to create a shard. His spellcasting ability is Charisma (spell save DC 15).
  - 1st level (at will): detect magic
  - 2nd level (at will): gust of wind
  - 3rd level (each 2/day): thunderwave, wind wall
  - 4th level (1/day): conjure elemental (air elemental only, concentration)
traits:
  - name: "Elemental Demise"
    desc: "If Caliban dies, his body disintegrates into a warm breeze, leaving behind only equipment."
  - name: "Weakened State"
    desc: "Caliban's power is diminished because he is funneling so much energy into creating a shard. He has lost access to his higher-level innate spellcasting and his AC and HP are reduced."
actions:
  - name: Multiattack
    desc: "Caliban can make two Scimitar attacks."
  - name: Scimitar
    desc: "*Melee Weapon Attack:* +7 to hit, reach 5 ft., one target. *Hit:* 11 (2d6 + 4) slashing damage plus 3 (1d6) thunder damage."
  - name: Whirlwind (Recharge 5–6)
    desc: "Each creature within 10 feet of Caliban must make a DC 15 STR saving throw. On a failure, a creature takes 14 (4d6) bludgeoning damage and is pushed 10 feet away and knocked prone. On a success, half damage and not pushed."

disposition: [2/6,3/6,1/6]
description: "Caliban appears most frequently as a chiseled, aristocratic dwarf with blond hair and beard, and ice blue eyes. He dresses like a sea captain and takes enormous pride in his appearance. Due to his weakened state, he cannot fully assume his elemental form, but he can become partly elemental. In this state, his body takes on a blurry, hazy quality, as if he is seen through an incredibly strong wind."
roleplaying: "Caliban is haughty and arrogant. He can't be bargained with because he knows that the players can't kill him; he can always come back and try again. He is scared of Dazz, who does present an actual risk."
tactics: "Caliban fights defensively, relying on Whirlwind to create space and Gust of Wind to control positioning. He will summon Minor Air Elementals to aid him. He’s weakened and knows it — he won’t fight to the death unless cornered."
```
