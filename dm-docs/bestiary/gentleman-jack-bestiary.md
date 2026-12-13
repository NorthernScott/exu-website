---
title: Gentleman Jack (Bestiary)
date created: Sunday, April 26th 2026, 12:45:00 pm
date modified: Sunday, April 26th 2026, 12:45:00 pm
aliases: [jack-statblock, gentleman-jack-statblock]
tags: [dm-only, npc, pirate, statblock]
references: []
name: Gentleman Jack
statblock: inline
---

# Gentleman Jack (Bestiary)

## Gentleman Jack

```statblock
player: false
columns: 2
source: Exandria
bestiary: true

name: "Gentleman Jack"
size: Medium
type: humanoid
subtype: human
alignment: chaotic evil
ac: 16
hp: 55
hit_dice: 10d8 + 10
speed: "30 ft., swim 20 ft."
stats: [11, 18, 12, 14, 12, 16]
saves:
  - dexterity: +6
  - intelligence: +4
skillsaves:
  - acrobatics: +6
  - deception: +5
  - persuasion: +5
  - stealth: +6
senses: "passive Perception 11"
languages: "Common, Thieves' Cant"
cr: 4
traits:
  - name: "Evasion"
    desc: "On a successful DEX save for half damage, Jack takes no damage. On a failure, half."
  - name: "Fancy Footwork"
    desc: "After making a melee attack against a creature, Jack doesn't provoke opportunity attacks from that creature for the rest of the turn, hit or miss."
  - name: "Sneak Attack (1/Turn)"
    desc: "Jack deals an extra 10 (3d6) damage when he hits with a weapon attack and has advantage, or when the target is within 5 ft. of one of Jack's allies and the ally isn't incapacitated."
  - name: "Sea Legs"
    desc: "Jack has advantage on ability checks and saving throws to avoid being knocked prone or moved against his will while on a ship or boat. He ignores difficult terrain caused by a rocking deck, rigging, or wet surfaces."
  - name: "Captain's Cunning"
    desc: "While Jack has at least two allied crew members within 60 feet who can see or hear him, he has advantage on initiative rolls and can't be surprised."
actions:
  - name: Multiattack
    desc: "Jack makes two Rapier attacks."
  - name: Rapier
    desc: "*Melee Weapon Attack:* +6 to hit, reach 5 ft., one target. *Hit:* 8 (1d8 + 4) piercing damage."
  - name: Dagger
    desc: "*Melee or Ranged Weapon Attack:* +6 to hit, reach 5 ft. or range 20/60 ft., one target. *Hit:* 6 (1d4 + 4) piercing damage."
bonus_actions:
  - name: "Cunning Action"
    desc: "Dash, Disengage, or Hide."
  - name: "Direct Crew (Recharge 5-6)"
    desc: "Jack barks an order at one allied creature within 30 feet that can hear him. That creature can use its reaction to immediately make one weapon attack or move up to half its speed without provoking opportunity attacks."
reactions:
  - name: "Riposte (Recharge 5-6)"
    desc: "When a creature misses Jack with a melee attack, he can make one Rapier attack against that creature."

disposition: [1/6,2/6,3/6]
description: "A human man in his early 40s who looks like he was born on the deck of a ship. Lean, tanned, and sharp-featured, with dark hair slicked back and a thin scar running from his left ear to his jaw. He dresses well for the Wharf -- a fitted leather coat over fine linen, polished boots, silver rings on three fingers. His rapier has a basket hilt engraved with waves. He carries himself with the easy confidence of a man who has talked his way out of more fights than he's fought -- but has won the ones that mattered."
roleplaying: "Jack is charming, transactional, and utterly self-interested. He calls everyone 'friend' and means nobody. He sizes up every person he meets in terms of what they can do for him and what they might take from him. He's not cruel -- he's efficient. He'd rather make a deal than draw a sword, but he draws fast when deals break down. He is fiercely protective of The Hollow Man, which is his home, his livelihood, and his identity. Losing it will make him dangerous in a way that losing Caliban did not."
tactics: "Alone, Jack fights to escape -- Fancy Footwork and Cunning Action let him hit and disengage every round. He targets spellcasters with Sneak Attack and uses Riposte to punish melee attackers who miss. He flees below 15 HP. With crew, he is far more aggressive: his crew enables constant Sneak Attack, Direct Crew lets him orchestrate coordinated strikes, and Captain's Cunning means the party can't ambush him on his own ship. On the deck of The Hollow Man with 4-6 pirates, Jack is a serious threat to a level 4-5 party."
```

---

## Pirate Crew Member

*Use these for Jack's crew aboard The Hollow Man. They are competent sailors and dirty fighters, not elite warriors.*

```statblock
player: false
columns: 1
source: Exandria
bestiary: true

name: "Pirate (Crew of The Hollow Man)"
size: Medium
type: humanoid
subtype: any
alignment: chaotic neutral
ac: 12
hp: 11
hit_dice: 2d8 + 2
speed: "30 ft., swim 20 ft."
stats: [11, 12, 12, 10, 10, 10]
skillsaves:
  - athletics: +2
  - perception: +2
senses: "passive Perception 12"
languages: "Common"
cr: "1/8"
traits:
  - name: "Pack Tactics"
    desc: "The pirate has advantage on attack rolls against a creature if at least one of the pirate's allies is within 5 ft. of the creature and the ally isn't incapacitated."
  - name: "Sea Legs"
    desc: "The pirate has advantage on checks and saves to avoid being knocked prone on a ship. They ignore difficult terrain on a rocking deck."
actions:
  - name: Scimitar
    desc: "*Melee Weapon Attack:* +3 to hit, reach 5 ft., one target. *Hit:* 4 (1d6 + 1) slashing damage."
  - name: Light Crossbow
    desc: "*Ranged Weapon Attack:* +3 to hit, range 80/320 ft., one target. *Hit:* 5 (1d8 + 1) piercing damage."

disposition: [1/6,2/6,3/6]
description: "Rough-looking sailors in salt-stained clothes. Armed with scimitars and crossbows. They follow Jack's orders without question -- he pays well and keeps them alive."
tactics: "The crew fights in packs, using Pack Tactics to enable each other's advantage (and Jack's Sneak Attack). Two engage in melee while others fire crossbows from the rigging or behind cover. They surrender or flee if Jack goes down."
```
