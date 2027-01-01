# Generation pipeline

How visuals are made with external tools and dropped into this repository. We do not hand-draw or script the
concepts here: the repository holds the **briefs and prompts** (what to ask), the **outputs** (what came back), and
the **metadata** (how it was made), so any contributor can reproduce, extend or audit a result.

## Tools

| Stage | Tool | Used for | Output kept here |
|---|---|---|---|
| 2D concept | **Nano Banana** (Gemini image models in Google AI Studio, `aistudio.google.com`; record the exact model name shown, e.g. the Flash or Pro image model) | environments, character turnarounds, building sheets, spell keyframes, palette/material cards, UI mock-ups, master boards | PNG or JPEG, as downloaded |
| 2D concept (also) | **ChatGPT image generation** (record the exact model) | the same uses; Universe H started there | PNG or JPEG, as downloaded |
| 3D blockout / model | **Tripo3D** (`tripo3d.ai`, web studio or API) | image-to-3D and multiview-to-3D from our own turnarounds; auto-rig; quick readability tests | GLB (+ preview PNG) |
| Cleanup, compositing | any (Blender, Krita, GIMP, Figma...) | assembling boards, splitting tribe-colour materials, retopology | the result, with its sidecar |

Other tools are welcome: the rules below apply to every tool, and the sidecar says which one was used.

## Phases

1. **Discovery (now)**: per universe, Nano Banana makes the elements step by step from `prompts/nano-banana.md`
   ("Order of work" below); the master board is assembled from the approved ones. Tripo3D is used only for
   *readability tests*: one unit and one building per universe, seen from the game camera (about 30 degrees down,
   small on screen). No production 3D.
2. **Comparison**: boards scored with [visual-evaluation.md](visual-evaluation.md); decision recorded in
   `concept/selected-direction/`.
3. **Production (after selection only)**: full turnarounds, Tripo3D models, rigging, cleanup, delivered under
   `production/` to the game's formats ("Game delivery" below).

## Order of work (decided 2026-12-19)

Each universe is built **step by step**, never in one all-in-one image: a single prompt with ten subjects keeps the
general look but drops the details (seen with `a_env_overview_v02`: the board layout, the Spy, the tribe colour and the
Shaman fixes were all lost, and the spell came out as an odd stream). Coherence comes from what stays fixed across
images: the style preamble, the palette with HEX values, and approved images that later steps build on.

| Step | What | Why this order |
|---|---|---|
| 1 | Palette and material cards | fixes the colours, including those reserved for magic (no terrain, cloth or building may use them) |
| 2 | Terrain: height bands, then the empty landscape from the game camera | most of the screen; the background everything else is judged against |
| 3 | Buildings: the hut and its three sizes, the others, construction/damage states, landmarks | judged against the approved terrain |
| 4 | Units: Brave and Shaman first, then the other four, then the lineup | Brave and Shaman fix proportions; the lineup tests them against the terrain colours |
| 5 | Mixed scene: terrain + village + people from the game camera, **no magic** | the coherence check: units readable on the ground, tribe colour standing out |
| 6 | Magic (keyframes, then the spell edited into the mixed scene), then UI | a spell must be the loudest thing on screen: designed against the finished scene |
| 7 | Master board **assembled** from approved images | no new generation; a missing piece goes back to its step |

A step's outputs are approved (sidecar `status: selected`) before the next step starts. All universes go
through the same steps in the same order, so they are compared on equal terms.

## Short prompts and iterating in one conversation (2026-12-20)
Universes G and H showed that a short prompt keeps the gameplay rules better than a long one: the rules get lost among
long material descriptions. The owner's way of working from there: start a new conversation with a short prompt that
lists only the subjects and their hard rules (doors, no stairs, tribe colour), then iterate **in the same
conversation**, one change per message, adding the people later. Each message is filed as its image's prompt and the
previous image as its parent. A follow-up redraws the whole image and usually keeps its layout: good for refining,
not for changing a single detail.

### The full building list for short prompts

The short prompts of C, G, H, I and J (as sent on 2026-12-20) left out the Fire Warrior and Spy training huts and the
Balloon Hut, and did not say the temple trains the preachers ([gameplay-constraints.md](gameplay-constraints.md)
"Buildings"). Every buildings prompt from now on lists them all, with this wording or close to it:

```
three family huts of growing size (small, medium, large), a temple (the largest building, where preachers train), a warrior training hut, a fire warrior training hut, a spy training hut, a guard tower, a boat hut by the water with a boat, a roofless balloon hut open to the sky, the vault of knowledge (an ancient pyramid), four totems each with open ground around it, and a ring of exactly eight standing stones around an empty centre
```

Prompts already sent stay as they were sent; a follow-up adds the missing buildings.

Since 2026-12-20 the training buildings also carry their unit's sign on their banner, the same sign as their icon
([concept/ui/iconography/README.md](../concept/ui/iconography/README.md) "The unit signs"). Add after the list:

```
Each training building's banner carries its unit's sign, in a lighter tone of the banner: an open eye on the spy training hut, a flame on the fire warrior training hut, a cross on the temple, a club crossed with a round shield on the warrior training hut. No other signs or symbols on any building.
```

## References and attachments

Nano Banana treats an attached image as the picture to **edit**, not as a style example. So each prompt entry has an
*Attach* line:
- **none** (most prompts): a new image from text alone. Its *Builds on* line lists the approved images it must match;
  their look is carried by the preamble, the palette and the written description.
- **edit**: attach that one approved image and ask for **one change at a time** ("Edit the attached image: ...; keep
  everything else identical").
- **combine** (the lineup, the mixed scene): attach the approved pieces and start with "A new image, not an edit,
  combining the attached ...".
- If a new image drifts in style, retry with one approved image attached, starting "A new image, not an edit, in the
  same style as the attached:".

Only images from this repository may be attached.

## Where files go

```
concept/universes/universe-<x>/
  README.md                  the direction (sections 1-10); the source of every prompt
  prompts/nano-banana.md     2D prompts, each with a prompt id
  prompts/tripo3d.md         3D inputs and settings, each with a prompt id
  generated/images/          raw Nano Banana outputs + one sidecar each
  generated/models/          raw Tripo3D outputs (GLB) + preview + sidecar
  board/                     the curated master board (+ sidecar listing the images it uses)
production/{models,textures,animations,vfx}/   locked until a direction is selected
```

Every filed image is shown: embedded at the top of its sidecar (`![stem](file)`) and listed in its universe's
`generated/images/README.md` gallery (thumbnail, sidecar, status, prompt id) and in the root [GALLERY.md](../GALLERY.md)
(its universe's section, newest first), in the same commit as the image.
Raw outputs are never edited in place: an edited image is a new file whose sidecar names its parent. Rejected
outputs may stay (they document the exploration) but are marked `status: rejected` in their sidecar.

## Naming

- Prompt id: `<universe>.<category>.<subject>[.<variant>]`, lower case, e.g. `a.unit.shaman.turnaround`.
  Categories: `board`, `env`, `terrain`, `unit`, `building`, `landmark`, `spell`, `palette`, `material`, `ui`.
- File: the prompt id with `_` for `.`, then `_v<nn>` per output, e.g. `a_unit_shaman_turnaround_v03.png`;
  its sidecar has the same stem and `.md` (template: [templates/asset-sidecar.md](../templates/asset-sidecar.md)).
- Several outputs of one run: `_v03`, `_v04`... in the order the tool showed them.

## Sidecar (required for every output)

Tool and exact model, date, prompt id, the **full prompt as sent** (after filling the style preamble), reference
images given (paths in this repo only), settings (aspect ratio, resolution, seed if shown; Tripo: face limit,
texture, quad, rig), who ran it, status (`candidate`, `selected`, `rejected`), and one line of rationale: what it
was meant to show and whether it did.

## Prompt rules

- Every prompt starts with the universe's **style preamble** (in its `prompts/nano-banana.md`), so all outputs of a
  universe share one direction; then the subject; then the universe's negative list.
- Consistency: follow "Order of work" and "References and attachments" above.
- Describe what the player must see, with a size against huts and people, not a material or a motion: "molten gold
  falls from the sky" gave a stream of liquid metal; "a flat ring-shaped shockwave on the grass, no larger than two
  huts across" says what to draw.
- Clean room (see the root README): never name the original game, its studio or its characters in a prompt; never
  give original art, screenshots or fan art as a reference; never ask for "in the style of" a named game or living
  artist. Describe what we want in our own words.
- Keep gameplay facts true in every image: [gameplay-constraints.md](gameplay-constraints.md) (no weapon on the
  Fire Warrior, Shaman's partial mask, wood and mana only, no gold/food/stone stockpiles).
- Images for Tripo3D: one subject, full body or whole building, centred, **plain light-grey background**, even
  flat lighting, no cast shadow, orthographic-looking views; character in A-pose, arms away from the body, hands
  open (auto-rig and the Fire Warrior's conjured fire are added later, not modelled into the hands).

## Output sizes

| Asset | Aspect | Size to request / keep |
|---|---|---|
| Master board | 16:9 | assembled from approved images (step 7), not generated |
| Environment / terrain | 16:9 | largest offered |
| Character turnaround (front, side, back; 3/4 optional) | 16:9 or 3:2 | largest offered |
| Single view for Tripo3D | 1:1 | 1024 px or more |
| Building sheet (front, 3/4, top) | 16:9 | largest offered |
| Spell keyframes (3-4 stages) | 16:9 | largest offered |
| Palette / material card | 1:1 or 4:3 | 1024 px or more |

PNG or JPEG for images, exactly as downloaded (never re-encoded). Do not upscale artificially; do not commit multiple resized copies.

## Tripo3D settings (readability tests and, later, production)

- Input: multiview (front / side / back from one turnaround) when possible, else the single front view.
- Units: A-pose, about 8k triangles at most for a test (game sprites are baked from 3D at 64 px cells, so detail
  under that scale is wasted), one texture of 1024 px; auto-rig (biped) for production only.
- Buildings: about 15k triangles at most, 2048 px texture; the door, in the middle of the front wall at ground
  level, facing the front view.
- Export **GLB**. Keep the preview Tripo shows as a PNG next to it, and add one render from the game camera
  (about 30 degrees down, unit about 34 px tall) for the readability test.
- These budgets are proposals for the concept phase, to be fixed by the selected direction.

## Game delivery (production phase, for reference)

How a Tripo3D building becomes a file the game loads: [tripo-to-game.md](tripo-to-game.md).

The game ([open-populous3](https://github.com/ragusa87/open-populous3), `docs/specs/unit-art.md`, `assets.md`):
- Units: rigged glTF baked by the game's `unit-baker` into sprite atlases (8 directions, 30 degrees down, hard
  alpha, dark outline). Tribe-coloured parts must be a **separate material** (rendered in the magenta key and
  swapped per tribe): a Tripo texture is a single baked map, so the tribe areas must be split into their own
  material in cleanup.
- Buildings: GLB, one cell = one unit, Y up, origin on the ground at the centre, one ground-level door in the
  middle of the -Z side, the tribe
  part a material named `Tribe`; plus a timber scaffold for construction stages.
- Poses: the 39 poses the units need are in [unit-poses.md](unit-poses.md).

## Licence check (open question for the owner)

Before anything generated is shipped in the game (CC0 or LGPL), check the current terms of each tool and plan
for its outputs (ownership, commercial use, whether free-tier outputs are public or carry a licence such as
CC BY). Record the plan used in the sidecar. Until checked, generated files are concept material only.

**Tripo3D and the Nano Banana pictures of the units: Tripo Pro plan**, which includes Nano Banana (owner, 2027-01-01). What is known of the terms, from
search results of Tripo's own pages, **not read in full**:

- Paid plans: Tripo says paid users may use, modify, distribute and sell the models they make ([help page](https://www.tripo3d.ai/help/privacy-policy/can-i-use-models-commercially),
  [terms](https://www.tripo3d.ai/terms)). No credit is asked for in what was seen.
- Free plan: other rules, and Tripo's pages contradict each other. Anything made before the Pro plan started needs its own check.
- Nothing was found about pictures made with Nano Banana inside Tripo.

Still to do by the owner: read the terms page once, keep a copy with its date, and choose the licence of the game pictures.
