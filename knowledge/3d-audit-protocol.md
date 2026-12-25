# 3D / Motion-Graphics Audit Protocol (fixed algorithm)

Make visuals look better.

Written 2026-12-18 after the Kevin Mitnick correction round (ledger M-041 to M-046).
Every 3D or motion-graphics chunk passes these gates IN ORDER. No gate is skipped to save time:
a skipped check costs the owner hours of renders.

---

## Gate 1: Concept from the words (before any code)

1. Write the chunk's narration. Under it, write ONE sentence: what the viewer sees, beat by beat (every ~3 s).
2. Style must match the film's opening chunks (for Mitnick: paper diorama, real objects, real photos, light, 3D text).
3. **No people by default.** Tell the moment with objects, machines, light, paper, photos and text.
   A 3D person is allowed only if the narration needs a body AND a model passes the cast check (Gate 2).
4. Never solve a correction by adding a character. Never paste a body into motion built for a prop (doll hops, jitters, slides).
5. Repetition caps: any one motif (red doll, red thread, the same character model) at most 1 chunk in 5. Check the last 5 chunks.

## Gate 1b: Reference photo for every object (FIRST BIG RULE)

For every 3D object in the chunk: find real photos online (right era, right model), build from them,
and compare the render side by side with the photo. No object is modeled from imagination.

## Gate 2: Cast check (only if a person is used)

| Must match the real person at that moment | Fail examples |
|---|---|
| Age | adult with a beard scaled down to play a 12-year-old |
| Race and sex | a Black model playing a white man |
| Era and props | a cell phone in 1979 |
| Rig can do the action | a model with no arm bones holding a handset; a model with no Walk clip walking |

Never scale an adult below 1.55 m. If no model fits, say so to the owner and use no body.

## Gate 3: Build rules

- Every touch is declared in the scene with `contact(a, b, t0, t1)`: hand to handle, handset to ear, card in hand, foot on pedal.
- Doors, lids and anything that swings: nothing may sit in its sweep while it moves.
- Objects that appear: they appear only after whatever they come out of is open.
- People stand on the ground: feet within 3 cm of the floor, never under it.

## Gate 4: Automatic physical check (no render needed)

```
blender -b --factory-startup -P kit/physcheck.py -- <chunk_dir> scene.py 3
```
(Copy kept in this repo at `tools/physcheck.py`.) It must report:

- **CAST:** every person confirmed against the narration
- **PASS-THROUGH:** none (objects going through each other while moving)
- **FEET:** none floating or sinking
- **HANDS HOVERING:** none (a hand 3–18 cm from a moving object it should hold)
- **DECLARED CONTACTS BROKEN:** none
- **CAMERA CLEARANCE:** ok. Run with `CAMC=.25` for city or landscape sets and the default 6 cm for tabletop sets. It flags the lens near any surface or inside a mesh (M-048).

Then render draft stills every 0.5 s across the whole chunk, not only at camera keys, and look at the sheet before the final render.

Any line in those lists is fixed and the check re-run. Proven 2026-12-18: on the old c09 it caught the vault door passing
through the password card at frame 198, and floating people, none of which showed on the thumbnail sheets.

## Gate 4b: Whole-body contact check (every scene with a character, ledger M-074)

```
python tools/contact_audit.py scene_or_character.glb [--moves Sit,Walk] [--closet closet.glb --wear Top_Tee,Bottom_Jeans,Shoes_Flats]
```
It tests the finished `.glb`, exactly what is shown: every body part, hair and garment against every object, against the rest
of the body and against the floor, in every frame. Any `FAIL` (exit code 1) is fixed at its cause and the check is run again.
**A failing move or scene is not shown to the owner.**

- Objects are nodes named `Prop_<Name>`. Each clip lists the objects it shows in `extras.props`.
- The character uses the core bone names (`thigh.L`, `forearm.R`, `head`...). Another rig needs its names added in `part()`, or nothing is tested.
- It needs one character per file. For two people together, also look at them close up and use Gate 4.
- After a change of clothes, run it again with those clothes. Garments other than the tested set first go through `tools/closet_fit.py`.
- Hair bones named `hair..1`, `hair..2` (root to tip) are also tested for shape: a bend over 60 degrees fails.
- Tucked tops are tested against the waistband, and the skin around the mouth must be tied to the head. Faults found that way: `tools/tuck.py`, `tools/facefix.py`.
- Every expression is tested separately, because moves alone do not open the mouth: `python tools/mouth.py character.glb`.
- Cloth that folds over itself in the middle of the chest or waist comes from bones being cut off at four per point: `tools/midline.py`. To see it, paint the inside of the cloth red and look at running, jogging and pushing.
- A pass covers the outfits that were run, not every possible mix of clothes. Run the outfit the story uses.
- The check cannot see gaps or torn edges. Look close up at wrists, ankles, hems and soles in every new garment.

## Gate 5: Full-size stills, looked at one by one

Render at full 1920×1080 every frame listed in `physcheck_frames.txt`, plus one frame every 3 s. Open each one at full size and answer:

1. Is every contact real (hand ON the handle, handset AT the ear and visible, card IN the hand)?
2. Is anything passing through anything?
3. Are feet on the floor?
4. Is size right against known objects (door ~2 m, bus door, payphone, desk 0.75 m)?
5. Is the cast right (age, race, era, props)?
6. Does the shot say the narration's words at that moment?
7. Is it fun to watch: something happens every ~3 s, the camera moves with purpose?
8. Would the owner's screenshot of this frame be an embarrassment?

Any "no" → fix → back to Gate 4.

## Gate 6: Render, then audit the actual video

After rendering: build the audit sheet AND re-check the Gate 5 event frames from the rendered mp4 at full size.
**Never place a chunk whose own sheet and event frames were not viewed.** "One test still looked fine" is not an audit.

## Gate 7: Owner screenshots

For each screenshot the owner sends: write down the exact fault in one line ("the handset floats above the base"),
then fix THAT fault, then run Gates 4 to 6. If the owner says the idea is bad, replace the idea from Gate 1. Do not patch it.
Log every correction in `knowledge/mistakes-ledger.md` the same session and push.
