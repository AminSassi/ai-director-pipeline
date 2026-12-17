# Strategic Plan: never repeat the Mitnick 3D failures

Written 2026-12-18. Source: the owner's corrections on the Kevin Mitnick film and what I actually did wrong.
The intro (chunks 01–03) was praised. Everything from about chunk 04 on drifted into "AI slop".
This plan names each root cause and the strategy that removes it. Read it with `3d-audit-protocol.md` (the gates)
and `mistakes-ledger.md` (the individual mistakes).

---

## What went wrong, at the root

| # | Root cause | What it produced |
|---|---|---|
| 1 | **I traded checks for speed.** When the owner said "too long", I dropped test stills and placed chunks after one still. | Hours of renders of broken shots: floating people, hands off the cart, a card through the vault door |
| 2 | **I fixed by global substitution.** One script swapped every paper doll in 7 chunks for 3D people, without opening the shots. | Shaking "puppy" men on doll jitter, agents sunk in the floor, the same two men in every shot |
| 3 | **I guessed what each screenshot meant.** I never wrote the fault down; I applied one idea ("animate people") to all of them. | A person added behind a broken phone instead of fixing the phone |
| 4 | **I used assets blindly.** I never checked age, race, rig or clips before casting. | A bearded adult shrunk to play a 12-year-old; a Black model as Kevin; a 1979 kid with a cell phone |
| 5 | **The style drifted.** No rule kept later chunks in the intro's language. | Generic hallways with mannequins instead of the tabletop world |
| 6 | **The audit looked at the wrong things.** 48 thumbnails, judged on "empty / matches words". | Physical errors invisible until the owner watched |
| 7 | **No motif budget.** Nothing counted the red doll and red thread across chunks. | The red figure and red line in most chunks |
| 9 | **Objects modeled from imagination.** No reference photo. | A desk phone that is a box with a bar on blocks |
| 8 | **Full renders before anyone saw the idea.** Every idea went straight to a 450-frame render. | Bad ideas cost hours instead of minutes |

## Strategies

### S0. FIRST BIG RULE: real reference before any 3D object
Before modeling any object, find real-life photos of it on the internet (right era and model). Build from the photos:
silhouette, proportions, curves, parts, materials. Compare the render side by side with the photo. Never model from imagination.
(Owner, 2026-12-18, after the invented desk phone.)

### S1. Speed comes from the machine, never from skipping checks
- Two Blenders (`render.sh`), close Premiere while rendering, patch only the changed frame range.
- Never drop Gates 4–6 of the protocol to save time. If the owner says "too long", make the machine faster, not the audit thinner.

### S2. No global substitutions
- Never fix many chunks with one swap (a wrapper that replaces dolls, materials or characters everywhere).
- Every chunk is opened and re-thought on its own, from its own narration.

### S3. Write the fault before touching anything
For each owner screenshot, write one line: the chunk, the second, the exact fault ("handset floats 2 cm above the base").
Fix that fault. If the owner says the idea is bad, replace the idea; don't patch it.
Put the list in the reply so the owner can correct a misread before renders finish.

### S4. Asset inventory before casting
At project start, build a table of every model: age, sex, race, rig (arm bones? hands?), clips (walk, talk, sit, push).
A model is used only where it truly fits the real person at that moment. If nothing fits, no body.

### S5. The style bible comes from the approved intro
After the owner approves the opening chunks, write down their language in 5 lines. For Mitnick:
1. a tabletop miniature world: map, toy car standing in for Kevin, paper buildings, cork wall of real photos;
2. objects tell the story, no people;
3. the camera is always travelling: fly-throughs, push-ins, reveals through doors and walls;
4. warm practical light, deep shadows, real textures;
5. glowing 3D signs and text for names and numbers.

Every new chunk is compared to that list: "would this sit next to chunk 03?" If not, redesign.

### S6. Audit the physics, at full size, automatically
`tools/physcheck.py` on every chunk (pass-through, feet, hovering hands, declared contacts, cast).
Then full-size stills at every event frame, looked at one by one (protocol Gate 5).

### S7. Motif budget, counted
Before rendering a batch, count each signature motif (red doll, red thread, a character model, the magnifier) per chunk.
At most 1 chunk in 5 for any motif. Over budget → redesign the extra ones.

### S8. Draft before final
New ideas first render as a fast draft (half resolution, every 3rd frame) and are audited.
Only a draft that passes gets the full render. A bad idea then costs minutes, not hours.

### S9. Only verified work reaches the timeline
Placing a chunk means its final sheet and event frames were viewed. No "one test still looked fine".

### S10. Every correction becomes a rule the same day
Each correction goes into the ledger and, if it is a pattern, into this plan or the protocol.
Then push to BOTH the episode branch and `main`, because new videos start from `main`.
