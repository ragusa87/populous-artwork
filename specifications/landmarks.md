# Landmarks: reincarnation site, totems, stone head, vault

The world structures that are not built from wood: what each one does in the game and which states the art must
show. Facts come from the game project's specs (open-populous3 `docs/specs/units.md` "Reincarnation site",
`buildings.md` "Reincarnation site: the build ritual", `worship.md`); choices of ours are marked **[ours]**. This
describes *function and states*, never the original's look: each universe designs its own shapes.

The **vault** (pyramid) and the **totems** are buildings placed by the level ([building-states.md](building-states.md)
section 5): they sit with the other buildings in each universe's building list and prompts (`<x>.building.vault`,
`<x>.building.totems`).

Shared rules:
- Never built, repaired or dismantled by braves, never made of gathered wood (see
  [building-states.md](building-states.md) for buildings).
- They may feel older and stranger than the village ([ART_BIBLE.md](../ART_BIBLE.md) "The world").
- Several of them **rise out of the ground or sink into it**: the model must look right partly buried, and the
  ground line needs a dust/rock-burst effect.
- People kneel around them to pray: leave a clear ring of ground around the model.

## 1. Reincarnation site (the tribe's home)

**What it does.** Each tribe has one. It is where its Shaman stands at the start of a level and where she is
**reborn after dying**. The camera starts on the player's site. Without a site a tribe's Shaman cannot come back.

**Shape the game needs.** **8 standing stones** on an octagon around a centre: 3 cells out on the four axes, 2 cells
out on both axes on the four diagonals, each turned to face the centre. The ground inside (radius about 3 cells) is
levelled flat. The stones carry the **owner's tribe colour**. The centre stays empty: that is where the Shaman
appears.

**States:**

| State | What happens | Art needs |
|---|---|---|
| Building ritual (level start, each rebirth) | the Shaman walks to the centre and settles; the ground levels with a ring of sparkles; she sends one small tribe-coloured spark to each stone place, one after another; each stone **rises out of the ground** (about 1.3 s, all 8 in about 1.25 s more) | a stone that can rise from half a cell under the ground; dust where it breaks the surface; the levelling sparkle ring; the tribe-coloured spark |
| Standing | the tribe's home | 8 stones in tribe colour, readable from far away as "this tribe's home" |
| Stone replaced | a stone destroyed and remade in place: a burst, then a pop-in flash | the same burst effect |
| Tribe gone | the tribe is defeated: the stones **sink** into the ground and disappear | the same sinking with dust |

Design notes: the 8 stones may be identical or a set (the game places 8 of one model today; a set of 2-4 variants is
an [ours] option). The site must be the most "ours" place of a tribe: strongest use of the tribe colour after units.

## 2. Totems (prayer landmarks) and the stone head

**What they do.** Placed by the level. The player sends people to one; they **kneel in a ring around it and pray**.
A prayer gauge fills (faster the closer the number of people praying is to what the totem needs: from 1 to 16 or
more) and drains when nobody prays. When full, the tribe gets the totem's **gift**: a spell (permanent or a single
cast), a building, mana, a spell effect cast at a place, revealing part of the map, people, a vehicle... A totem can
give once or several times; tribes can compete for the same one (the first to fill it gets a one-time gift).

**Four looks**, chosen by the game from what the totem is for. They must be told apart at a glance, because the look
tells the player who may pray and what kind of gift to expect:

| Look | Used for | Who prays |
|---|---|---|
| Shaman's totem | the Shaman's own triggers | the Shaman only |
| Stone head | a one-time discovery (a single cast of a spell, a building once) | followers and Shaman |
| Totem pole | any other gift | followers and Shaman |
| Death totem | summons the Angel of Death | the Shaman only |

**States:**

| State | What happens | Art needs |
|---|---|---|
| Dormant | hidden under the ground until a script or another totem wakes it | — |
| Rising | rises out of the ground, about 15-20 s, rumbling; it **shakes and damages buildings** standing next to it | model fine partly buried; rock dust bursts at the ground line |
| Active, idle | waiting to be prayed at | the **stone head moves while active** (a slow nod of the head on its base) and stops once spent; the totem pole may have one moving part while it is prayed at; the others are still |
| Being prayed at | people kneel around it, the gauge fills | a clear ring around the model; optional [ours]: a growing magical sign tied to the gauge |
| Gift given | the reward arrives | a visible reaction: the shaman's totem changes shape (its parts turn or settle into place) when completed [the game's current choice]; spell-style effect for the gift itself |
| Exhausted | given all its gifts: nobody may pray there; it **sinks** into the ground with dust and disappears | the same sinking as the rise |

## 3. Vault of knowledge

**What it does.** Only the **Shaman** may use it. She kneels at its closed door and prays; as the gauge fills, the
**door opens** (it slides, following the gauge: it closes again if she leaves); she walks in, reaches the middle and
**receives a permanent spell or building**; she walks out and the vault **closes for good**. It never burns and
cannot be destroyed by attackers.

**States:**

| State | Art needs |
|---|---|
| Fresh | door closed, the top **open** (the vault looks "alive") |
| Opening | the door opens gradually (a function of the gauge, not a fixed animation): a sliding door |
| Open | door fully open, room for the Shaman to walk in |
| Spent | door closed and the top **folded/closed** in one movement: clearly used up, forever |

The fresh and spent looks must differ at RTS distance: the player has to see which vaults are still worth visiting.
The reward itself is shown by the game (its icon and glow over the vault).

## 4. Campfire

A gathering point the player places (on the build panel, no wood cost in the art's sense): a ring of stones and logs
with an animated fire. People sent there gather round it. Needs: the flames (a small looping fire), smoke, and a
clear ring around it.

## 5. Obelisk

Not described in the game project's specs yet: its function and states are an open question. Universes may sketch
one as scenery, without a mechanic, until the game documents it.

## 6. Deliverables per universe

- `<x>.landmark.site`: the reincarnation site (8 stones around a levelled centre, tribe colour) and a stone rising
  out of the ground.
- `<x>.building.totems`: the four totem looks side by side, then one of them rising, being prayed at, sinking.
- `<x>.building.vault`: the vault fresh, opening, open, spent.
- `<x>.landmark.set`: all landmarks together, for the master board.
