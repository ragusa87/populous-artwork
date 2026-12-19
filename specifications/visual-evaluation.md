# Visual evaluation

How the three universes are compared. Scores are filled in [concept/comparisons](../concept/comparisons/comparison.md)
only after the tests below; the decision itself is taken by the project owner and recorded in
[concept/selected-direction](../concept/selected-direction/README.md).

## Criteria (score 1-5 each, with one line of justification)
| # | Criterion | Question |
|---|---|---|
| 1 | Gameplay readability | Can a player tell unit kinds, tribes, buildings and wood apart at RTS distance? |
| 2 | Unit identity | Is each of the six followers distinct by silhouette alone? Is the Shaman unmistakable? |
| 3 | Building identity | Can each building's function be guessed? Do construction stages read? |
| 4 | Terrain suitability | Does the style map onto height x brightness ramps, noise and cliff remapping? Is it calm behind units? |
| 5 | Magic and VFX potential | Do spells stand out and stay distinct from each other? |
| 6 | Visual coherence | Do terrain, people, buildings, UI and magic feel like one world? |
| 7 | Production feasibility | Can a small open-source team (and procedural tools) produce and extend it? |
| 8 | Originality | Is it clearly its own identity, not a lookalike of the original or another game? |
| 9 | Range | Does it stretch to every biome (snow, desert, volcanic, swamp) the levels need? |

## Tests to run on each board / prototype
1. **34 px silhouette test**: the six followers as black shapes at 34 px tall; name each.
2. **Grayscale test**: desaturate the board; units and buildings must separate from the ground in value.
3. **Tribe recolour test**: swap the tribe element to blue, red, yellow, green (`<x>.tribes.recolour`); only it changes,
   and no tribe vanishes into a terrain band ([tribe-colour.md](tribe-colour.md)).
4. **Squint test** on a busy scene: the loudest element must be a spell, never terrain or a building.
5. **Ramp test**: the terrain palette laid out as height x brightness; bands blend without banding or mud.
6. **Biome stretch**: re-key the ramp for snow and for volcanic ground; the style must survive.
7. **Construction test**: plan / stages / complete for one building read as distinct states, and a damaged stage
   reads differently from the same stage under construction ([building-states.md](building-states.md)).
8. **Hut size test**: small, medium and large huts told apart from the RTS camera.
9. **Landmark test**: the reincarnation site reads as a tribe's home, the four totem looks are told apart, a spent
   vault differs from a fresh one ([landmarks.md](landmarks.md)).
10. **Attack test**: every enterable building has one ground-level door with open ground in front, no ladder or
   stilts, and its walls can go to show a unit inside ([building-states.md](building-states.md) section 4).

## Rules for comparing
- Compare boards made with the same means (the same tool and model, the same steps and prompts in the same order), so
  the comparison is about direction, not rendering effort.
- Record weaknesses as plainly as strengths. Do not average criteria into a single winner number.
