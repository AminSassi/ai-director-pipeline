# MISTAKES LEDGER: read this FIRST, every session

Each entry is a mistake the agent made that the owner had to correct. **Never repeat one.**
The standing rule is #49 in `critical-rules.md`: whenever the owner corrects something, add an entry here IN THE SAME SESSION and push it, without being asked.

Format: **M-NNN · date · project.** What went wrong → the rule from now on → how to check it.

---

## A · Audio and voice-over

**M-001 · 2026-12-12 · SilkRoad.** Moving the narrator from A1 to A5 left a stray source out-point (5:45) on the VO project item. Every piece after 9:36 played the wrong, repeated words. I reported "done" without listening, and the owner found it twice ("captions not synced", then "you repeated a VO").
→ After ANY move, copy, rebuild or shift of the narrator, clear the project item's in/out points (`clearInPoint/clearOutPoint`). Then **export the narrator track and transcribe the whole thing** against the script: 0 mismatches and 0 repeated 6-word runs, before saying it is done.
→ Answer honestly when asked "did you delete anything?". Say "copies placed, originals removed; Ctrl+Z restores", not "just moved".

**M-002 · 2026-12-11 · SilkRoad.** Footage joins (N2, F1, F2) clipped words, and narrator cuts landed mid-word because I trusted the SRT.
→ Cut only in measured word gaps (faster-whisper word times plus a 10 ms RMS minimum). Re-transcribe the result to confirm (Rule #48a/b).

**M-003 · 2026-12-11 · SilkRoad.** I told the owner the SRT drift was about 1 s, but I hadn't measured it (the median was −0.02 s).
→ Never state a number I haven't measured. Measure first, then report.

**M-004 · SilkRoad.** I put AI clip audio and music levels where the owner had to fix them by hand (AI clip voice → −25 dB).
→ The defaults for the user's AI clip audio: −25 dB on its own track. Music sits under the VO (around −18 dB) and pauses for footage.

## B · Real footage (TV breaks)

**M-005 · 2026-12-12 · SilkRoad.** N1 looked small because the source was 640×480 with the film letterboxed inside, and I placed it uncropped.
→ Run `cropdetect` on EVERY footage source and crop off the black bars, so the footage fills the TV screen and the full frame.

**M-006 · 2026-12-12 · SilkRoad.** N2 ran 40 s. The owner said "end it here, no need to make it that long".
→ Keep each break short: end the footage on the payoff line or card (often 15–25 s). Don't play the whole report.

## C · Motion-graphics scenes

**M-007 · 2026-12-12 · SilkRoad.** The owner called chunks 9, 14 and 22 "so bad, bad concept to watch": they were flat cards, labels and abstract props.
→ Every beat of the VO is a **physical working prop doing the action** (a shutter slams, coins drop through a trapdoor, a split-flap board flips the name, a keycard turns the LED green), filmed by a moving camera. No standalone text cards.
→ Before rendering, render a **stills contact sheet** (`sheet.sh`) and audit it for these, all found on SilkRoad:
  - objects floating above the desk (the coin);
  - props passing through each other (mask through the nameplate, mask straps through the lid);
  - old floor labels piling up under new ones (lift the old label when the next one drops);
  - unreadable cards washed out by the light;
  - a prop that reads as a blob (the flat red mask → stand it up, bigger).

**M-008 · FTX / Insolvent (earlier).** Rejected: slam words, stamps, cracks, phones, calendars, plinth rows, labelled boxes, flat infographics, repetitive layouts.
→ Use 3D camera moves, orbit cameras, match cuts and physical metaphors (see the motion-workflows repo, doc 25, and Rule #38).

## D · Premiere timeline safety

**M-009 · 2026-12-12 · SilkRoad.** A full MAIN rebuild clears every plan-owned track, and V1 now holds the owner's 22 AI clips.
→ Once the owner has put their own clips on a track, **never run a full rebuild**. Patch in place: swap the clip at the same start, shift later clips on ALL tracks (moving left in ascending start order, moving right in descending order), and make a backup sequence first. Then compare every clip with the plan.

**M-010 · SilkRoad.** Premiere caches media by path, so a re-render saved under the same name kept showing the old frames.
→ Every re-render gets a new versioned filename (`_v2`, `_v3`, …).

**M-011 · SilkRoad.** After timing shifts, a caption sat over footage.
→ After ANY shift, re-map the captions by the same shift and check: 0 captions over footage (apart from the TV lead-in) and 0 overlaps.

**M-012 · 2026-12-11/12.** "Premiere not connected": two Claude sessions each start the bridge, and the other one held port 8097.
→ Check who owns port 8097. Stop the other session's `server.js` only when the owner asks. Mine is the one under my own claude.exe parent chain.

**M-013 · 2026-12-12.** Shifting 1000+ clips outlasts the bridge timeout.
→ A timeout does not mean it failed. Re-query until the clip counts settle. Never re-run the move blindly, or it will be applied twice.

## E · Finishing and branding

**M-014 · 2026-12-12 · SilkRoad.** I didn't apply the disclaimer, logo and subscribe until the owner asked ("as we usually do").
→ Apply the channel finishing pass at the end of EVERY video, unasked: captions, the logo top-right at 17 % opacity from 0:00, and the keyed subscribe animation on each VO "subscribe" line. **NO disclaimer (client rule, 2026-12-18, see M-057): the video starts directly on chunk 1.**
  - Check the publish pack for the channel (SilkRoad = VERION).
  - Method and asset table: motion-workflows `docs/29-channel-finishing-pass.md`.

**M-015 · 2026-12-12.** Ultra Key added through the scripting API did not key (the default key colour was wrong).
→ Set Key Color to the sampled green (RGB 10,254,0 for Verion and Insolvent), then check with a frame export.

## F · Prompts and repos

**M-016 · SilkRoad.** Real names nearly went into the Flow and Grok prompts.
→ Never put real names in image or video prompts. Use role tags (@FOUNDER, @SITE_ADMIN …).

**M-017 · 2026-12-11.** I pushed the SilkRoad director work only to after-effects-motion-workflows. The owner was upset: director rules belong in THIS repo.
→ Director rules, mistakes and episode artifacts go here. Code and how-tos go in motion-workflows. Link the two.

**M-018 · YouTube metadata (earlier).** `<` and `>` in titles and descriptions break uploads.
→ Never use chevrons in metadata; use → instead. `grep [<>]` must return 0. Ship 2 thumbnail prompts with every metadata file.

**M-019 · general (earlier).** The edit had boring silences and dead air.
→ Tighten VO pauses before staging, and cut dead air from finished renders.

**M-020 · general (earlier).** I placed files in Premiere before QA-ing the encoded file.
→ Do a full QA of the encoded file (frame count, a contact sheet, audio) before anything goes on the timeline.

## G · Audit method

**M-021 · 2026-12-12 · SilkRoad chunk 59.** The "US government auctioned the Bitcoin" beat shipped as a brown box with a sticker. The gavel was a tiny flat stick, coins lay loose on the floor, there were no bidders, and the label was cut off under the caption. The owner asked "wtf is that and how did it pass your audit". It passed because my audit only checked "frame count OK, prop rendered, text readable", never whether the shot SAYS the VO line.
→ **The 1-second test, on every beat:** look at the still with the VO line beside it and ask whether a stranger names the action in one second (auction = bidders raise paddles + gavel strikes + lot is sold). If the prop could be mistaken for a box, it fails.
→ Audit stills **with the captions on**: the lower third (y > 0.8 of the frame) is caption territory. No label or key action goes there, and nothing gets cut by the frame edge.
→ Hero props must read in size: a gavel, key or keycard fills at least 1/6 of the frame at its moment, and is held up or moving, never lying flat.
→ This applies to OLD scenes too: when re-auditing a video, re-check every chunk with this test, not only the ones just rebuilt.

## H · Export and delivery

**M-022 · 2026-12-12 · SilkRoad Long export (self-caught).** The first full export (`exportAsMediaDirect`) gave a file with the right duration, but its video stopped decoding at about 87 s ("Invalid NAL unit size"). The Media Encoder retry died at 3:07 with "Bad allocation while creating disk aligned video frame". The real cause: drive C: had 0 MB free (Premiere 13 GB RAM plus 19 GB of render copies on C:).
→ Before any long export, check free disk space on the target AND the temp drive (`df -h`). Export to D:, not to the Desktop on C:.
→ For a 20+ min sequence, export in 3-minute ENCODE_IN_TO_OUT segments, check that each frame count is exactly 5400, then join them with ffmpeg: video by stream copy, audio through the concat filter re-encoded to AAC 320k (no clicks at the joins).
→ A correct duration in ffprobe proves NOTHING. Count the packets (`-count_packets`) and do a full `-f null` decode. Both must be clean before calling a file delivered.

**M-023 · 2026-12-12 · SilkRoad Short (owner asked "are both good to go?").** I called the 9:16 Short ready, but a plain centre crop cut the labels off every motion-graphics shot ("ENCRYPTE…", "…ARED DER-YEGHIAYAN"). One caption group also ran across a sentence end ("CALLED BELLO IT").
→ For 9:16 cuts of a 16:9 video, map every span first: **live-action clips = full-screen crop; motion graphics / text = the whole 16:9 frame centred over a blurred, darkened copy of itself.** Captions sit in the blur band below the frame.
→ Audit the WHOLE Short on a contact sheet (one frame every 4 s) before saying it's ready, not 4 spot frames.
→ Caption groups never cross a sentence end.
→ ffmpeg `scale=-2` can leave a sample aspect like 5120:5121; Premiere then reads the clip at 0.56 PAR and squeezes it. Add `setsar=1` to the filter chain, or set the clip's interpretation to PAR 1.0 before exporting.

**M-024 · 2026-12-12 · SilkRoad chunks 9 / 14 / 22 (owner: "BRO WHAT THE HELL IS THIS… the chunks I told you to correct, you didn't correct").** My "rebuilds" swapped one basic idea for another basic idea built from primitives: the Tor onion was two smooth orange half-spheres around a floating laptop. Chunk 14 used a black capsule as a money bag. Chunk 22 was a plain glass box of coins. I never ran the M-021 1-second test on my OWN rebuilds, then rendered the full video to the Desktop and called it ready. The owner found it while preparing to upload.
→ A rebuild counts only if a stranger names the object instantly. Primitives (spheres, capsules, plain boxes) are not props. Model the real object's detail (onion = layered skins, root tuft, papery peel, cut rings), or use a real asset / real footage.
→ Never deliver a final render the owner hasn't reviewed in Premiere. Workflow: fix → put on MAIN → owner watches in Premiere → owner says render → render.
→ Before saying "done", re-audit every chunk the owner flagged, from the CURRENT timeline, at 1.5 s intervals.

**M-025 · SUPERSEDED by M-057 (2026-12-18).** The opening disclaimer is gone for good, so there is no +3.2 s shift. The music simply starts at 0:00 with the VO and picture.

## I · Tutorials (JustTheFix, Claude-Tutorials-Skill)

**M-026 · 2026-12-14 · Canva Cora tutorial (owner: "the 5 parts text file, don't give me like that… give me the full raw voiceover so I can copy paste it").** I handed over the voiceover split into parts with "Part 1 / Part 2…" headings, so the owner would have had to strip the titles before pasting into ElevenLabs.
→ Deliver the voiceover as ONE paste-ready raw text (VOICEOVER_FULL.txt): no part headings, no stage notes, nothing to delete. Keep the 4-part split for myself (internal file / cut at the "Step" lines after transcription).
→ Check: open the file and confirm the first and last lines are spoken words and there is not a single "Part" heading in it.

**M-027 · 2026-12-14 · Canva Cora tutorial (owner: "where did you create the folder with everything we need in it?").** I wrote the script, fact sheet and voiceover into the app's temporary session folder instead of the usual tutorial folder.
→ Every tutorial lives in `Desktop\<Tool> Tutorial\` from the first file: script, VOICEOVER_FULL.txt, fact sheet, the README OBS guide, later `edit\` (kit, rec, Rendered_Scenes), metadata and thumbnail prompts. Create it before writing anything.
→ Check: every path I give the owner starts with `Desktop\<Tool> Tutorial\`.

**M-028 · 2026-12-14 · Canva Cora tutorial (owner: "where is the usual recording step by step guide… did you read how we usually do it in the git repo?").** I gave a recording checklist inside the fact sheet instead of the channel's usual standalone OBS step-by-step guide.
→ Pre-production always ships `README - <Tool> Tutorial (OBS Recording Guide).txt`: OBS setup, then numbered shots in recording order matched to the VO lines, what to click, what to say on screen, and the privacy traps (name greeting, avatar, e-mail, bookmarks, script window). Pull Claude-Tutorials-Skill first and follow its docs (01 pre-production, 06 formats, 10 value-over-features).
→ Check: the tutorial folder has script + VOICEOVER_FULL + fact sheet + README OBS guide before I say pre-production is done.

**M-029 · 2026-12-14 · Canva Cora tutorial (owner: "bro its open and connected").** I told the owner I was "still waiting on Premiere" without testing the connection, while Premiere was open and the MCP bridge was connected.
→ Never report an app as not ready from memory or an old failure: call the Premiere MCP (get_project_info / get_sequences) first and report what it returns. If it truly fails, follow the one-connector rule (another session holding port 8097).
→ Check: any "waiting on Premiere" message must quote the actual tool error from this turn.

**M-030 · 2026-12-16 · WizTree tutorial, SHORT (owner: "you didn't put everything in a folder. You just gave me the script").** Repeat of M-027. I wrote three script versions in chat without opening the tutorial repo or this ledger first. The folder rule was only written under LONG in docs/01, so nothing covered SHORT. The chat script also missed the SHORT word count and didn't say that WizTree has a permanent delete option.
→ When the owner picks a tutorial idea, read this ledger and Claude-Tutorials-Skill BEFORE writing a line, then create `Desktop\<Tool> Tutorial\`. The rule is now SKILL.md Step 0.2, for SHORT and LONG.
→ Read the tool's licence during the test, before the script.
→ Check: list the folder and confirm the 6 files + logo before saying pre-production is done.

**M-031 · 2026-12-16 · WizTree tutorial (owner: "this part in guide always make it yourself, don't tell me to do it in all videos").** The OBS guide opened with a "BEFORE YOU START" list telling the owner to make a 5 GB junk video and duplicate files. They couldn't, and I could do it in one command.
→ Claude does all the recording prep (demo files, sample text, test folders, clean state) before handing over the guide. The guide opens with "ALREADY DONE FOR YOU", then Recording 1.
→ Only what I truly can't do goes to the owner, as a step inside the recording that needs it.
→ Check: search the README for "BEFORE YOU START" = 0 hits, and every demo file it names exists on the PC.

**M-032 · 2026-12-16 · WizTree tutorial (owner: "Cut the wrong words").** Two voiceover lines didn't match the screen: "about seven seconds" (the app says 2.55 s) and "pick the delete that says Recycle Bin, not the other one" (the right-click menu has a single Delete). I took the time from a command-line test and the menu wording without seeing it in the app, then the owner paid for the voice.
→ Any number, button name or menu wording in the VO must be read off the real app window before the voice is generated. If it can't be checked, write the line without it.
→ Check: for each VO line that names a button, menu or number, the fact sheet says where it was seen on screen.

**M-033 · 2026-12-16 · JustTheFix, choosing the next topic (owner: "bro you didnt check my channel videos ? i already did that tool").** I pitched Stirling PDF, which the channel already covers. I only looked at the tutorial folders on the PC, and those hold just the latest videos.
→ Before pitching any idea, read the full upload list of the owner's channel (videos and Shorts), then compare every candidate, main pick and backups, against it. Local folders and memory are not the channel.
→ If the list can't be read, say so and ask for it. Don't pitch from a partial list.
→ Check: the pitch says how many uploads were compared and that the tool is in none of their titles.

**M-034 · 2026-12-16 · Argus tutorial, SHORT (owner: "bro no need to test lets do that folder").** After the owner picked the tool I gave them a 15-minute test to run first. They had already refused the same kind of test on the Handy video.
→ Once a tool is picked, build the full `Desktop\<Tool> Tutorial\` folder straight away. No separate test step for the owner.
→ The recordings are the test: record first, voice after. Put the "tell me if this looks different" checks inside the recording steps, and take button names from the app's own text files for that version.
→ Check: the first delivery after a pick is the finished folder, and the fact sheet says what hasn't been seen live.

**M-035 · 2026-12-16 · Kevin Mitnick, Verion (owner: "BRO NO this is the script dont change it").** I fact-edited and compressed the script down to 1,424 words for a new voiceover, while the owner's script was final and its voiceover was already recorded (16:36).
→ At the Channel Gate, also ask: "Is this script final, and is the voiceover already recorded?" If yes, skip Phases 0 to 0.4 and work from the recording.
→ Once a recorded VO or its SRT arrives, it IS the script. Never edit, compress or re-time it. Report fact problems in one short list, and handle them only in the visuals.
→ Check: every narration line used in routing and prompts is copied word for word from the owner's SRT.

**M-036 · 2026-12-16 · Kevin Mitnick, Verion (owner: "leave ai cinematic videos aside they are the last thing").** Told to start chunk 1, I wrote its AI video prompt first, because chunk 1 was routed as an AI clip.
→ Production order: motion graphics and 3D scenes first, AI cinematic prompts last. The owner generates the AI clips at the end.
→ "Start chunk N" means the first motion-graphics or 3D chunk from N onward. Skip AI chunks and leave their full 15 s gap on the timeline.
→ Check: no AI prompt is delivered until every motion-graphics and 3D chunk is approved, unless the owner asks for one.

**M-037 · 2026-12-16 · Kevin Mitnick, Verion (owner: "I found some mistakes ... I wonder how they passed the audit").** Chunks were passed after looking at 20 thumbnails of 400 px each plus an automatic check for black frames, jumps and length. That missed a cutout with its head sliced off, a light on an empty part of the map, and a cord swinging across the lens.
→ Audit every finished chunk on 48 frames at 640 px with the time burned in (`audit.py`), BEFORE placing it. Look for: contact and clipping, cut-off heads and text, what the light is on, near-black or empty moments, objects crossing the lens, shots that stop moving.
→ Fix only the bad frames with `patch.sh` (frame range), never the whole chunk unless the fault runs through all of it. Owner fixes go ahead of the queue.
→ Check: each chunk has a written list of findings, or "none", before it goes into Premiere. Say plainly that sound was not judged by ear.

**M-038 · 2026-12-17 · client UGC ad (owner: "see the premiere pro timeline first", then "Intro first").** Asked to fix mistakes in an open timeline, I started rebuilding the whole ad (B-roll, captions) before going through the owner's timeline with them.
→ A "check and fix" job starts with the open timeline: list its mistakes with timecodes, agree the scope, then build. Do the intro first, then the rest once the style is approved.
→ Check: the owner has seen a timecoded mistake list before any new asset is made.

**M-039 · 2026-12-17 · client UGC ad (owner: "stuff coming out behind me ... seems premium", "remove the bg music it sucks", "scratches on the outline").** I removed the behind-the-body effect because the old version was unreadable, added music nobody asked for, and shipped captions with spiky outlines.
→ Fix a broken effect, don't delete it. On talking heads, watches, logos and giant words come out from behind the speaker (body mask on top), placed so they still read.
→ No background music on a UGC ad unless the owner asks.
→ Arabic caption outlines use a round ring of shadows, never `-webkit-text-stroke`.
→ Check: zoom one caption to full size and look at its outline before rendering them all.

**M-040 · 2026-12-17 · client UGC ad (owner: "this shot sucks so bad and not in its right place").** To add wrist shots, I used a 0.6 s moment where the arm moves out of frame and the watch is half cut off, over the word "أكيد", which has nothing to do with the watch.
→ An inserted shot must show the product whole and steady for its full length, and sit on words it illustrates (the watch arriving, "what I liked most", "nice").
→ Check: before placing a shot, look at its first, middle and last frame at full size. If the product is cropped or moving out of frame on any of them, don't use it.

**M-041 · 2026-12-17 · Kevin Mitnick, Verion (owner: "you overused a lot that red figure and that red line").** Chunk 1's approved red thread and red paper doll became the answer for every chunk. Ropes threaded through ID badges, safes and hearts, ropes curled into question marks and spirals, and the doll stood or lay in most shots, so the film looked like one idea repeated.
→ An approved look sets the world: the desk, the board, the lighting and the materials. It does not set a prop that must appear in every shot. The red thread is a callback for key turns only, at most about one chunk in five. The doll appears only when Mitnick has to be on screen and no better stand-in exists.
→ Each chunk needs its own central object or action taken from its narration line (the payphone being dialled, the bus ride, the manuals being carried out), not a symbol tied to it with rope.
→ Check: before writing a scene, count the thread and doll appearances in the last 5 chunks. If either is in 2 or more, this chunk uses neither.

**M-042 · 2026-12-17 · Kevin Mitnick, Verion (owner: "the 3d characters you used why you didnt animate them properly").** The rigged people (Frank, Jake, Ivan, Marina, Military_Survivalist, which come with Idle, Walk, Talk and Phone_Talk clips) were imported by `char()`, which bakes them into frozen meshes. They stood stiff in T-like poses or slid across the floor.
→ A human on screen is always animated: import with the armature, play the matching clip (Idle when standing, Walk with feet matched to the move speed, Talk when speaking, Phone_Talk on a phone), and loop it across the chunk.
→ Check: on the audit sheet, every person changes pose between frames, and walking feet don't slide against the floor.

**M-043 · 2026-12-17 · Kevin Mitnick, Verion (owner's screenshots of chunks 04–17).** Shots passed the audit because nothing was broken, even though they were dull: a dark payphone with nothing happening, a plain padlock, a red phone floating on the desk, two meaningless discs in the DEC hall, a white cabinet hung with silver rings, a doll lying on a couch.
→ The audit also judges the idea. Each sheet must show a clear action that a viewer could describe from the frames, and something must happen in every 3 seconds. A prop that just sits there, lit or unlit, fails.
→ Check: write one sentence per chunk on what the viewer sees happening. If it's "an object sits there" or "a rope moves", redesign before rendering.

### M-044 (2026-12-18) — Audit thumbnails hid physical errors; chunks placed unaudited
Owner caught: floating caller with a handset through his head (04), a cart moving with no hands on it (10), the password card passing through the opening vault door (09), and characters far too small next to the bus and phone (06, 04). They passed because the audit was 48 small thumbnails, judged only on "empty / broken / matches words", and several chunks (10, 12, 13, 14, 08 v3, 04 v4) were placed after one still or no sheet at all.
**Rule:** before any render, render FULL-SIZE stills at every contact, collision and scale moment (hands on what they move, feet on floor, doors and objects not passing through each other, size against bus/door/phone) and look at each one. No chunk is placed without its own full audit sheet viewed.

### M-045 (2026-12-18) — Fix what the screenshot shows; do not add 3D people
Owner sent screenshots of specific faults (desk phone handset floating, vault door through the card). I answered almost every one by putting an animated 3D person in the shot, even behind the phone. **Rule:** for each screenshot, write down the exact fault first and fix that object or idea. Add a person only when the narration needs one.

### M-046 (2026-12-18) — Cast the character the story describes
A bearded adult (Jake) was scaled down to play 12-year-old Kevin; Frank (a young Black man) was used as Kevin, who was white. **Rule:** match age, race, era and props (no cell phones in the 1970s–90s) to the real person at that moment. Never shrink an adult into a child. If no fitting model exists, say so and tell the moment without a body (objects, hands, shadows, real photos).

### M-047 (2026-12-18) — 3D objects invented from imagination look awful
Owner, on the rebuilt desk phone: a box with a bar on two blocks is lazy and ugly. **FIRST BIG RULE for every 3D object:**
before modeling, search the internet for real photos of that exact object (right era, right model, e.g. a 1970s
Western Electric 2500 touch-tone desk phone), study them (proportions, curves, parts, materials, how parts connect),
and build the 3D object FROM THE PHOTO: correct silhouette, rounded forms, real details, real materials.
Fit it to the video's context and animation, but it must be finished and well made, never a guess.
Check the render side by side with the reference photo before using it.

**M-041 · 2026-12-18 · client UGC ad, video 2 (owner: "That's not my video. That's the raw footage ... The real video is here").** The owner said the talking shots were on his Premiere timeline. Premiere wasn't reachable, so I started transcribing the raw camera files (IMG_0814/0815, 11 min with errors) instead of his cleaned edit.
→ When the owner says the material is on his timeline or in an edited file, work only from that. Raw camera files are a last resort, and only after asking.
→ If Premiere is blocked, ask which file the timeline uses. Don't guess from the camera folder.
→ Check: the first transcript of an episode names its source file, and that file is the one on the owner's timeline.

**M-042 · 2026-12-18 · client UGC ad, video 2 (owner: "this wrong يفسدو فيسع", "the app i mean the smartwatch app in phone is bad not in smartwatch").** An ASR guess ("في ساعة") went into a caption, and I drew the frozen app on the watch screen when he meant the companion app on the phone.
→ Tunisian words the ASR splits or "corrects" into standard Arabic (فيسع = quickly) get flagged for the owner, not silently written in standard form.
→ Before animating a claim, settle WHERE it happens (phone app vs watch, strap vs screen) from the script's meaning. If it's unclear, show it on the device the viewer knows: the "application" is the phone app.
→ Check: list each animated claim with its device in the audit before rendering.

**M-043 · 2026-12-18 · client UGC ad, video 2 part 2 (owner: "كشيت → كي جيت", then "dont rexport the full part bro just fix it").** The ASR merged the Tunisian "كي جيت" (when I came to) into one wrong word, "كشيت", and I put it in a caption. This is the same kind of mistake as M-042. When fixing it, I started a full re-export the owner didn't want.
→ Before rendering, read every caption word aloud as Tunisian. Any word that isn't a real word (كشيت) is an ASR merge: split it or flag it to the owner.
→ A small fix means re-rendering only the overlay and swapping it on the timeline. Don't re-export the video unless the owner asks.
→ Check: the caption list is sent to the owner, or checked word by word against the audio, before the caption render.

**M-048 · 2026-12-18 · Mitnick c04 v5 (found by my own video audit, before the owner saw it).** The camera grazed a mountain, rocks, rooftops and a banner (1.6 cm from a surface at 11.4 s). Physcheck only tested objects against objects, and the stills were sampled at camera keys, so the fly-throughs between keys were never seen.
→ The camera is an object too. physcheck now has a CAMERA CLEARANCE test: rays in 15 directions from the lens on every 3rd frame, flagging anything nearer than `CAMC` (env var, default 6 cm; use 25 cm for city-scale sets) and lens-inside-a-closed-mesh.
→ Draft stills go every 0.5 s across the WHOLE chunk (not only at keys) before the final render. Then audit the rendered mp4 sheet; it showed what the stills missed.
→ Check: physcheck CAMERA CLEARANCE "ok" at the set's scale, plus a 0.5 s draft sheet, before any final render.

**M-049 · 2026-12-18 · Mitnick c04.** The mountain was a heightfield whose skin ramped down to zero across the tunnel mouth, so a sheet of "mountain" sat inside the tunnel entrance where the camera flies.
→ A terrain that covers a tunnel, door or arch must leave a hole there (skip those faces) or stay above it. Never let a generated surface run through a path the camera or an object travels.

**M-050 · 2026-12-18 · Mitnick c05.** physcheck crashed because the scene reused the kit's global name `CT`.
→ Kit globals get long, unique names (`CONTACTS`). A checker that crashes is a failed gate, not a skipped one.

**M-051 · 2026-12-18 · Mitnick c06/c08.** Booleans: a cutter with inverted winding produced a hollow bus with no inside faces, and un-hiding a parent's children also showed its hidden boolean cutters (black diamonds on the key).
→ After every boolean, count the inside faces. When showing a prop, show only children that are not cutters.

**M-044 · 2026-12-18 · client UGC ad, video 2 (owner: "We didn't show it at all in the video, the clips I made", "the box ... is covering me and half of my face", "don't export it, bro. I will see it first").** Video 2 leaned on talking head + drawn cards. The owner's own watch B-roll was barely used, the cards were too big over his face, and I re-exported a 77 s video (~25 min) without being asked.
→ A product ad must show the REAL product often: at least one owner-shot B-roll cutaway every ~8-10 s, matched to the line. Drawn cards support the B-roll; they don't replace it.
→ Overlays stay in the lower third, under the face (card ≤ 576 px tall, bottom-anchored). Captions must not sit on the product: frame B-roll so the watch screen is above the caption band.
→ Default to timeline-only changes. Export only when the owner asks, after he has watched it in Premiere.
→ Check: a contact sheet at 1 fps shows the product in at least 30% of frames, and no caption crosses the watch screen.

**M-045 · 2026-12-18 · client UGC ad, video 2 (owner: "here that orange circle goes out of the box").** The orange glow behind the watch on the screen card was a hard circle (r 250) with no clip, so it spilled past the card's rounded edge.
→ Every element inside a card is clipped to the card shape (clipPath with the card's rect and rx). Glows are soft radial gradients, never solid circles.
→ Check: on every card still, look at the card's edges. Nothing may cross the border.

**M-052 · 2026-12-18 · Mitnick c14/c17 (caught in my own draft stills).** `grow()` animates an object's scale from 0 to 1, so it silently threw away the size I gave a prop (payphone .26 → 1.0, padlock .16 → 1.0): props popped in at full size, towering over the map.
→ Never call grow/popup on an object that carries its own scale. Put it under an empty parent and grow the parent.
→ Check: in the draft sheet, every grown prop is compared with its neighbours for size, not only for presence.

**M-053 · 2026-12-18 · Mitnick c09–c17 rebuild (owner's "no 3D people, tell it with objects").** What worked, so do it by default:
→ The person is shown by what they leave behind: an empty swivel chair that turns to face us, a mug, a desk lamp, a fake staff badge flipping face up, a password sticky note peeling off a terminal, a backpack filling with manuals, a computer sitting on a therapist's couch on an IV drip.
→ The off-screen person is implied by light or sound only (a night watchman's torch beam that stops on the backpack; headlights of parked sedans switching on one by one).
→ One consistent "voice" language for the whole film: the amber pulse that rides phone lines. Investigators get a cool blue trace pulse, never the red thread.

**M-054 · 2026-12-18 · Mitnick render queue (caught in my own logs).** Background jobs wait for a line like `patched c41_raleigh 41 v2` in queue_done.txt. Chunk 41 already had v2–v4 from an earlier session, so the chunk 39 job matched the old line and started at once, in parallel. Earlier the same mistake left chunk 17 with 24 of 450 frames and a job waiting forever.
→ Before choosing a version number: `ls chunk_NN_*` and `grep cNN queue_done.txt`. Use the first version that appears in neither.
→ Any job that waits for frames must also have a way to fail; check `ls frames | wc -l` before trusting it.

**M-055 · 2026-12-18 · Mitnick c55/c57/c60 (caught in my own draft stills).** Scenes inherited from the doll era keep doll-scale props (desk phones at 1.2–1.5 on 1.2 m desks) and doll-driven animation (a handset keyed to a hand that is gone, left hanging in mid-air).
→ When a person is removed, check every prop and key that served them: rescale props to the furniture (desk phone ≈ .4–.8), and delete or re-aim any key that only made sense with a hand.

**M-056 · 2026-12-18 · Mitnick c17 (caught in audit).** "3 YEARS" stood behind the leash post, so the post and padlock hid letters from the camera. Moving the text sideways cut it at the frame edge.
→ Title text must not share a sightline with foreground props: lift it above them or put it clear of them, then check the frames where the camera is lowest.

**M-057 · 2026-12-18 · Mitnick (client: "we will never do AI cinematic videos again", "we will never do the disclaimer at the start again").** Two standing client rules from now on, every channel:
→ **No AI cinematic clips.** Every chunk is built in the motion-graphics / 3D object style (no Grok / Kling / Seedance / VEO slots). Routing never reserves AI slots; former AI slots are filled in the same style as their neighbours.
→ **No disclaimer.** The video starts directly on chunk 1. No disclaimer still, no +3.2 s shift. The disclaimer images were removed from the client Assets folder (Recycle Bin).
→ Check: before the finishing pass, V1 starts at 0.00 with chunk 1 and there are no gaps in V1.

**M-058 · 2026-12-18 · Mitnick c15/c19 (caught when placing in Premiere).** Chunk folders live on D: through junctions, so `../kit/sfxkit.py` from inside a chunk folder resolves on D:, where kit did not exist. finish.sh wrote the picture but silently produced no `chunk_NN_sfx.wav`, and the "rendered" line still went into queue_done.txt.
→ Fixed: junction `D:\KevinMitnick_renders\kit` → the real kit folder. After any finish step, check that BOTH `chunk_NN_vV.mp4` and `chunk_NN_sfx.wav` exist before placing; A2 clip count must rise with V1.

**M-059 · 2026-12-18 · Mitnick c07/c42/c25 (repeat of M-052).** Wrote helper builders (tpunch, phone stacks) that set scale and then called grow() on the same object; and a popup() + hide() pair on the same pivot fought at frame 0, so a "?" showed from the start.
→ kit.grow() now prints `GROW-SCALE WARNING (M-052)` when the object is scaled: grep blog.txt for it after every still pass. Hide keys go on the popup pivot's parent, never on the pivot popup() keys.

**M-060 · 2026-12-18 · Mitnick finishing pass (no-AI / no-disclaimer era).** Captions are one transparent overlay (`07_captions/captions_overlay.mov`, PNG-in-MOV with alpha, built by `make_caps.py` from the locked VO SRT: Montserrat Bold 50 px, white, soft shadow, centred at y 1010 — matched to the Silk Road export). One clip on V4, starting at 0.00, instead of 743 graphics.
→ The finished film is built on a clone ("<Name> - MAIN"); the owner's sequence stays untouched. Logo V3 0.00→end (scale 40, opacity 17), subscribe V2 keyed with sound on A3, no disclaimer.

**M-061 · 2026-12-18 · Mitnick finishing pass (caught in my own final gap check).** overwriteClip() of the subscribe .mp4 on V2 also drops its linked audio on A2 and cuts the chunk sound effects underneath (37/38, 66/67). Removing the "NEWSUB" audio afterwards left 4–8 s holes in A2.
→ After placing anything with linked audio, re-lay the sound effects it touched in full, then run the gap check on EVERY track (V1 and A2: one clip per chunk starting at (N-1)*15, no gaps), not just V1.
→ Also: qnew.sh exits as soon as every line is done and qnew_end exists, so a chunk rejected AFTER it went quiet is never re-rendered. After rejecting, check the queue is still alive (`ps`) or start newchunk.sh directly.

**M-062 · 2026-12-19 · Mitnick wrap-up (owner's review of the finished film).** Verdict: creative and good, but not detailed enough.
→ **Furnish every set and prop.** Sets must look lived-in and finished, not a few basic blocks on a table. Spend the time on detail before animating.
→ **When an idea is cut, remove it everywhere.** The red thread/rope was dropped, but it stayed in some scenes. After any "stop using X", grep every scene.py for X and re-render the chunks that still have it.
→ **No recurring house concept across videos.** The small white/amber light orb standing in for the main character must not become the default. Each episode gets its own visual idea, drawn from its story; decide it at the concept stage and write it down.

**M-063 · 2026-12-19 · Mitnick (owner, after export: "the white logo of Verion is the old logo… now it's the red one").** Three places used the retired white logo:
- the corner overlay (`logo.png`),
- the subscribe animation (`Verion NEWSUB.mp4`),
- the 3D end badge in c67 (`tex/logo_dark.png`).

The film had to be re-rendered and re-exported.
→ **Verion brand assets:**
  - Logo: `Assets/Verion_Subscribe_Glass/verion_logo_red.png`.
  - Subscribe: `Verion_Subscribe_Glass_GreenScreen_RedLogo.mp4`, keyed at RGB 0,178,61.
  - The white logo is retired everywhere.
→ **Before the finishing pass and before any export:**
  - Grep every scene and texture folder for "logo" and "verion", and look at each logo image found.
  - Check the overlay and subscribe files against the client's newest logo in the Assets folder (newest file wins).
  - When in doubt, ask the owner which logo is current.

**M-064 · 2026-12-19 · Mitnick (owner: "I forgot the big rule… after we finish the full video and we export, you make me a short video").** The repo had no rule that every finished long video gets a companion Short.
→ **The standing rule:** after the long video is exported, make one 9:16 YouTube Short, unasked, and put it on the Desktop next to the long video. The owner posts it and links it to the long video. Requirements:
  - **Length:** about 90 seconds.
  - **Content:** the strongest stretch of the story. Open with the hook line, then one continuous arc (for Mitnick: the Christmas break-in → the hunt → the arrest).
  - **Cut out:** all CTAs, subscribe cards and side details.
  - **Cuts:** only at word gaps.
→ **Build it from clean sources,** not from the export, which has the captions burned in:
  - The V1 chunk files for picture.
  - The exported mix for sound, with 40–60 ms fades at each cut.
→ **Layout** (M-023): the whole 16:9 frame (1080×608) centred over a blurred, darkened copy of itself. On the blur:
  - below the frame: big captions, retimed from the VO SRT;
  - **nothing else.** No logo, no title, no added text. The owner rejected an added logo and a "HE HACKED THE WRONG MAN" title: never add elements that weren't asked for.
  - Add `setsar=1`.
→ **Before saying it's ready:** check a contact sheet (one frame every 4 s) and do a full `-f null` decode.
→ Reusable script: `tools/make_short.py` in this repo.

**M-065 · 2026-12-19 · Filee tutorial (owner: "no bro take it and go edi", then "oculante is done bro edit filee").** I parked a finished recording and waited because another session held the Premiere connector, even though that session was idle and its edit was already rendered.
→ **The standing rule:** when the owner says to edit and the connector (port 8097) is held by an IDLE session whose work is done (its export is on disk), take it: stop that session's own server.js node process and let this session's server reconnect. Don't offer "wait" as the default.
→ Still ask first only if the other session is actively editing (running turn or an unexported cut).

**M-065 · 2026-12-20 · Owner rule: heavy projects live on D:, not C: (desktop PC).** The Mitnick film kept its 12 GB working folder on the C: Desktop while the renders sat on D:, so C: filled up and the cleanup had to cover two drives.
→ **On the owner's desktop PC,** create every heavy project folder on D: from the first file. Heavy means film or episode work, renders, frames, audio, Premiere projects, exports and caches. Example: `D:\Work\<Project>\`.
  - Never put heavy work on C:, including the Desktop.
  - Only small things go on C:: repos, scripts and notes.
→ **On the laptop** this rule does not apply. If there is no D: drive, ask the owner where heavy work should go.
→ Final deliverables go where the owner asks. Before putting a big file on the C: Desktop, ask first.

**M-066 · 2026-12-23 · Prompt updates (owner: "did you read the whole page and follow exactly what Anthropic said? ... don't ask me, just fix").** Asked to update the prompts from Anthropic's Opus 5.6 guide, I offered three of its fixes in a question and applied one, without saying what I had decided about the rest.
→ When the owner gives a guide to apply, go through EVERY item in it, apply each one that fits in the guide's exact words and place, and list the ones that don't fit with the reason. Don't make the owner choose.
→ Check: the report has one line for every item in the guide.

**M-067 · 2026-12-24 · Explainer Shorts voice (owner: "you're not doing the whole video again. You just generate the voiceover and put it in Premiere Pro in the voice line"; "I don't want no commercial use license").** The owner had to spell out that a new voice does not mean a new video, and a voice model with a non-commercial licence had been set up.
→ **A voice change touches the voice and the captions only.** Fit the new voice into the old timing; never re-render the picture.
→ **Check the licence of any voice or AI model first.** Videos are published, so only use models that allow commercial use.
→ Let the owner hear a short sample before recording everything.
→ **Check for rushed lines.** Fitting short sentences into the old slots squeezed "Idea three." to 4x speed, and the export check still said PASS. Never speed a sentence up more than 1.12x; let it push the next one a little.

**M-068 · 2026-12-25 · Core 3D character (owner: "He looks like a nerd or something. His elbows stuck to his sides").** The first standing pose was stiff: straight legs, level hips, and both elbows pressed against the ribs.
→ **A standing person puts the weight on one leg.** Hips and shoulders tilt opposite ways, elbows hang clear of the body, hands are loose, and he breathes and sways a little.
→ Use real human motion for every stance and move (walk, run, sit, fall). Don't pose them by hand from zero.
→ Check: look at the pose from the front, side and back at full height before showing it. Measure that both shoes touch the floor and no arm touches the shirt.

**M-069 · 2026-12-25 · Core 3D character (owner: "their hands and objects in the video. They were interfering").** In the explainer Shorts, hands went through the paper, tools and machines they were holding.
→ **Solve each grip against the object's real surface**, finger by finger, and move the object with the hand. Never park an object near an open hand.
→ Check: measure in every move, not only the still pose. Fingers touch, and no skin goes more than 2 mm into the object.

**M-070 · 2026-12-25 · Core 3D character (owner: "Just do one man ... Let's fix everything in one character, then we will make the examples").** Ten variations of an unapproved base would have copied every fault ten times.
→ **One character until the owner approves it.** Only then make the woman, the old man, the worker and the rest from it.

**M-071 · 2026-12-25 · Core 3D character (owner: "his eyebrows and face and clothes doesnt look detailed").** The man was shown with smooth plastic skin, thick drawn-on brows, and shirt and trousers in one flat colour.
→ **Skin, brows and cloth need real surface detail before the owner sees them.** Skin: pores, uneven colour, redness, creases, beard shadow. Brows: separate fine hairs. Clothes: weave, seams, stitching, pockets.
→ Check: take close-ups of the face, shirt, belt and shoes in the real viewer, not only in the Blender render. The viewer showed the skin far too dark and a line down the face that the render did not.

**M-072 · 2026-12-25 · Core 3D character (owner: "also arms folded is wrong look his hands").** In the folded-arms move the hands were stiff, stood off the arms, and a finger poked through the sleeve. The check had only measured how deep a hand went in, not whether it rested on anything.
→ **When a hand rests on his own body, solve it like a grip:** palm and fingers lie on the sleeve, fingers together, thumb clear.
→ Check: look at both hands close up from the front, left and right in every move where he touches himself.

**M-073 · 2026-12-25 · Core 3D woman (owner: "She doesn't look feminine enough").** The first woman was the approved man reshaped: a female body, but still his square shoulders, wide jaw, shirt, belt, lace-up shoes, stance and walk, with hair pulled flat. The checks covered seams, grips and gaps, and never asked "does she read as a woman at a glance?".
→ **A variant needs its own design, not the base with new numbers.** Decide face, figure, hair, clothes, shoes, stance and walk for that person before building.
→ Check: view the character small, from the front, side and from above, and compare it next to the base. If only the hair tells them apart, it is not done.

**M-074 · 2026-12-25 · Core 3D characters, and every 3D video before them (owner: "look at her leg interfiring the chair... You do the audit and you pass it every time... No stuff interfering each other").** Her leg went through the chair while standing up. The old check only measured the hands against the held object and the shoes against the floor, so it passed. The new check, run on the approved man, found legs in the chair, a forearm in the belly while sitting, hands sunk into the box and thighs through each other in the throw.
→ **Nothing goes through anything, and the whole body is tested, not only the hands.** Run `tools/contact_audit.py model.glb` on the finished file: every body part, hair and garment against every object, against the rest of the body and against the floor, in every frame of every move. It exits with an error on any fault. A move that fails is not shown to the owner.
→ Fix the cause, not the frame. Recorded motion knows nothing about our chair, clothes or body width: plant the feet, seat the hips on the real seat, rest the hands on the real thigh, clear the arms against the clothes as they hang.
→ When the closet changes, test again with the new clothes: `--closet closet.glb --wear Top_X,Bottom_Y,Shoes_Z`.
→ Check: also look at sitting, holding and fast moves close up. If the check passes and the eye sees a fault, the check is wrong: extend it. If it fails and the eye sees nothing, find out why before touching a limit: a thin collar edge looked like a 40 mm fault until the check tested whether the two surfaces really cross.
→ Moves are solved for one set of clothes. Thicker clothes on the same moves go into the chair, the floor and the other arm. Fit every other garment to the tested set where something touches (`tools/closet_fit.py`), then test each outfit.

→ Added the same day, after a close look found faults the check had passed: tops through the waistband, gums through the lip while running (the face was half tied to the neck, in both characters), cloth folding over itself on the chest. **A pass is not the end: look close up at face, chest, waist, wrists and hems in the fast moves, and turn every fault the eye finds into a new test.**

**M-075 · 2026-12-25 · Core 3D woman (owner: "why a small fraction of her hair is going down under shirt").** Some ponytail strands were 146 cm long and ran under the shirt to the floor. A bug in the hair builder, and nothing measured hair.
→ **Hair is tested like a body part:** no strand longer than it should be, none under the clothes. It collides with the clothes as they move, not with a stiff copy of the body, and the tips count too. A solver that avoids the body by folding the hair passes the overlap test and looks like a horn, so the check also fails a lock that bends more than 60 degrees.

**M-076 · 2026-12-25 · Core 3D woman (owner: "her breasts, her waist, her ass should be, feminine... It looks like a man... We're not making all characters with the same clothes").** The figure was still too straight and she wore the man's clothes.
→ **A woman gets a woman's figure (bust, narrow waist, round hips), and characters do not share one set of clothes.** Clothes come from the closet in the Character Studio: pieces and colours are chosen per character and saved as named outfits. Every new character gets an outfit of their own.

**M-077 · 2026-12-25 · Studying reference videos (owner: "I always give you videos and stories and you analyze them fast. Please take your time").** Reference videos were skimmed and summed up in general words.
→ **Study references one by one, whole, before any conclusion:** full story with times, every step, picture, sound, why it works, what is weak. Then take only the soul: no names, characters, jokes or faults.
→ Check: the write-up has a separate, specific entry for every single video, with measured numbers kept apart from opinion.

**M-078 · 2026-12-25 · Characters of the 15 weird stories (owner: "don't make the same exact face... in the same story, you just change his skin color or make him wear glasses or change his clothes... is bad").** Every man in a story had the same face and every woman had the same face, told apart only by skin tone, glasses, moustache and clothes.
→ **Inside one story everybody has their own face:** other jaw, nose, eyes, brows, mouth, head shape and hair. Skin tone, glasses and clothes do not count as a different person. The same face may come back in another story, in other clothes. The same person in one story keeps their face when they change clothes.
→ Check: list the cast of the story with the face number of each (`library/people.json`), no number twice for two people, then look at all heads side by side in one colour of clothes. If two could be brothers, change one.

**M-079 · 2026-12-25 · The priest (owner: "some characters like the priest has some white thing on his neck").** The clergy collar was a white square floating on the bare neck of an open shirt. The full-body picture was too small to show it, and the close-up was passed.
→ **A costume piece must read as what it is, on the right garment:** the white tab sits on the neck band of a closed black top and moves with the cloth.
→ Check: look at every character up close (head and shoulders) before showing a cast, not only the full figure.

**M-080 · 2026-12-25 · Holding and sitting in the weird stories (owner: "the man sitting on the couch, his legs interfering the couch... when she held that pregnancy test, you do some errors with holding stuff... don't do that again").** Grips and sitting poses had been fitted and tested on a few objects (cup, paper, phone, one chair). The stories then reused those poses on new objects (a couch, a pregnancy test) that were never fitted or checked. A pass on one object says nothing about another. The videos stay as they are; the owner is posting them.
→ **Every new object gets its own fit:** a held thing gets its own finger pose for its real size and shape; a seat gets its own sitting pose for its real seat height, depth, front edge and arms.
→ Check: run the contact check in the actual scene, with that object, on every frame, then look close up at the hand or the legs. No object enters a story on a pose made for another one.

**M-081 · 2026-12-25 · Kept making characters after the cast was enough (owner: "didn't we already do the characters? I think that's enough... you're wasting credits on the worker").** Four approved people were done, and a background worker was still building more variants nobody had asked for.
→ **When the cast is approved, stop.** The next credits go to a story, not to more variants. No background worker on anything the owner has not asked for.
→ Check: before starting a worker, point to the owner's sentence that asks for it.

**M-082 · 2026-12-25 · Found by us while building the story engine: a check that says "clean" can be wrong.** Hands stopped 10 cm short of the body and passed, because a hovering hand touches nothing. Later the check graded an old recording because the new one had timed out.
→ A touch must be measured as a touch (too far is a fault too), and old recordings are deleted before a new one starts.
→ Check: when a number does not move at all after a fix, doubt the check first. Always look at a close-up as well.

**M-083 · 2026-12-27 · Story pitches "The Missing Man Is You" and "The Eight O'Clock Call" (owner: "both are bad... isn't funny enough, doesn't follow that naughty, funny, dark style... the sad one isn't so meaningful and isn't so sad enough... no good plot twist").** The funny pitch was one mild gag that ended sweetly. The sad pitch had a clever detail for a twist, but nobody paid a real price.
→ **Funny:** naughty or dark from the first line, a situation that gets worse with every step, and a last line that is the biggest laugh. **Sad:** somebody loses something that cannot come back, by a choice made for another person, and the twist turns the whole story over.
→ Check: before pitching, write the price paid and the twist in one sentence each. If the twist can be removed and the story still works, or nobody would gasp or laugh out loud, do not pitch it.

**M-084 · 2026-12-27 · Funny pitch "Your Wife Is Trying to Kill You" (owner: "it's bad. It's meaningful. I want a weird, first of all, naughty, and very funny story").** The second funny pitch was a neat romance plot with a love message, not a weird joke.
→ **A funny story carries no message.** Weird first, then naughty, then very funny: one absurd picture, one unstoppable person, double meaning in nearly every line, and the last line is the biggest laugh, never a tender moment.
→ Check: describe the story in one absurd picture. If the summary sounds like a lesson about love or life, do not pitch it.

**M-085 · 2026-12-27 · The pen in the sad intro (owner: "that's not how you hold a pen... I told you to search internet. Just search Google a hand holding a pen and see how he holds it... Are you auditing that pen and paper writing and you pass it?").** The pen lay across the thumb while four fingers hung open. It was posed from imagination, and it passed because the contact check only looks for overlap. The check cannot tell a real grip from a wrong one. The same was true of the funny intro: the hand touched the cucumber with stiff fingers, and the "flick" was a poke.
→ **Before posing any hold, touch or action, look up real photos of a person doing it** and copy which finger touches where. Solve the fingers on the character's real skin at the character's real size, never one curl for all fingers.
→ Check: put a full-size close-up next to the photo and compare finger by finger (what pinches, what supports, what is curled, what rests on the table). "No overlap" is not a pass for a grip.

**M-086 · 2026-12-27 · Camera of the sad intro (owner: "it feels like she's moving a heavy camera... in After Effects you make ease in, ease out to the keyframes, do the same").** Both intros were approved, but the flying camera lurched: uneven speed between path points (up to 41 m/s), a drift that started at full speed after each landing, and moves that sat still and then rushed.
→ **Every camera move eases in and out like Easy Ease, at an even speed along the whole path,** drifts start and stop softly, and a move starts earlier instead of rushing.
→ Check: measure the turning and travel speed on every frame (jolts in turning went from 699 to 208 deg/s2) and watch it once only for the camera.

**M-087 · 2026-12-27 · Last picture of the sad story (owner: "her hair is going through the wedding dress... the opacity should be higher, so it hides the hair").** The veil was see-through and the hair poked 4 mm out of it. The overlap check does not compare a person's own hair with their own veil, so it passed.
→ **Cloth over hair is solid and clears the hair by a few millimetres.**
→ Check: look at a full-size back view of every veil, hood, scarf and hat.

**M-088 · 2026-12-27 · The mother in bed (owner: "Why her head is not touching the pillow? It feels like she's floating on the bed").** The head hung 12 cm above the pillow and the body 4 cm above the mattress. The check finds things going through each other, not gaps.
→ **Anyone lying or leaning is resting on something: measure the gap, and dent the pillow around the head as in real photos.**
→ Check: lowest point of head and body against the pillow and mattress, gap 0; then a side close-up.

**M-089 · 2026-12-27 · Last line of the sad story (owner: "why the story ended like that in the end. She had, and the video ended").** The film stopped on "And she had.", half a sentence that only works if the viewer finishes it.
→ **The last line says in full words what happened and why it hurts:** "And she had waited. For a man who was already dead."
→ Check: read the last line alone. If it needs the line before it to be understood, rewrite it.

**M-090 · 2026-12-30 · Hand on a cheek (owner: "look at her hand. That's not good").** The wrist was folded and the elbow stuck up. She stood too close, and the elbow direction was given in the lying person's own axes.
→ **When a hand touches a face: shoulder to wrist about 44 cm, elbow low, wrist in line with the forearm.**
→ Check: full-size close-up beside a real photo.

**M-091 · 2026-12-30 · Same sound effects in every video (owner: "They're boring").** All films drew on one shared set of about 150 sounds.
→ **Every film gets its own effects and its own music, kept well under the voice.** No Tunisian sounds unless the story is Tunisian.
→ Check: list every sound used by two films; only quiet room or outdoor backgrounds may repeat.

**M-092 · 2026-12-30 · Stories without a meaning (owner: "they lack the meaning of the story").**
→ **Write down the meaning and the twist in one sentence each before any scene is built.** A serious story does not have to be sad.
→ Check: if either sentence is missing or vague, pick another story.

**M-093 · 2026-12-30 · Only the narrator talks (owner: "you use the same narrator voice").**
→ **When a character speaks, use that character's own voice.**
→ Check: every quoted line in the script has a speaker other than the narrator.

**M-094 · 2026-12-30 · Slips found by our own check in one-camera films.** A person jumped forward one step, a head snapped to a new target, and a man vanished from a boat still in view, all because two scenes changed while the camera was looking.
→ **Change a person's place or pose only when they are out of frame, and turn the gaze over half a second.**
→ Check: compare every frame with its neighbours and look at each jump.

**M-095 · 2026-12-30 · A hold that touched but looked wrong (owner: "why he's holding the cup like that?").** The check measured only finger contact; a trophy was held by a fist from the front with a twisted arm, and a mop by two fists on an upright pole.
→ **Compare every hold with photos taken from the same side and in the same body position, in a full-size close-up. Contact alone proves nothing.**
→ Check: put the picture beside the photo; then measure that both hands reach.

**M-096 · 2026-12-30 · People popped in and out in view (owner: "the place is full of people, then they boom, the place is empty").** Who exists was tied to the beat of the script, not to what the camera sees.
→ **People are in place before the camera arrives and stay until it has left.**
→ Check: go through the whole film ten times a second and list everybody who appears, vanishes or jumps in view.

**M-097 · 2026-12-30 · A thing spawned when the line named it (owner: "you prepare the scene, then talk, then zoom in").** The first check looked only at the changes between beats and missed it.
→ **Everything a scene will need is there from the first moment the room is seen.** A change of season happens only while the whole picture is covered.
→ Check: the same whole-film check, for things as well as people.

**M-098 · 2026-12-30 · A curtain between the camera and the face (owner: "is this intended or it's an error?").** One close-up was solid red.
→ **Nothing stands between the camera and the person who is talking.**
→ Check: a line from the lens to every face must be free, four times in every shot.

**M-099 · 2026-12-30 · A close-up jumped around the face many times a second (owner: "this video went crazy in that time").** The camera shake was a distance in metres, so a small number that is harmless in a wide shot was huge in a close-up. Still pictures of the shot looked fine.
→ **A shake is a small angle, sized to the distance. Never judge a moving shot from single pictures.**
→ Check: measure how much the camera direction changes from frame to frame inside every shot; more than about one degree of jerk is a fault.

**M-100 · 2026-12-31 · Hands and arms that nobody had looked up (owner: "take pictures and follow them", "you're not auditing").** Hands in a jar, a paper held in the air, a phone, a watch, handcuffs in bed: posed from imagination, checked only in small pictures.
→ **Every hold, touch and fall starts from photographs of the same action from the same side, and is checked at full size before the render, never after.**
→ Check: full-size pictures of every hand that holds or touches something, plus the body-through-things test over the whole film (give it fractions of the film, not seconds).

**M-101 · 2026-12-31 · Films that simply stopped (owner: "you just boom end the video").** 
→ **Every film has a prepared ending: last words slower, music fading, the whole picture fading out.**

**M-102 · 2026-12-31 · Renders kept running after the owner said stop, and slowed the game.** Stopping the outer command left the browser and the scripts under it alive.
→ **Stop at once, then check that the child programs are gone too. Never more than two graphics jobs at the same time.**

**M-103 · 2026-12-31 · Two joined hands became a tangle of fingers.** Both hands were curled at the same time round nothing.
→ **One hand is the held thing (nearly straight), the other one closes round it. Reuse a clasp that was already checked.** Look at a crop of only the hands.

**M-104 · 2026-12-31 · Things that jumped between two pictures of the same place.** A person 58 cm away from where she stood, a man standing then sitting in the same frame, a prop that was in the hand only after the cut.
→ **Write down one standing place per scene, and change the camera side whenever the pose changes.**

**M-105 · 2026-12-31 · Words over words.** Captions sat on top of the text of a poster and of a letter.
→ **A shot that shows writing gets its own caption height.**

**M-106 · 2026-12-31 · Spoken word times that were wrong.** Automatic alignment gave some words zero length or overlaps, so pictures came early.
→ **Check the word times of every line before staging, and load every moment of the film once before each render.**

**M-107 · 2026-12-31 · Groups cut off at the sides.** A vertical picture is narrow: half its width is distance × tan(half the view angle) × 0.56.
→ **Work that number out before placing people; everybody who matters stands inside it.**

**M-108 · 2026-12-31 · The picture did not say what the voice said.** "In the dark" with the lamp on; "over here" with the raised hand outside the picture; a judge whose collar made her a priest.
→ **Read each line, then look at its picture and ask what a person without sound would think it is.**

**M-109 · 2026-12-31 · Paper held wrong, seen in the check and passed.** A poster was held with both palms in front of it, thumbs over the words, little fingers sticking out. The owner had complained about paper holding before. The same splayed hold was in another finished film, and a fist "opened" a bag by resting on its lid.
→ **Paper: hands at the side edges from outside. Showing it: fingers at the edge, thumb behind, words free. Reading it: thumbs on the page, fingers behind. When a hold is wrong once, look at every film that uses the same hold.**
→ **A doubt during a check is a fail: fix it before rendering.**

**M-110 · 2026-12-31 · Long Video Stories, delivered 5 seconds instead of 5 minutes.** The request said "clone the first 5 minutes" several times and "the first 5 seconds" once, at the end. I took the last number, built 5 seconds and never told the owner that the two numbers disagreed.
→ **When a request gives two different sizes for the same job, say so in the first message and name the one being built. If the owner is away, build the small one first as the test, then carry on to the big one.**
→ Check: before the final answer, reread the original request and compare every number in it with what was delivered.

**M-111 · 2026-12-31 · Long Video Stories, "does it look the same to you?!"** Part 1 was sent for approval as audited, but the audit only measured cuts, frame rhythm, brightness and sound. The drawing itself (faces, brush lines, clothes, rooms, light, camera, acting) was far from the reference. The owner had asked for an exact clone as private training; I had proposed own characters, which hid the gap.
→ **For a clone, match the picture first. Build ONE shot, put it beside the reference at full size, and get it right before making more shots.**
→ Check: before delivery, view reference and copy side by side at full size and write down every visible difference. If the list has big ones, it is not ready for approval.

**M-112 · 2026-12-31 · Long Video Stories, "make the whole scene alive, not just the characters".** Our shots had one moving face in a frozen room. The owner wants every element drawn by hand and moving a little: lines, props, cloth, light, camera.
→ **Nothing in a shot ever fully stops. Camera drifts, layers slide, pencil lines crawl, edges breathe, cloth settles, light swells. Smooth, never random shaking.**
→ Check: run `long-video-stories/tools/motion.py` (Claude-Jokes-Animated repo) on every shot. Under 20 % of the picture moving = dead. A jump of one frame = fix it.

**M-113 · 2026-12-31 · Long Video Stories, voice and sounds from the older version.** The picture was rebuilt but the voice still said "pie", "hoodie", "lemon", and fork sounds played over a man folding a blanket. Caught before delivery.
→ **After every picture change, reread the script and the sound list line by line against the new shots.**
→ Check: write the shot list with three columns, picture, voice line, sounds, and confirm each row matches.

**M-114 · 2026-12-31 · Long Video Stories, "eyebrows, mouth, eyes never still, always moving".** Our faces switched between ready-made expressions: everything snapped at once, then froze.
→ **Every face part has its own clock: eyes first, then mouth, then one brow, then the other, with a blink hiding the change. A held face still moves a little.**
→ Check: use `long-video-stories/kit/face.js`, run `tools/face_motion.py` on close-ups, and look at a strip of every third frame. No frozen face longer than about 0.4 s.

**M-115 · 2026-12-31 · Long Video Stories, first own idea rejected: "I don't like the general idea" (secretly living in a mall).** A lot of research was done before the owner had heard the idea.
→ **Pitch the general idea first, in a few lines. Research deeply only after the owner likes it.**
→ Check: no long fact search before a yes on the idea; mark facts in a pitch as "to check".

**M-116 · 2026-12-31 · Long Video Stories, first own script too easy and too thin.** Owner: deeper side characters, true events, dialogue that sounds hand-written, and the hero must not reach his goal easily: optimistic start, obstacles, several plot twists, like a movie.
→ **Each win causes the next problem, the goal changes, every side character has a life of their own, and real events change the plot.**
→ Check: `long-video-stories/STORY_GUIDE.md` section 11, and print only the spoken lines and read them alone.

**M-117 · 2026-12-31 · Several versions of one script.** Owner: "leave me only with the final script not multiple versions".
→ **One deliverable, one file. Overwrite it and delete the old version.**
→ Check: list the Desktop before handing over; only one file per deliverable.

**M-118 · 2026-12-31 · A drawn hand went through the object it holds.** Owner, on Priya: "her hand goind through the notebook holding it". The arm passed behind the notebook and the fist was painted on the middle of the page.
→ **Every grip is drawn in layers: palm, then object, then only the fingers or thumb that come round the front. Look at a real photo first, also for 2D drawings.**
→ Check: zoom on every hand that holds something, in every shot, before showing. The same fault was on two other characters.

**M-119 · 2026-12-31 · A shoe held like a stick.** Owner, on Annie: "annie holding the shoe is incorrect too". Her fist was closed round the heel and the shoe stood upright; the earlier audit only checked that nothing went through anything.
→ **A grip must also be how people really hold that object: a carried shoe hangs level from an arm that is down, fingers hooked inside the opening, thumb outside.**
→ Check: for each held object ask "where is its weight, and would it hang like this?", then compare with a real photo.

**M-120 · 2026-12-31 · A window stuck out past the corner of its building.** Owner sent a screenshot; the audit had missed it.
→ **Anything set into a wall must lie inside that wall's own coordinates, with a margin.**
→ Check: compare the numbers of opening and wall, then look at the frames where the camera turns towards it.

**M-121 · 2026-12-31 · "Still feels boring", and the voice "feels so AI".** Measured against the reference: movement was equal, but our light was flat, rooms empty and poses stiff and symmetrical. The narrator was one even preset voice.
→ **One strong light per room with dark surroundings, lived-in sets, poses that wind up, overshoot and settle. A designed voice with uneven pauses, and a different voice for each person.**
→ Check: measure brightness, dark share and light shape against the reference before showing.

**M-122 · 2026-12-31 · The phone was held beside his face, not in front of it.** Owner: the camera must go over his shoulder to a phone in front of his face.
→ **Place a held object where the person's eyes look, in 3D, then move the camera until it is visible. Never move the object sideways to make it visible.**
→ Check: draw the line from the eyes to the object; it must follow the direction of the head.

**M-123 · 2026-12-31 · The biggest event of the story was only a camera move.** He went from 26 to 10 with no cause and no word from the narrator. Owner: "it should something happen so the viewer understand".
→ **Every turn of the story needs a visible cause, a visible change and a spoken line that says it. A beautiful transition is not an explanation.**
→ Check: watch once with no sound and once with eyes closed. Both times a stranger must be able to say what happened and why.

**M-124 · 2026-12-31 · Music and effects made with code sounded "off" and "AI".** Owner, on the first minute v3. Loudness was measured and passed, but numbers do not show whether a sound is good.
→ **Use real recordings for effects and music played by people, with a licence that allows monetized videos. Do not synthesize them.**
→ Check: every sound in the mix has a source file and a licence noted next to it. The owner listens to the music choice before the full mix. AI sound generators are out too (they are still generated). Use few effects, on the big moments, and check the voice against the sounds line by line.

**M-125 · 2026-12-31 · Sentences stopped dead where the last word ends.** Owner: "Sometimes the letter at the end, it feels not being said". In the measurement, 3 of 26 lines (b3, d1, e1) were still sounding at the cut; the others had faded but got no breath or room after them.
→ **Never cut a line at the time the transcript gives for the last word. Keep the natural decay and breath, fade gently, and keep quiet room sound under the gaps.**
→ Check: measure the level in the last 30 ms of every line, then listen to the last word of each one.

**M-126 · 2026-12-31 · The time-travel event was clear but not a "wow".** Owner: "Just turn on the radio and move the thing, and then you go back."
→ **A big event must build: something impossible in a normal place, then worse, then the hero tries to stop it and fails. Explaining the event is only the minimum.**
→ Check: name the one picture a viewer would describe to a friend. If there is none, redesign before animating.

**M-127 · 2026-12-31 · A whole minute in one kitchen: "this whole scene is boring".** Owner, on minute 2 of "Ten Years Old Again". Measured: 142 words a minute against 186 in the reference, 33 of 73 seconds without speech, 25 pauses over half a second, middle shot 3.3 s against 0.3-1.5 s. The reference visits about 20 places in its first 100 seconds. The creativity audit judged single pictures and never the rhythm.
→ **Every line moves the story to a new place or a new event. No set holds for a whole minute. Replies follow each other fast; silence is saved for one emotional moment.**
→ Check BEFORE drawing: a table with one row per line (place, event, camera move). Reject it if a place repeats without a change, or if words per minute, pauses and shot length are not close to the reference. Watch the reference again next to every new minute.

**M-128 · 2026-12-31 · The chair moved closer and nobody was sitting on it.** Owner: "Where is their bodies when he moved the chair closer?" The shot showed legs and furniture only.
→ **When a person moves something, show the person doing it, whole body, face included.**
→ Check: in every shot, name who is acting and point to their head, hands and feet. A missing part needs a reason the viewer understands at once.

**M-129 · 2026-12-31 · Fast, but still nothing like the reference.** Owner on the rebuilt minute 2: "bad ideas, bad animations, bad camera movements, bad voice, bad sound effects... AI slop, and boring... nothing close to what I gave you as a reference." It had many places and passed every measurement, and it was still bad.
→ **Numbers (places, words per minute, loudness) do not prove quality. The reference does.** Judge ideas, acting, camera, voice and sound beside the reference, moving, not as still frames.
→ Check: play each finished shot next to a reference shot that does the same job. If ours is flatter, stiffer or duller, redo it. Show the owner 10 finished seconds before building a full minute.

**M-130 · 2026-12-31 · A script made of silly errands.** Owner: "you go to math classes, you go to lottery. That's so, so silly and bad. Look at how strong his vision and his scripts." The bank, the lottery and the math class were gags in a row; none caused the next.
→ **Every beat must be the reason for the next one ("so" / "but", never "and then").** The obstacle comes from a person with their own want, not from a list of places.
→ Check: write the beats as one chain with "so" or "but" between them, before the script. Delete each beat in turn: if nothing breaks, it was filler.

**M-131 · 2026-12-31 · The calendar pages were a blank card sliding away.** Owner: "how it was rolling out the papers. It was silly, and it doesn't show that someone made of efforts animating it."
→ **A prop that moves is animated like a character.** It bends, has weight, has a front and a back, shows what is printed on it, and somebody's hand moves it.
→ Check: hide everything else. If the prop's own movement is one straight slide or one turn, redraw it.

**M-132 · 2026-12-31 · A coat floating on an empty chair.** Owner: "don't make just the coat floating in the air. You can put the coat folded on the top of the chair, the back of the chair, or something meaningful."
→ **Objects left behind need contact, weight and meaning.** The cardigan is folded over the chair back, one sleeve hangs, his own repair ticket is pinned to it, his magnifier lies on the table beside the last piece he never played.
→ Check: for every object, name what holds it up and what it tells about the person.

**M-133 · 2027-01-01 · Six shots of minute 2 corrected.** Owner: the tin's money spilled and then disappeared, held by a weird hand; Bitcoin coins floated along the floor and through the computer; coins floated under the boy; the boy had no legs and half a chair; the radio between them was too big; his hand went through his shirt; the funeral can floated above the shelf.
→ **A prop never appears, floats or vanishes to fill a frame.** It lies on something, a hand moves it, and it is still there in the next shot. Money is shown as a thing people use (a bill, a tag, a counter), never as flying coins.
→ **Whole bodies:** legs, both shoes and all four chair legs whenever the frame could show them. An arm always joins a shoulder, and it never crosses a face or goes into cloth.
→ Check: look at one full-size frame of every shot, and for each object ask what holds it, for each hand what arm it belongs to.

**M-134 · 2027-01-01 · Character voices felt low next to the narrator; captions wanted.** Owner: "The narrator is good, but the characters, it feels a bit low… we will add captions… simple, good looking, and big enough, not so big, moderate."
→ **Characters sit about 3 dB above the narrator** (ear-weighted loudness, measured in the finished voice track, `voices.py`); the narrator stays as it is. Equal power is not enough: whispery and deep voices then sound weaker.
→ **Captions on every minute** (`cap.py`): one line, 38 letters at most, bottom centre, white for the narrator, warm yellow for characters, dark outline. Break at clauses, never leave one lonely word, fix what the speech reader misspells.

**M-135 · 2027-01-01 · Keep the Titanic reference open.** Owner: "Don't forget to see always the references of Titanic so you don't lose the consistency of the good clips."
→ Before each new minute, put his contact sheet beside ours: a new place every few seconds, people large in the frame, clear light, one funny or sad thing happening in each shot.

**M-136 · 2027-01-01 · Six body and object errors in minute 3.** Owner: only feet on a chair with no body; a hand through the grandfather's shoulder; shaving cream hiding the face and hand; the ball showing through the goalkeeper; the jar lid passing through the money; a wide, strange door.
→ Never crop a person to feet or hands unless the arm or leg clearly enters from outside the frame. Draw order follows depth: whatever is behind is drawn first (the ball until it has passed the keeper). A lid pushes on notes, so the notes fold. Doors keep a normal width and swing on visible hinges, with a hand on the knob. Step through each action frame by frame before showing it.

**M-137 · 2027-01-01 · Lazy prop: the $20 bill.** Owner: "Why don't you search on internet that time the dollar bill, $20, and you redraw it hand drawn style... Why are you making that silly paper you did?"
→ Any real object the viewer knows (money, papers, screens, uniforms, tools) is looked up first, for the right year, then redrawn by hand in our style with its recognisable details. Never a generic placeholder.

**M-138 · 2027-01-01 · A glass held with two fingertips (minute 3).** Owner: "holding the cup... with 2 fingers sticking out. That's not the real hold."
→ Look at a real photo of that exact grip before drawing. A glass = one hand wrapped round it, four fingers across the front, thumb behind. The object must also read as the thing the narrator names.

**M-139 · 2027-01-01 · A head hanging with no body (minute 3, the upside-down reader).** Owner: "his head was hanging like that with no body. It feels weird and bad."
→ In every angle, upside down and from above included, the head stays joined to neck, shoulders and body, and the body leans on something.

**M-140 · 2027-01-01 · Narrator too low (minute 4).** Owner: "the narrator's voice is low too. Can you put it up a little bit?"
→ Voice balance from now on: narrator x1.27, characters x1.08 in the mix, voices at least 12 dB over the sounds, whole film at -15 LUFS.

**M-141 · 2027-01-01 · The story stopped moving towards its goal (minutes 4-5).** Owner: "make the script like we're going through our goal. We're not just going around doing nonsense, like waiting on the radio... going to that little girl, she plays with my grandpa... It's okay to have some obstacles, some downs, some plot twists." In our script the money stands at $2,480 from section 6 to section 10, and neither the school friend nor the miners bring the hero closer to saving the house.
→ One goal said out loud with number and deadline. Every scene has a goal line and ends closer or further, and the score moves with it. Side characters and true events come in through the goal. Fill in the goal table for the whole film before writing (`long-video-stories/STORY_GUIDE.md` sections 1 and 10 in threejs-joke-reels), and check it again in audit B.

**M-142 · 2027-01-01 · Lessons were stacked minute by minute.** Owner: everything learned must be "written in an ordered way, not messy", for future videos too.
→ Guides are sorted by topic: story, style, sound, workflow, reference. A new lesson is merged into its topic. Never add a new "lessons from minute X" list.

**M-143 · 2027-01-01 · The plot was about paying for a house; the film is about fun.** Owner: "The main goal is not paying for the house. The main goal is to make the viewer have fun... play with the feelings of the viewer, with sadness, happiness, at a fast pace... you have to make the ending very worth it... don't make the ending boring or it's not wow enough."
→ Live the wish the title promises (being ten again, putting old mistakes right), fast, happy and sad in turn. Design the ending first: one big turn built from planted clues, then a quiet last image. See `long-video-stories/STORY_GUIDE.md` section 0 in threejs-joke-reels. This refines M-141: one goal, but a human one.

**M-144 · 2027-01-01 · A flashlight nobody could recognise, floating beside a closed fist.** Owner: "What's that thing he's holding in his hand, and why he is not holding it correctly?"
→ Crop every held object at full size before showing. Palm, object, then fingers over it. Six more bad holds were found and fixed in the same minute.

**M-145 · 2027-01-01 · Springs drawn for young knees looked like silly shoes.** Owner: "what's that silly jumping shoe? Why it's weird looking?"
→ Never turn a body part into an object. Act it with the real body. Shoes need their own front and sole drawings.

**M-146 · 2027-01-01 · The story feels like a children's video.** Owner: "You only chose Bitcoin. It's not fun. You didn't try other ideas... It feels a children video, not adults that gonna watch and benefit from the video."
→ Several clever adult attempts at the goal, each with progress, a price and a turn, and something the viewer can use. See STORY_GUIDE "Written for adults".

**M-147 · 2027-01-01 · Too few ideas and too slow in the first six minutes.** Owner: "Just add more stuff besides Apple, Bitcoin, the bank... make it more fast paced... check what changed from 2010 to this day... So they say, 'Wow, this video is informative.'"
→ Many true, checked facts from the period, each one a plan that meets an obstacle, a new idea about every 15 seconds. See STORY_GUIDE "The informative half".

**M-148 · 2027-01-01 · The ending stopped before the reward.** Owner: "you see your grandfather still alive, but much older. And you see your house better, your financial situation better... You fade out the video on a happy scene."
→ After the big turn, return to the present through a real event and show the better life, room by room. Childhood friends may be married only as adults.

**M-149 · 2027-01-01 · A sad child drawn from behind on a kerb looked broken.** Owner: "Why Kyle turned like that? It feels weird."
→ Show a seated child from the front. Hide the face with a cap and let him push it up; the camera moving away tells the loneliness.

**M-150 · 2027-01-01 · Clothes were coloured blocks, and the umbrella floated.** Owner: "what the fuck is that outfit, bro? Is that the coat?... this is not how they hold an umbrella."
→ Every garment is a real one, looked up: sleeves, collar, seams, boots, a wound scarf with an end. A tiny figure gets the same work as a big one. The umbrella shaft goes through the fist.

**M-151 · 2027-01-01 · Paper held with a fist in front.** Owner: "that's not how you hold the paper."
→ Palm and fingers behind, then the paper, then the thumb in front. Same order for a phone.

**M-152 · 2027-01-01 · The dollar was a green card with a 1, and the ballpark was dots.** Owner: "why you didn't go up and search for the dollar bill in 2010?... the giant one, that's a very bad scene."
→ Look up every real object and place in the right year before drawing it, also when it is on screen for one second.

**M-153 · 2027-01-01 · The barber's shoulders, and Walt with something on his head.** Owner: "I don't like the barber's shoulders and his thing he's wearing... What is that thing above his head?"
→ Work clothes from a photo. Before changing a character's situation, take off what he would take off (the work lamp under a hot towel). If a stranger can't name an object in one second, redraw it.

**M-154 · 2027-01-01 · Four hands on the dollar bill, in the last frame.** Owner: "What the fuck is that, bro? Why he has two hands?"
→ The body drew its own fists and I added a second pair on the bill. Hide the body's arms before drawing a special grip, and count the hands of every person on a large crop of every shot, the last frame first.

**M-155 · 2027-01-01 · Finished videos belong in one folder on D, not on the Desktop.** Owner: "make a folder in D drive with everything about this project... I will go there, watch the videos from now on."
→ Long Video Stories: finals go to `D:\Work\Long Video Stories\WATCH HERE`, phone copies in `phone`. Leave nothing on the Desktop.

**M-156 · 2027-01-01 · Big events must arrive gradually, not suddenly (guidance, near the end of the film).** Owner: "study them well and make the event happen gradually and smart, not just suddenly... If you already did, don't touch the script."
→ Before each part, read all the scenes after it, list the big turns and check that each has two or three growing signs earlier. Script already has them: leave it alone, add signs in the pictures only (Long Video Stories, STORY_GUIDE section 9).

**M-157 · 2027-01-01 · The voice said "radio" twice and I had fixed only the caption.** Owner: "there is a wrong voiceover."
→ If the speech reader hears a wrong or doubled word, the recording is wrong. Reword, record again, check again.

**M-158 · 2027-01-01 · People without legs or boots, again (the man from Ohio, the stranger).** Owner: "he has no legs. Why, bro?"
→ Whole bodies for everybody, guests in one short shot included. Check feet on a large crop.

**M-159 · 2027-01-01 · Bad contacts: shoulder through the carried boxes, strange hands on a blanket, legs behind the sink, people holding phones that weren't there.**
→ Real photo first. Arms behind the boxes, fingers under the lowest one. Fingers folded over the blanket's hem. Phones drawn and gripped. Furniture before the legs.

**M-160 · 2027-01-01 · A silly joke (a radio holding the bathroom door).** Owner: "just bad and silly."
→ A joke about an object must say something about the people. That line became "You learned to walk holding on to one of them."

**M-161 · 2027-01-01 · I stopped watching the reference channel.** Owner: "Always in each minute you should first watch some videos of that man's channel."
→ First step of every minute, again and again. Take methods only.

**M-162 · 2027-01-01 · Phone copies and subfolders.** Owner: "Don't make for phone... put it directly in D drive, give the folder a name of the story."
→ One full file per part in `D:\<Story name>`. No subfolders, no phone copy. Replaces the folder in M-155.

**M-163 · 2027-01-01 · Scenes with nothing to hear.** Owner: "when things get quiet, you hear a little bit of background music, just a little."
→ A very low real piece of music under the whole part. Measure every half second: nothing empty.

**M-164 · 2027-01-01 · The hero's father was never mentioned.** Owner: "we didn't see the little boy's dad, right?"
→ List the family before writing. A missing person gets a small story that changes the plot.

**M-165 · 2027-01-01 · Dad's two long arms hanging from the top of the picture with no body.** Owner: "this wrong" (screenshot).
→ Hands never enter without their person. He now kneels, whole, arms out on both sides of the child.

**M-166 · 2027-01-01 · A word heard twice and cut in the middle ("So you open them | them and every").** Owner: "it repeated twice and it got cut in the middle, which is so wrong."
→ The end of a phrase and the start of the next were found separately, so both kept the same sound. One shared cut point, in a real silence, or two separate recordings. Run `joint_check.py` before every mix. Same fault found and removed in minutes 7 and 9.

**M-167 · 2027-01-01 · People at a table without hands or proper legs; kids on the floor cut, Mom without a head.** Owner: "bad drawings, bad animations, mistakes all over the place."
→ Draw the whole person. Arms crossed on the table with hands, lap, knees, shins, shoes. On the floor: knees up, arms round them. Count hands, feet and heads in every shot, large.

**M-168 · 2027-01-01 · Objects and grips drawn from memory: empty boots, an arm through a truck roof, fists tearing letters, paper over the table, a wrong wall phone.**
→ Real photo first, every time, then one clear action per shot.

**M-169 · 2027-01-01 · Mom had two arms on one side; Walt's hands stacked.** Owner: "she put her hand on his head, she had two hands."
→ When an arm is redrawn by hand, hide the automatic one completely.

**M-170 · 2027-01-01 · Two envelopes drawn in front of the flour tin instead of inside it.** Owner: "those envelope in the flower pot, that's so wrong."
→ Anything inside a container is drawn in three layers: back wall, the thing, front wall. Same check caught a letter drawn behind its envelope's flap.

**M-171 · 2027-01-01 · A boy whose dad is gone never asked his mom about him.** Owner: "his dad been missing for years and he didn't even ask his mom. That's weird, that cannot be true."
→ He asked every night for a year and she told him everything. What stays hidden is the one thing neither says out loud. For every absence or secret: who would ask, when, and what were they told?

**M-172 · 2027-01-01 · Voices cut in the middle of a word, three times in four minutes ("say so", "ten seconds", "worth more than").** Owner: "It cuts in say so. I don't know why you did that mistake." / "You did the same mistake."
→ Cut positions came from the speech reader's word times, which are wrong by up to 0.3 s. Any line that cannot be cut in a clear silence is recorded again alone, and the whole file is used. The end of every phrase is checked by its sound level, never by word times.

**M-173 · 2027-01-01 · Every sentence stopped dead the moment the last word ended.** Owner: "when he finished the sentence, you cut his voice immediately, which is so annoying, and it feels sloppy AI voice."
→ Keep the natural tail (about 0.2 s after the last sound) and a soft fade. `endcheck.py` lists any phrase that is still loud just before its fade.

**M-174 · 2027-01-01 · Annie was on screen with her mouth open and her voice came late.** Owner: "Annie's voice was too late. It appeared on the screen and she talked, but her voice was late."
→ The cutter took breath and hiss before the words for speech. Measure the noise floor of each take and start at the first real sound, then check that the mouth opens on it.

**M-175 · 2027-01-01 · 62 shots of four minutes came back as "basic"; the reference films were not visibly used.** Owner: "I don't see you using them. You are using just basic animations." / "It's like a lazy worker I have."
→ Watch the reference again before every round, write down five ideas (camera, staging, transition) and mark the shot where each one is used. Flat front view, one person in the middle, no foreground = redo before showing.

**M-176 · 2027-01-01 · Grandpa is 97 in the ending and looked the same as at 81.** Owner: "he doesn't look older. He looks the same. Make him look older."
→ Age is drawn: thinner wisps of hair, spots, bigger ears and nose, sunk cheeks, glasses, stoop, smaller body. Put the two ages side by side before using them.

**M-177 · 2027-01-01 · Pulling back from the house made the family tiny in the window.** Owner: "you make them look like ants inside the house."
→ When the camera pulls out, people in a window keep real proportions: heads about a fifth of the window's height or more, table at window-sill height, house drawn round them.

**M-178 · 2027-01-01 · The audit passed shots with plain faults.** Owner: "please be more strict in your audits, bro. Where are the legs of the woman and the men?"
→ View EVERY shot of the finished frames, three across at most, also the ones nobody marked. For each person count heads, arms, hands, legs, feet; follow each arm from shoulder to hand; check that no sleeve is empty, no arm ends inside the picture, no head or hand is cut by the edge, and nothing crosses a face. A flag from a checker is never explained away. This pass found a mom with four arms, an empty sleeve, a lump on a shoulder and an arm with a visible rounded end.

**M-179 · 2027-01-01 · Seasons flashed 13 times a second.** Found in the audit.
→ Never more than three big changes of light per second. It is unpleasant and can be dangerous for some viewers.

**M-180 · 2027-01-02 · Some words were quieter than the rest.** Owner: "some words said by characters or narrator that are a little bit quiet", "just raise the voice."
→ Level every WORD, not only every line. Usual culprits: the last word of a sentence ("it.", "you.", "them."), a first "And", and whispered or radio lines. Lift them with one smooth gain line, hold the music back under them, then measure again: no word more than 7 dB under the film's middle. A word the speech reader misses is a warning that it is too quiet. Tool: `voice_lift.py` in threejs-joke-reels/long-video-stories/tools.

**M-181 · 2027-01-02 · A confession was made twice.** From a script review the owner sent and asked to fix: the boy tells Walt "I've done this year before" near the end, but he had already told him in the first scenes.
→ Keep a table "who knows what, since which scene". Before locking a script, read every line of the last third against it.

**M-182 · 2027-01-02 · A prop was in two places, and a time-travel rule broke at the end.** The radio went to the hospital, then it was missing from the shelf with no reason. Coffee worked where the rules said it could not. Mom seemed to have travelled too, with only one trip left.
→ Track every important prop scene by scene (where, who has it, who moved it). Write the magic rules in three lines and test every twist against them. If a twist breaks a rule, one short, funny line must say so out loud.

**M-183 · 2027-01-02 · British words in an American story, and facts an expert would laugh at.** "Holiday", "flat", "queue"; a healthy old man kept in a hospital for a month "for tests".
→ Last pass: read the whole script once as a person from the place of the story, once as an expert (doctor, bank clerk), once adding up every number out loud.

**M-184 · 2027-01-02 · An accident without a cause.** The hero looked at the radio and his elbow knocked over a coffee nobody had seen. Owner: "you had no reason to spill it", "silly", "not good camera movement, not good acting".
→ Plant the object, give the mind a reason to leave it, show the slow mistake, then the late reaction. One camera idea per step. Ask "why now?" of every accident.

**M-185 · 2027-01-02 · The opening flight passed plain boxes.** Buildings were walls with yellow squares, cars were blocks. Owner: "Can we make it more detailed?"
→ The first seconds get the most detail of the film: roofs, walls, lives in windows, shops, people, real cars, things over the street. Look at each flight frame alone: is it a picture you would stop at?

**M-186 · 2027-01-02 · The full film was joined while corrections were still coming.** Owner: "You don't assemble the movie, not yet."
→ Deliver corrected minutes only. Join once, after the owner says everything is 100% right.

**M-187 · 2027-01-02 · Objects moved by nobody (audits of minutes 1-3).** Cash stacks appeared in the air over Walt's fingers, captured checkers flew off alone, the letter slid away without a hand.
→ Every object that moves has a hand on it from start to end: fingers drawn in front of it, a flat palm under it, released only on contact.

**M-188 · 2027-01-02 · People and props teleported between shots.** Seats changed in the ball game, the coffee can was missing from its shelf until the story needed it, the kitchen door changed its look.
→ List per scene: seats, side of the table, shelf props, door (colour, glass, knob side). Draw them from one place for the whole scene, and plant a story prop from the first shot.

**M-189 · 2027-01-02 · Bodies cut, floating or lying on a table.** A head with no neck from behind, a boy lying on the tabletop in an overhead spin, an arm too long across a board.
→ From behind, draw the neck. From above, cut the body at the far table edge. If the arm does not reach, the body leans.

**M-190 · 2027-01-02 · Frozen poses in action shots.** Footballers stood while the ball flew from their chests; the last second of a shot was a still.
→ A kick is at least two drawings (leg back, leg through) and the ball leaves the foot. After the action ends, give the body something small to do until the cut.

**M-191 · 2027-01-02 · Light, clock and number tag disagreed with the story.** Day light and 8:00 in an evening scene, a day counter that jumped on the first frame, a clock right behind a head mirror.
→ Check hour, window light and counter on the first frame of each shot. No round object behind a round object.

**M-192 · 2027-01-02 · Words on top of words.** A caption sat on a newspaper title; a caption faded in over a busy board.
→ Look at every shot with printed words together with its caption. Move the print, not the caption.

**M-193 · 2027-01-02 · Bodies that don't add up.** A third arm, a five-foot arm through a door, front rows and a background mother without legs, giant fingers on a monitor.
→ Count arms, hands and legs for every person in every shot. Arms keep their length; move the body closer.

**M-194 · 2027-01-02 · Props in the wrong place.** A paper over his eye like a patch, a $20 bill floating, a door knob that jumped.
→ Every prop is in a hand or on a surface on every frame, and never across a face.

**M-195 · 2027-01-02 · The boy 'checked the piano' without looking at it.** He faced us with a frozen fist.
→ Turn the body to the thing. One hand on the lid, the torch in the other, both clear of the head.

**M-196 · 2027-01-02 · A list on screen gave the plot away and contradicted the next minute.**
→ Show only the line the story is on.

**M-197 · 2027-01-02 · An imagined person looked real.**
→ See-through, and fades where he sits.

**M-198 · 2027-01-02 · Places and clothes changed between shots.** Kitchen walls, pajamas at school, five copies of one portrait, a counter wrong on the first frame.
→ Shared kitchen walls in flat shots too; school hoodie outside; different pictures; check frame 0.

**M-199 · 2027-01-02 · Marks nobody could read, or read wrongly.** A tally that was right but too cramped to count; leftover click rings; white dots that looked like punctuation.
→ Look at phone size. Remove every mark without a reason.

**M-200 · 2027-01-02 · A correction was fixed in one minute and left in another.** The owner had said the coat must not float on the chair. It was fixed in minute 2, but the same floating coat stayed in minute 1.
→ When a prop is corrected, search the whole film for every shot that draws it and fix them all. After redrawing part of a minute, compare it with the old file: only the corrected frames may differ (a clock had moved).
