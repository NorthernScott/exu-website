---
title: Captain Marius (Bestiary)
date created: Sunday, April 26th 2026, 12:45:00 pm
date modified: Sunday, April 26th 2026, 12:45:00 pm
aliases: [marius-statblock]
tags: [dm-only, npc, statblock, zhelezo]
references: ["[Captain Marius](docs/npcs/captain-marius)"]
name: Captain Marius
statblock: inline
---

# Captain Marius (Bestiary)

*Refer to [Captain Marius](docs/npcs/captain-marius.md) for NPC information.*

```statblock
player: false
columns: 2
source: Exandria
bestiary: true

name: "Captain Marius"
size: Medium
type: humanoid
subtype: human
alignment: lawful neutral
ac: 17
hp: 58
hit_dice: 9d8 + 18
speed: "30 ft."
stats: [16, 13, 14, 11, 14, 12]
saves:
  - strength: +5
  - constitution: +4
skillsaves:
  - athletics: +5
  - perception: +4
  - intimidation: +3
senses: "passive Perception 14"
languages: "Common, Marquesian"
cr: 3
traits:
  - name: "Rally (1/Day)"
    desc: "As a bonus action, Marius chooses up to three allied creatures within 30 feet that can hear him. Each creature gains 8 (1d8 + 4) temporary hit points."
  - name: "Zhelezo Training"
    desc: "Marius has advantage on saving throws against being frightened."
actions:
  - name: Multiattack
    desc: "Marius makes two Longsword attacks. If he has a shortsword drawn, he can also make a Shortsword attack."
  - name: Longsword
    desc: "*Melee Weapon Attack:* +5 to hit, reach 5 ft., one target. *Hit:* 7 (1d8 + 3) slashing damage, or 8 (1d10 + 3) slashing damage if used with two hands."
  - name: Shortsword
    desc: "*Melee Weapon Attack:* +5 to hit, reach 5 ft., one target. *Hit:* 6 (1d6 + 3) piercing damage."
  - name: Heavy Crossbow
    desc: "*Ranged Weapon Attack:* +3 to hit, range 100/400 ft., one target. *Hit:* 6 (1d10 + 1) piercing damage."

disposition: [3/6,2/6,1/6]
description: "A weathered human man in his late 40s with close-cropped grey hair and a jaw like a brick. He wears well-maintained Zhelezo half-plate with a blue-and-silver officer's sash across the chest. His hands are scarred from decades of sword work, and he carries a longsword with a plain crossguard -- functional, not decorative. He looks like a man who has been standing at the same post for twenty years and will stand there for twenty more."
roleplaying: "Marius is dutiful, direct, and tired. He doesn't have patience for politics or charm -- he wants problems identified and solved. He mutters about things 'not working right' and has a habit of pinching the bridge of his nose when frustrated. He respects competence above all else. If the party has proven themselves, he treats them as professionals. If they waste his time, he dismisses them."
tactics: "Marius fights like a soldier, not a hero. He holds formation, uses his shield, and relies on discipline over flair. He opens with Rally to bolster nearby Zhelezo, then moves to the most dangerous opponent. He won't flee unless ordered to retreat or unless civilians need evacuation -- in which case protecting civilians takes absolute priority. He fights two-weapon style (longsword + shortsword) when aggressive, or longsword + shield (AC 19) when defensive."
```
