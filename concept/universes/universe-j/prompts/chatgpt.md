# Universe J — Paperfold: prompts (ChatGPT, Nano Banana)

The direction: [../README.md](../README.md). Short prompts, buildings first, then iterate in the **same conversation**
one change per message ([generation-pipeline.md](../../../../specifications/generation-pipeline.md) "Short prompts").

### `j.buildings.short`
- **Shows:** the buildings alone and their hard rules; new conversation, nothing attached; 16:9
- **Prompt:**

  ```
  Isometric video game view, stylised 3D. Buildings only, no people. A world made entirely of folded and cut paper and card, like a pop-up book: paper hills with visible creases, trees with layered cut-paper crowns, a river of wavy pale paper strips, soft matte paper colours, crisp folded edges.
  Buildings, all folded from paper and card: three family homes of growing size (small, medium, large), a warrior hall, a temple (the largest building), a guard tower, a boat hut on the river bank with a short jetty and a folded paper boat, the vault of knowledge (an ancient paper pyramid), four totems each with open ground around it, and a sacred site ringed by exactly eight standing stones.
  Rules for every building: it stands directly on the ground, no stairs, steps, platforms, legs or stilts; exactly one door, at ground level, in the middle of its front wall, open ground in front of it; a blue banner on it, and no other blue anywhere.
  ```

### `j.buildings.fix`
- **Shows:** v01's fixes, as a follow-up in its ChatGPT conversation
- **Prompt:**

  ```
  Same village, new version with these changes only: no real-world buildings: the homes as small folded paper domes and fans in three growing sizes, not cottages with windows; the temple a tall pleated paper fan-dome, not a Greek temple with columns; every building with exactly one door; the four totems as stacks of folded paper shapes, no carved faces; exactly eight standing stones in a ring around an empty centre, all facing it; no mark or logo in the corners. Keep the paper look, the river, the boat hut and everything else.
  ```

- **Check:** invented paper shapes, no cottages or columns; one door each; faceless totems; eight stones in a ring;
  no corner mark.

### `j.buildings.simple`
- **Shows:** J's paper world with uniform, simple buildings (the quality the owner liked in J2 v01); a follow-up in
  J v01's conversation, after or instead of `j.buildings.fix`
- **Prompt:**

  ```
  Same paper world, change only the buildings, and add any that are missing so there are: three family huts of growing size, a temple (the largest, where preachers train), a warrior training hut, a fire warrior training hut, a spy training hut, a guard tower, a boat hut by the river with a paper boat, a balloon hut with a paper balloon, the paper pyramid vault, four faceless totems, and exactly eight standing stones in a ring. Every building folded from the same plain cream card, one colour and one material for all, simple folded forms with no painted details, each building with its own distinct shape so it can be told apart from the others, windows allowed, exactly one door each at ground level in the middle of the front. The only colour on the buildings is a blue paper banner. Keep the paper terrain, the river and everything else.
  ```

- **Check:** every building present (the full list in generation-pipeline.md "The full building list"); all one
  colour and material; simple forms, but every building its own shape (homes, the four training buildings, tower,
  boat and balloon huts, vault: none alike); blue only on banners; the paper terrain kept.
  No example shapes are named on purpose (owner): a short list of shapes would make the buildings alike and leave
  them no identity. Windows are allowed.

### `j.buildings.full`
- **Shows:** J's all-paper world with every building, uniform and simple (the owner's choices after J2 v01); new
  conversation, nothing attached; 16:9
- **Prompt:**

  ```
  Isometric video game view, stylised 3D. Buildings only, no people. A world made entirely of folded and cut paper and card, like a pop-up book: paper hills with visible creases, trees with layered cut-paper crowns, a river and a sea of wavy pale paper strips, soft matte paper colours, crisp folded edges.
  Buildings: three family huts of growing size (small, medium, large), a temple (the largest building, where preachers train), a warrior training hut, a fire warrior training hut, a spy training hut, a guard tower, a boat hut on the river bank with a short jetty and a paper boat, a balloon hut with a paper balloon tethered beside it, the vault of knowledge (an ancient paper pyramid), four totems of stacked folded paper with no faces, each with open ground around it, and a ring of exactly eight paper standing stones around an empty centre, all facing it.
  Every building is folded from the same plain cream card: one colour and one material for all, simple folded forms with no painted details, each building its own distinct shape so it can be told apart from the others, invented, not copied from real architecture (no cottages, no columns, no castle battlements). Windows are allowed.
  Rules for every building: it stands directly on the ground, no stairs, steps, platforms, legs or stilts; exactly one door, at ground level, in the middle of its front wall, open ground in front of it; no fences; a blue paper banner on it, the only colour on the buildings, and no other blue anywhere. No mark or logo in the corners.
  ```

- **Check:** every building present (count them: 3 huts, temple, 3 training huts, tower, boat and balloon huts,
  vault, 4 totems, 8 stones); all in one cream card; each its own shape, none real-world; one door each, no steps;
  blue only on banners; no corner mark.

### `j.buildings.roles`
- **Shows:** v02's fix, as a follow-up in its ChatGPT conversation: each building given an identity by its role
- **Prompt:**

  ```
  Same paper world and layout, change only the buildings so each one looks completely different and its silhouette tells what it is for. Keep them all in the same cream card. No two may share a body shape, roof, window pattern or banner position:
  - the three family huts: low, rounded and soft, growing from one to three linked rooms;
  - the temple, where preachers train: the tallest, reaching upward, open and welcoming at its front;
  - the warrior training hut: low, wide, heavy and closed, like a shield;
  - the fire warrior training hut: sharp folds rising like flames, a smoke opening on top (sent as is; since v05 no roof opening: only the balloon hut is open at the top);
  - the spy training hut: narrow, half hidden, slanted and secretive, few windows;
  - the guard tower: tall and slim with a lookout at the top;
  - the boat hut: long and open toward the water, like an upturned hull;
  - the balloon hut: an open frame or ring holding its balloon above (sent as is; since v04 the balloon hut is roofless, open to the sky);
  - only one vault of knowledge, the paper pyramid: remove the second pyramid.
  Keep one door each at ground level in the middle of the front, the banners, the totems, the eight stones and everything else.
  ```

- **Check:** no two buildings alike; each reads as its role; one pyramid; the rest of v02 kept.

### `j.buildings.roles.fix` (next, follow-ups in v03's conversation, one message each; the temple's pointed shape is kept, owner)

  ```
  Same image, change only the balloon hut: no balloon on it; give it a wide, flat, empty top (a broad folded cradle or ring) where a whole balloon can land and sit later. Keep its door at ground level in the middle of the front, and keep everything else.
  ```

  ```
  Same image, change only this: remove the low slanted house right of the centre, leave open grass there. Keep everything else.
  ```

  ```
  Same image, change only the banners: put each building's blue banner in a different place that suits its shape (on the roof, a side, a pole, the top). Keep everything else.
  ```

### `j.buildings.balloon-open` (next, a follow-up in v04's conversation, before the people)

  ```
  Same image, change only the balloon hut: no roof at all, a round folded paper workshop open to the sky, its inside visible from above, empty; keep its door at ground level in the middle of the front. Keep everything else.
  ```

### `j.buildings.pyro-closed` (next, a follow-up in v05's conversation, before the people)

  ```
  Same image, change only the fire warrior training hut: close its top, no hole or opening in its roof; keep its flame-like folds and its door. Only the balloon hut stays open to the sky. Keep everything else.
  ```

### `j.buildings.symbols` (after `j.buildings.pyro-closed`, a follow-up in the same conversation)

  ```
  Same image, change only the banners of the four training buildings: each blue banner carries its unit's sign, in a lighter tone of the banner: an open eye on the spy training hut, a flame on the fire warrior training hut, an open hand with rays on the temple, a club crossed with a round shield on the warrior training hut. No other signs on any building. Keep everything else.
  ```

### `j.people.add` (after the fixes, a follow-up in the same conversation)
- **Shows:** the people added to the finished buildings board
- **Prompt:**

  ```
  Same image, add people folded from paper, in the same cream card, adult proportions: about twelve braves, some carrying cut paper logs; one warrior with a folded shield; one fire warrior with empty hands and a paper flame between them, no weapon; one preacher in a long robe, arms open; one spy, slim and hooded; and the shaman: a young woman, the tallest and most distinctive, with a half-mask over her eyes and nose that leaves her mouth and chin visible, and tall upright paper feathers. Each of these wears a blue paper sash, their only blue. Add three wild people with no blue at the edge of the forest. No food, no tools but the logs, no other weapons. Keep the buildings and everything else.
  ```

- **Check:** six kinds told apart by silhouette; the shaman young, feminine, half-mask (mouth and chin visible),
  upright feathers; blue sash on everyone but the wild people; the fire warrior unarmed; buildings unchanged.

## J2 — paper buildings on a real terrain

The variant in [../README.md](../README.md) "J2". A **new conversation**: a follow-up in J's would keep its paper
ground and layout.

### `j2.buildings.short`
- **Shows:** paper-craft buildings on a terrain rendered normally; new conversation, nothing attached; 16:9
- **Prompt:**

  ```
  Isometric video game view, stylised 3D. Buildings only, no people. The land is an ordinary rendered game terrain, not paper: green grass, brown earth, grey rock, sand banks, a blue-green river and a sea. Only the buildings are made of paper: folded and cut card with crisp creases, soft matte paper colours, like pop-up models placed on the land.
  Buildings, all folded paper shapes, none copied from real architecture: three family homes of growing size (a small folded dome, a larger fan of folds, a large pleated dome), a warrior hall, a temple (the largest building, a tall pleated fan-dome, no columns), a guard tower (a solid folded tower, its door at its foot), a boat hut on the river bank with a short jetty and a folded paper boat, the vault of knowledge (a paper pyramid), four totems of stacked folded shapes with no faces, each on open ground, and a ring of exactly eight paper standing stones around an empty centre, all facing it.
  Rules for every building: it stands directly on the ground, no stairs, steps, platforms, legs or stilts; exactly one door, at ground level, in the middle of its front wall, open ground in front of it; no windows; a blue paper banner on it, and no other blue on the buildings. No mark or logo in the corners.
  ```

- **Check:** the terrain not paper (no creases or paper strips on land or water); every building paper, folded, no
  cottages, columns or windows; one door each; faceless totems; eight stones in a ring; blue only on banners.

### `j2.buildings.fix` (not sent: the owner prefers J; kept in case J2 is reopened)

  ```
  Same image, change only this: the guard tower with a plain folded top, no battlements. Keep everything else.
  ```

  ```
  Same image, change only this: the boat hut as a folded paper shape like the homes, not a house with a gabled roof. Keep everything else.
  ```

  ```
  Same image, change only this: exactly eight standing stones, no more, in a circle around an empty centre. Keep everything else.
  ```

