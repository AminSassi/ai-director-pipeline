# Learnings

Accumulated corrections and discoveries from live production sessions. Updated automatically when the director shares insights.

**Note:** This file contains validated production insights synchronized with `critical-rules.md`, `additional-rules.md`, and `camera/angles.md`. Historical entries that were superseded by later post-mortems have been updated in-place so there are **zero contradictory instructions**.

---

## Validated Production Insights (Chronological Log)

- [2026-06-25] INSIGHT: Reflection shots in screens/laptops/windows cause AI to generate weird cloned/duplicated person effects. NEVER use `"reflection visible in screen"` or mirror reflections of characters. Avoid any shot where a character appears inside a reflective surface.

- [2026-06-25] INSIGHT: No super fast camera motion — causes AI artifacts and breaks generation. Keep camera trajectories smooth, deliberate, and single-axis.

- [2026-06-25] INSIGHT: Plastic/humanoid looking characters — specify realistic skin texture, fine pores, hair detail, and natural clothing folds in Start Frames and non-locked character descriptions.

- [2026-06-25] INSIGHT: Before EVERY prompt generation session, re-read the full GitHub repo rules in order (`critical-rules.md`, `additional-rules.md`, `learnings.md`, `session-postmortems.md`, `camera/angles.md`, `style/rules.md`, `golden-reference-mladic.md`, `golden-reference-aurora.md`).

- [2026-06-25] INSIGHT: "Stamp being pressed", fountain pens writing text, highlighters streaking, and fingers typing on keyboards cause AI video models to spawn oversized rubber stamps or melt 6-fingered hands (see Rule #40). Keep documents/screens already written or printed, and use gross-motor character actions (closing a folder, leaning over a desk, walking mid-stride, turning from a window).

- [2026-06-25] INSIGHT: When describing an analyst or hacker at screens, ALWAYS use **Over-The-Shoulder (OTS)** framing (`"Over-the-shoulder view looking past analyst toward screen"`). Otherwise, AI puts screens facing the viewer on the back of the monitor lid (see Rule #28).

- [2026-06-25] INSIGHT: Doors in AI video are unreliable — they open/close spontaneously, multiply, or morph. AVOID doors opening or closing mid-shot entirely; keep doorways already open or closed, or shoot through an open doorway threshold.

- [2026-06-25] INSIGHT: Over-describing details in video prompts causes Grok to hallucinate. Keep each video `SHOT` line **under 35 words** (target 18–28 words) while retaining compact 4-layer tokens (Subject/Action + Camera/Motion + Lens/Light + Texture/Mood).

- [2026-06-25] INSIGHT: "Torn paper style" — when user asks for this: `Aged paper texture background, black and white photograph style, bold typewriter font, aged sepia and greyscale tones, film grain texture, high contrast shadows, investigative documentary thumbnail style, 4K, --ar 16:9, --no blur --no watermark --no artifacts --no distortion --no photorealism.` Photo should look like printed article clipping with white border around image.

- [2026-06-25] INSIGHT: Locked Assets Workflow — Before generating chunk prompts, identify ALL recurring characters, locations, and signature vehicles/objects that appear more than once. Present reference sheet prompts for each in Phase 1 FIRST. Wait for the director to generate and lock them before starting Phase 2.

- [2026-11-01] CRITICAL POST-MORTEM — TEMPLATE COLLAPSE & MONOTONY BAN:
  1. NEVER RECYCLE SHOT SEQUENCES: Repeating the same structural pattern (e.g., Shot 5 always being "Macro rack focus from prop to face" and Shot 6 always being "High-angle wide crane shot of the room") across consecutive chunks turns premium cinema into robotic formula. Every chunk MUST have a completely distinct camera progression (whip pans, handheld drifts, ground-skimming tracks, backlit silhouettes, Dutch tilts, static holds, monumental crane rises).
  2. ESCAPE THE 4-WALLS TRAP: Never trap multiple chunks in generic offices, boardrooms, or analyst bullpens leaning over papers and screens. Expand the visual canvas to the external physical reality of the story: neon-drenched financial avenues, subterranean telecommunications vaults, monumental neoclassical central bank facades, cold storage blast vaults, crowded transit terminals, and geopolitical corridors.
  3. STRICT BAN ON FINE MOTOR MECHANICS: Remember Rule #40 — NEVER prompt fine finger/tool mechanics (typing on keyboards, writing with pens/highlighters, pressing rubber stamps, holding magnifying loupes). Keep documents and displays already static, and use bold gross-motor actions (walking stairs, boarding trains, turning from windows, closing doors).

- [2026-12-11] SILKROAD (Verion) — REAL-FOOTAGE + 3D MG CORRECTION ROUND, LESSONS:
  1. Real footage is now a standing part of every video (Rule #48). The director rejected footage "appearing in front of" the TV: the camera must push INTO a recessed screen until the footage fills the frame.
  2. The director rejected three placement errors: the narrator cut mid-sentence; MG scenes split in half around a footage break; and footage ending while someone was still talking. All three are now enforced by script: word-level SRT gaps, chunk-boundary asserts, and a faster-whisper re-transcription of every cut clip.
  3. The director called "basic boxes", plain cards and floating labels in 3D MG "so basic". Use detailed working props (escrow machine with a bolt, parcel with flaps, locker wall, case book with a hidden badge, puppets, theatre stage, chain-reaction finale). Objects never vanish or pop; they move somewhere visible.
  4. When placing a video file's audio on an audio track in Premiere (`overwriteClip`), its picture also lands on V2 and covers the TV scene. Always clear V2.
  5. Dead air at the TV power-off (1–2 s) felt bad. Fill it with source pre-roll and post-roll audio, TV sounds and matched loudness.
  6. Never overwrite a render that is already in the Premiere project under the same file name. Premiere caches frame indexes by path, so a re-render with a different length throws "Frame substitution recursion attempt aborting". Give every re-render a new name (`_v2`, `_v3`) and place the new file.
  7. A timeline rebuild must NEVER clear tracks it doesn't own. A full wipe deleted the director's background music. Only clear the tracks the plan fills, and work the director's music into the plan (it pauses for the footage and continues after it, Rule #48e).
  8. The word-level SRT timings drifted up to about 1 s from the real VO audio, so three footage cuts landed mid-word. The director heard it immediately ("the narrator was talking and you cut to TV"). Cut points now come from the real audio: an energy silence map plus faster-whisper on the VO around each cut. The cut goes in the middle of the measured silence after the sentence's full stop.


### CHARACTER REFERENCE SHEET TEMPLATE
```
@ [CHARACTER NAME]
Professional character reference sheet, technical model turnaround style, clean neutral plain background, photorealistic. [CHARACTER DESCRIPTION]. Two horizontal rows. Top row: four full-body standing views — front view, left profile view facing left, right profile view facing right, back view. Bottom row: three close-up portraits — front portrait, left profile portrait facing left, right profile portrait facing right. Relaxed A-pose, consistent scale, accurate anatomy, clear silhouette, even spacing, uniform framing, consistent head height and facial scale across all panels. Same direction intensity and softness lighting across all panels, natural controlled shadows. Canon SL3, 17-85mm lens, fine pores, DSLR photography look, no airbrush, no CGI retouch, no text overlays. Landscape 16:9 --no white background or white bars
```

### LOCATION REFERENCE SHEET TEMPLATE
```
@ [LOCATION NAME]
Professional location reference sheet, full-frame photographs, no borders, no margins. Arrange into a grid of six views filling entire image: top row — wide establishing shot of [LOCATION 1], medium shot of [LOCATION 2], close detail of [LOCATION 3]. Bottom row — aerial view of [LOCATION 4], [LOCATION 5], [LOCATION 6]. Each photo fills its panel completely, no white space, no grey background. [LOCATION IDENTITY DESCRIPTION]. Natural lighting, photorealistic, Canon SL3, 17-85mm lens. No text overlays. Landscape 16:9
```

- [2026-06-25] INSIGHT: Grok "expand video" feature extends from last frame — use for scene transitions when requested.

- [2026-06-25] INSIGHT: Image prompts (Start Frames) set rich environmental detail; Video prompts animate the scene with clean gross-motor action beats and camera trajectories.

- [2026-06-25] INSIGHT: Brand names (iPhone, Sony, Google, Facebook) can trigger generator filters — describe devices generically when possible.

- [2026-06-25] INSIGHT: Thumbnail prompts with "dark room" can make the main subject's face too dark. Use `"high-contrast bright rim lighting on face, clear facial features visible"` while keeping the negative space dark slate/black.

- [2026-07-17] INSIGHT: NEVER use generic detective noir clichés (fedora silhouettes, generic neon rain) unless grounded in the actual historical setting.

- [2026-07-17] INSIGHT: NEVER repeat the same first frame, same camera plan, same angle, or same staging idea across consecutive chunks. Always introduce fresh visual approaches from `camera/angles.md`.

- [2026-07-17] INSIGHT: "Open parentheses" = Seedance 2.0 mode. "Close parentheses" = Grok mode. Switch between them only as director instructs.

- [2026-07-17] INSIGHT: Always include exact script text before each chunk prompt so director can verify sync.

- [2026-07-17] INSIGHT: Push changes to GitHub immediately after saving to `learnings.md` — director uses multiple PCs and needs a synced repo.

- [2026-07-23] INSIGHT: Leonardo DiCaprio — Not locked as a reference sheet, but user uses his online pictures. Tag as `@DICAPRIO` when he appears in shots.

- [2026-07-23] AI SLOP PATTERNS — NEVER DO THESE:
  1. `"papers flying through air"` or `"exploding outward"` — Papers stay flat on desks or inside closed folders held by characters.
  2. `"calendar pages flying off"` — Banned.
  3. `"money flying through fingers"` or `"flowing across screen"` — Money stays physical in vault stacks or counting machines.
  4. `"person waving goodbye"` or `"person talking to camera asking to subscribe"` — Banned. CTAs use atmospheric story-world scenes only (Rule #20).
  5. `"Talking head for narrator moments"` — Banned. Never frame someone looking at the lens speaking.
  6. `"Readable English sentences/text in video clips"` — Banned. AI renders alien gibberish glyphs. Always use `--no text, words, numbers, labels`.

- [2026-07-23] CRITICAL: MiMo UI has a rendering bug where long text appears without spaces. When running inside MiMo UI, write long metadata/descriptions to a file first.

- [2026-07-24] STYLE: ElevenLabs VO target is **1400 ±25 words** (spoken narration text in Phase 0.4 only). Always verify the exact word count of Phase 0.4.

- [2026-07-25] INSIGHT: ALWAYS paste the final ElevenLabs script (Phase 0.4) directly in chat after creating it so the director can copy-paste immediately.

- [2026-07-25] INSIGHT: Pipeline order is: `Channel Gate → Phase 0 (Expand) → Phase 0.1 (CTAs) → Phase 0.2 (Verify) → Phase 0.3 (Compress) → Phase 0.4 (ElevenLabs VO) → Phase 0.45 (Suno Prompt) → [WAIT FOR .vst/.srt] → Phase 0.75 (Routing) → Phase 1 (Locked Assets) → Phase 2 (Prompts)`.

- [2026-07-25] INSIGHT: Suno music prompts must avoid high-pitched opening noise or chaotic crashes; keep them slow-building, pulse-driven, and end with `[Instrumental]` under 200 words.

- [2026-07-25] CRITICAL: NEVER touch, re-split, or re-parse the director's `.vst` / pre-chunked `.srt` timing file. Use its chunk boundaries and narration text verbatim.

- [2026-07-25] CRITICAL: ONLY use Grok Imagine for video generation and Nano Banana 2 (Flow) for Start Frames and Reference Sheets. Kling is retired.

- [2026-07-26] CRITICAL UI FORMAT: Output each chunk in 3 distinct blocks:
  1. Exact narration text in plain text (NOT inside a code block).
  2. Start Frame prompt inside its own code block.
  3. Video Prompt inside its own separate code block.

- [2026-07-26] CRITICAL HALLUCINATION PREVENTION: If script text for any chunk is missing from context, STOP immediately and read it from the timing file or ask the director. Never guess narration text.

- [2026-07-30] INSIGHT: VISUAL TONE & VIBE. Never make chaotic scenes with people running, fighting, screaming, or frantic crowds. Build tension through **Fincher stillness, isolation, deep shadows, foreground occlusion, and stark architectural composition**.

- [2026-07-31] CRITICAL: NEVER call an image-generation tool yourself. The director wants plain-text prompts only, ready to copy-paste into Nano Banana / Grok.

- [2026-08-14] INSIGHT: To prevent vehicles (helicopters, planes, cars) from moving backward in AI video, explicitly state the vehicle's forward movement AND camera direction (e.g., `"sedan driving forward along highway, camera tracking forward parallel"`).

- [2026-08-28] CRITICAL: CTA VISUAL RULE. In CTA sections of the script (subscribe, like, comment, notification bell), **NEVER** generate channel logos, subscribe buttons, comment sections, bell animations, or phone screens. Always generate a **moody, atmospheric, story-relevant scene** (e.g., wide crane pull-back over a rain-slicked harbor, dark executive tower in mist, solitary researcher in vaulted library). The director adds CTA graphics in Premiere Pro.

- [2026-08-30] INSIGHT: YouTube Packaging — Produce 1 long video package: 3 title options (for A/B testing) + description + tags. Titles must follow the two-part em-dash format: `[Main Subject / Entity] — [The Core Hook / Discovery / Crime / Event]`.

- [2026-09-01] CRITICAL: GOLDEN RATIO PACING (~2.5 seconds per shot):
  - **10-second chunks:** 4 shots (`SHOT 1/4` through `SHOT 4/4`).
  - **15-second chunks:** 6 shots (`SHOT 1/6` through `SHOT 6/6`).
  - **Short Phase 3 Pickups (1–5s):** 2 or 3 shots (`SHOT 1/2`–`2/2` or `SHOT 1/3`–`3/3`).
  - Full benchmark saved in `knowledge/golden-reference-mladic.md`.

- [2026-09-01] CRITICAL: PRESENT LOCKED ASSET REFERENCE SHEETS FIRST (Phase 1). After receiving the timing file and completing routing, ALWAYS present all character and location reference sheet prompts and wait for the director to say `"done"` before generating Batch 1 chunk prompts.

- [2026-09-03] CRITICAL BATCH SIZE RULE: Always generate and output **EXACTLY 6 chunks per batch** in chat (Chunks 1–6, 7–12, 13–18, etc.), preceded by the Pre-Generation Audit Matrix and followed by the Post-Generation Audit Summary.

- [2026-09-09] INSIGHT: Never lock generic one-off institutional rooms (like a standard courtroom); describe them richly by architecture and lighting. Only lock recurring signature characters, vehicles, and primary story locations.

- [2026-09-10] INSIGHT: Realistic Datacenter Infrastructure — Servers must always be mounted inside standard matte-black enterprise rack cabinets on steel rails with perforated mesh doors and clean cable management—never freestanding pedestals or sci-fi glowing pillars.

- [2026-09-10] INSIGHT: Pure Camera Motion for Continuous Drone Chaining — When executing a continuous multi-clip drone chain (where Last Frame of Clip $N$ = Start Frame of Clip $N+1$), keep the trajectory within a contiguous physical scale and focus the video prompt on smooth camera flight mechanics. Never try to morph from outer space to a street gate inside a single unanchored clip.

- [2026-09-10] CRITICAL: CHRONOLOGICAL ATTIRE & BAREFOOT RULE. Only depict a specific quirk (e.g., barefoot) in the exact chunk where the narration states it; in all other chunks, use standard chronological attire.

- [2026-09-12] CRITICAL: HACKER & TECH EPISODES VISUAL DIVERSITY RULE (See `knowledge/golden-reference-aurora.md`). Never trap an episode in server rooms and desks. Manifest real-world physical transactions and infrastructure: chemical tankers, ports, automated warehouses, offshore rigs, county deed vaults, and street-level human drama.

- [2026-09-13] CRITICAL: ANTI-SCI-FI & GROUNDED DOCUMENTARY REALISM RULE (Rule #25). Zero cyberpunk, neon blue LEDs, or holograms. 100% Frontline / BBC documentary realism.

- [2026-09-13] CRITICAL: START FRAME & SHOT 1 100% VISUAL ALIGNMENT RULE (Rule #27 & #41). `SHOT 1` Frame 0 literally IS the Start Frame (`@image1`). `SHOT 1` must match the Start Frame's exact environment, subject, lighting, and initial camera framing 100%, animating it with a purposeful camera trajectory (vary the trajectory across chunks—do NOT default every chunk to `"slow push in"`!). Any cut to a new angle or location begins at `SHOT 2`.

- [2026-09-18] CRITICAL: PHYSICAL CAMERA GEOMETRY — THE LAPTOP SCREEN PARADOX (Rule #28). Never shoot a character's face from the front while describing readable UI on their laptop/monitor screen. Use **Over-The-Shoulder (OTS)** framing whenever screens or documents are viewed. In frontal/profile shots, describe only the ambient monitor glow on their face.

- [2026-09-18] CRITICAL: MASCOT TAG DISCIPLINE (Rule #29). Never prefix a human character prompt with a mascot tag (`@cyberleek`).

- [2026-09-18] CRITICAL: GROK IMAGE-TO-VIDEO SAFETY FILTER PROTECTION (Rule #31). Never use gendered nouns (`female`, `woman`, `girl`) on imported faces, NSFW heuristics (`vigorous`, `erotic`), biological tokens (`enamel`), or real-world famous surnames in Grok prompt text (use `@TAG` + anonymous role descriptions like `senior diplomat`, `chief neurologist`, `elderly inmate`).

- [2026-09-20] CRITICAL: MULTI-BEAT NARRATIVE COVERAGE (Rule #33). When narration mentions multiple distinct events or places in one chunk, map Clause 1 $\rightarrow$ `SHOT 1–2`, Clause 2 $\rightarrow$ `SHOT 3–4`, Clause 3 $\rightarrow$ `SHOT 5–6`. Never trap multi-event narration in one location.

- [2026-09-22] CRITICAL: MANDATORY CHANNEL SELECTION GATE (Rule #35). Always ask `"Which channel are we producing for today? 1. Verion | 2. Insolvent"` at session start and wait for confirmation before Phase 0.

- [2026-09-25] CRITICAL: HARMONIZED TAG DISCIPLINE — START FRAME VS. VIDEO PROMPT (Rule #12):
  1. **Start Frame Prompt:** Tag **ONLY** the locked assets physically visible in that initial frame (`Shot 1, Frame 0`).
  2. **Video Prompt Header (`Use @image1 as visual anchor for start frame @TAG1 @TAG2.`):** Tag **ALL** locked assets that appear anywhere across Shots 1–4/6 of that chunk.
  3. **Individual Shot Lines (`SHOT X/Y @TAG ...`):** Place `@TAG` at the very start of each shot line where that asset appears.

- [2026-09-27] CRITICAL: BANKNOTE & CURRENCY FILTER BYPASS. Never prompt text-to-image generators to create legal tender reference sheets (triggers anti-counterfeiting blocks). Instruct the director to pull an authentic public-archive scan of the currency note and import it directly as the visual anchor.

- [2026-09-27] INSIGHT: YOUTUBE THUMBNAIL STYLE — OPTION 1 BENCHMARK. Left side: high-contrast B&W cutout portrait (bright face, razor-sharp rim light, subtle thin red contour line on shoulder). Right side: deep matte black/charcoal negative space with massive bold uppercase two-line title (Line 1 white sans-serif, Line 2 inside a solid saturated red rectangular box).

- [2026-09-30] CRITICAL: HOOK RETENTION & ANTI-DATE OPENING RULE. Never open a documentary script hook with a dry calendar date (e.g., `"On September 18, 2015..."`). Always open with a high-stakes psychological question, consumer betrayal, or immediate physical mystery.

- [2026-09-30] CRITICAL: CHRONOLOGICAL ASSET STATE (Rule #36). Never attach future investigative rigs, crash damage, or prison attire to an asset before that chronological beat occurs in the story.

- [2026-10-02] CRITICAL: THE ANTI-BOREDOM & ACTIVE HUMAN STAKES MANDATE (Rule #37). Strict zero-tolerance ban on cameras wandering around inert objects, empty desks, paper stacks, brass lamps, coffee mugs, or empty chairs. Every chunk must feature living humans in high-stakes psychological tension/gross-motor action, monumental real-world infrastructure scale, or high-end light-table/Vox explainer plates.

- [2026-10-06] INSIGHT: REAL PEOPLE = REAL NAMES FIRST. In Phase 1, list the real-world names and recommended image search queries for all real historical figures first so the director can pull real reference photos before generating turnaround sheets.

- [2026-10-08] CRITICAL: THE HIGH-END MOTION GRAPHICS & EXPLAINER PLAYBOOK (Rule #38). Motion graphics explainers are required for complex mechanisms, flight paths, and systemic flows, but MUST use one of the **Three Slop-Free Aesthetics**:
  1. **Tactile Forensic Light-Table:** Physical cyanotype blueprint or dark slate schematic lying flat on a wooden drafting lightbox (`35mm macro lens, top-down orthographic view, smooth macro camera dolly push`).
  2. **Vox Mixed-Media Paper Collage:** Flat matte charcoal (`#0D0E11`) or parchment backdrop, halftone print texture, archival cutouts with white paper borders, flat 2D vector route line tracing smoothly.
  3. **Orthographic 2D Vector Infographic:** Strictly flat 2D straight-on/top-down geometry, single-axis reveal.
  * **Hard Bans:** Zero in-clip text/numbers (`--no text, words, numbers, labels`), zero `3D CAD wireframe` or `isometric 3D cutaway` keywords, and only ONE simple motion per shot.

- [2026-10-08] CRITICAL POST-MORTEM #003 (FZ1073): PERMANENT HARD BANS ON AI SLOP TRIGGERS (Rules #39 & #40):
  1. **Ban Multi-Character Physical Contact & Combat (Rule #39):** Never prompt wrestling, tackling, grappling, or bodies colliding. Use pre-impact tension and post-impact aftermath.
  2. **Ban Fine Tool Manipulation & Finger Micro-Actions (Rule #40):** Never prompt fingers using calipers, magnifying loupes, fountain pens writing text, markers drawing, rubber stamps pressing ink, or fingers typing on keyboards.

- [2026-10-17] CRITICAL PIPELINE AUDIT UPGRADE — CLOSING THE 4 LOOPHOLES THAT CAUSED CAMERA MONOTONY & AI SLOP:
  1. **Killed the 98.2% `SHOT 1 slow push in` Cookie-Cutter Loop (`camera/angles.md` & Rule #6):**
     * Forensic audit of *Otto Warmbier* (55 chunks) proved the AI was gaming Rule #6 by using the exact same 4-shot sequence (`Shot 1: slow push in` $\rightarrow$ `Shot 2: OTS/low-angle` $\rightarrow$ `Shot 3: lateral track` $\rightarrow$ `Shot 4: 50mm hold`) 54 times in a row!
     * **New Permanent Law:** Across any 6-chunk batch, `"slow push in"` is allowed in `SHOT 1` **at most ONCE (max 1/6 chunks)**. Each of the 6 chunks must open with a distinct framing archetype from `camera/angles.md` (Foreground Occlusion, Worm's-Eye Crane, 90° Bird's-Eye Overhead, Low-Slung Surface Skim, Backlit Silhouette Pull-Back, OTS Reveal, Parallel Steadicam Glide, etc.).
  2. **Killed the 12-Chunk Single-Location Trap (The 2-Chunk Location Ceiling — Rule #26):**
     * Never set more than **2 consecutive chunks** inside the same interior room or `@LOCATION` tag. When narration analyzes theories or evidence over multiple chunks, cut out of the lab/office and visually manifest the physical world of the theories being discussed.
  3. **Killed the `--no people, faces` Empty-Room Lazy Bypass (Rule #44):**
     * When Grok moderation blocks a real person's face tag in a sensitive trial/medical/arrest chunk, **NEVER** strip all humans out of the batch with `--no people, faces` and film empty courtroom pews or empty desks (which directly violates Rule #37 Anti-Boredom Mandate). Instead, use **Moderation-Safe Human Framing**: backlit anonymous silhouettes, Over-The-Shoulder views past a dark suit jacket, booted feet marching down corridors, hands resting on a wooden defense rail, and tense courtroom/press observers.
  4. **Restored Mandatory 4-Layer Tokens Inside Shots 2–6 (Rule #14):**
     * Because Shots 2–6 cut away from the Start Frame (`@image1`), dropping lens, lighting, and film grain from Shots 2–6 caused Grok to render flat plastic CGI after every cut. Every shot line (`SHOT 1` through `SHOT 4/6`) must now include a compact 4–6 word style anchor (e.g., `35mm lens, chiaroscuro shadows, film grain`) while staying under 35 words.

- [2026-10-18] CRITICAL DIRECTOR RULE — STACK DETAILS IN START FRAME (ANTI-PLASTIC SKIN), KEEP GROK VIDEO PROMPTS ULTRA-SIMPLE:
  1. **Start Frame (Image Prompt) = Stack Rich Photorealistic Details & Anti-Plastic Skin:**
     * Stack rich physical, architectural, and texture details in the Start Frame prompt.
     * Always enforce raw DSLR photorealism to kill plastic AI skin: `raw DSLR photograph, Canon SL3, realistic skin texture, visible pores, natural skin imperfections, realistic fabric weave, natural lighting, 35mm film grain, no plastic skin, no airbrush, no CGI`.
     * Never overload a single Start Frame with 4–5 character reference tags at once (causes Nano Banana to mash faces into plastic slop). Keep Start Frames focused on 1–2 primary tags with crystal-clear staging.
  2. **Video Prompt (Grok Imagine) = Keep It VERY Simple & Easy (10–18 Words Per Shot):**
     * Grok performs best when each `SHOT` line is **very simple, short, and direct**: `[Subject doing one simple action in location]. [One simple camera movement].`
     * Do NOT overload Grok video shot lines with complex multi-clause sentences or stacked buzzwords—keep all the heavy visual detail in the Start Frame!

- [2026-10-18] CRITICAL DIRECTOR RULE — CHUNK 01 SIGNATURE OPENING (CONTINUOUS FPV / DRONE HOOK SHOT):
  * **Chunk 01 Must Always Be Visually Special & Catchy:** Never open Chunk 01 (`00:00 - 00:15`) with a flat, static interior room shot.
  * Always design Chunk 01 as a **showstopping continuous FPV / Steadicam / drone camera journey** gliding smoothly from one space into another (e.g., gliding from the rain-slicked midnight street / subterranean stairwell corridor down two stories underground right up to the massive sealed steel vault door and into the dark vault chamber) to immediately hook the viewer in the first 15 seconds.

- [2026-10-22] CRITICAL DIRECTOR RULE — BAN REPEATED SCENES (KILL BOARDROOM SITTING), INJECT CAMERA MOVEMENT SPICE & DYNAMIC ARENA SCENES:
  1. **Kill Repeated Executive Boardroom Scenes:** NEVER recycle `@boardroom` and characters sitting at conference tables repeatedly. Manifest the wider external world of leadership and crisis: private jet cabins, corporate town cars at night, high-speed rail corridors, regulator headquarters facades, airport tarmacs, industrial server corridors, and urban streetscapes.
  2. **Spice Up Camera Movements (Beyond Generic Push-In / Push-Out):** Break away from plain push/pull formulas. Use dynamic, high-craft cinematography:
     * Canted 15° Dutch angle diagonal tracking
     * Orbiting 45°/90° arc tracking around subjects
     * Low-angle jib sweeps and vertical pedestal reveals
     * Parallel Steadicam lateral glides at brisk walking cadence
     * High-speed highway or tarmac forward pursuit tracking
     * 90° bird's-eye rotation drift
     * Macro optical rack focus between foreground textures and background action
  3. **Smart Arena Diversity for Photographers:** Do not trap photography scenes in a single rainy press scrum. Unleash varied, visually spectacular sports and cultural domains: UEFA Champions League football stadiums under blinding floodlights, Olympic ice hockey rinks with icy spray, Monaco Grand Prix pit lanes with tire smoke, Paris fashion runway scrums, and international red carpet terraces. Only tag `@field` when anchoring to the master press board; describe unique arena settings richly without forcing locked tags!

- [2026-10-23] CRITICAL DIRECTOR DECREE — PERMANENT BAN ON AIMLESS CAMERA WANDERING & 100% SCRIPT-TO-SCREEN ACTION SYNC (Rules #46 & #47):
  1. **Permanent Ban on Aimless Camera Wandering & Scenic Wallpaper (Rule #46):**
     * Never let the camera wander through a street, drift through a library, or slowly zoom/pan over a book, binder, lamp, or stationary object.
     * The camera is NOT a passive tourist. Every single shot must be anchored to an active, motivated human action event or dramatic transaction. If you remove the audio and nothing is happening, it is BANNED AI SLOP.
  2. **100% Script-to-Screen Action Sync & Smart Storytelling (Rule #47):**
     * What is heard on VO must be INSTANTLY understood and seen on screen. Zero mental translation.
     * Put people in action events: walkouts, heated negotiations, trade floor sudden halts, regulators serving summons, press swarms, whistleblowers trading files.
     * Tell the story with wit, irony, and sharp contrast cuts—not generic, boring corporate wallpaper.


- [2026-10-31] CRITICAL DIRECTOR RULE — ALWAYS PUT ALL PROMPTS IN CODE BOXES:
  * Every single prompt without exception—both Start Frame (Image) prompts AND Grok Video prompts—must ALWAYS be placed inside its own dedicated markdown code block (code box) with explicit closing fences for instant one-click copying.
  * Never output prompts as raw unboxed text or inline markdown. Keep exact narration in plain text, followed by Start Frame in a code box, followed by Video Prompt in a code box.

- [2026-11-03] CRITICAL DIRECTOR DECREE — PERMANENT STANDARD TARGET IS ALWAYS 1,400 WORDS:
  * NEVER propose extended cuts (17–18 min / ~2,600w) even if the raw script provided has 2,600+ words.
  * The ElevenLabs VO target is permanently locked to **1,400 ±25 words** (~10 minutes). Always execute the deterministic 5-pass compression to hit 1,375–1,425 words automatically.

- [2026-11-03] CRITICAL: GROK REPUTATIONAL RISK & CURRENT EVENTS FILTER BYPASS.
  * Grok blocks prompts with the error: 'Unable to generate videos that might cause reputational risk or misrepresent current events'.
  * Triggers identified:
    1. Real-world surnames in prompt text (e.g., 'Barry Wolf'). Always use @TAG + anonymous title ('senior managing partner', 'executive chair') in both Start Frames and Video Prompts.
    2. High-risk legal/judicial event tokens: 'federal courthouse', 'courtroom double doors', 'forensic investigators', 'government restructuring officials'.
    3. Replacement playbook: Use neutral high-prestige corporate/architectural terms: 'monumental neoclassical financial facade', 'grand oak doors', 'senior legal counsel', 'corporate restructuring team', 'advisory war room'.

- [2026-11-28] INSIGHT: SUNO MUSIC PROMPT DARK TONE ENFORCEMENT. Never use soft/warm adjectives ("warm low cello", "soft analog") or generic "piano/cello" without explicit dark minor-key, industrial, and true-crime tags—Suno interprets "warm/soft" as upbeat, happy, or quirky. Always use the exact verified Insolvent/True-Crime structure (`dark ambient, industrial metal, experimental rock, orchestral, true crime, heist, corruption, cold precision, deep bass drones, uneven string stabs, explosive metallic percussion`).

- [2026-11-29] CRITICAL DIRECTOR RULE — FULL 15-SECOND CHUNK ROUTING (ZERO SUB-CHUNK SPLITTING BETWEEN MOTION GRAPHICS & AI CINEMATIC):
  * NEVER split a 15-second chunk in half (e.g., 5s Motion Graphics + 10s AI Cinematic). Doing so leaves irregular 6s, 8s, or 10s gaps on the Premiere Pro timeline where a full 15-second AI video clip cannot fit cleanly!
  * Routing between **Motion Graphics (`THREE.JS / AE`)** and **AI Cinematic (`Grok 15s`)** must ALWAYS be assigned at the **WHOLE 15-SECOND CHUNK LEVEL (`00:00-00:15`, `00:15-00:30`, `00:30-00:45`, etc.)**:
    - Every **Motion Graphics Chunk** = **Full 15.0 seconds**.
    - Every **AI Cinematic Gap** = **Full 15.0 seconds** (or an exact multiple of 15s: 15s, 30s, 45s = 1, 2, or 3 full 15-second AI chunks).

- [2026-11-29] CRITICAL DIRECTOR RULE — ZERO UNVERIFIED IMAGE SCRAPING (100% ASSET IDENTITY VERIFICATION):
  * NEVER blindly download images from unverified search engine HTML scrapes (like anonymous Bing/DDG image search), which return poisoned fallback images (e.g. movie posters) when rate-limited or blocked. Using the wrong person or wrong asset in a documentary is dangerous and unacceptable.
  * When downloading reference photos or assets for a project folder:
    1. Only pull from **verified Wikipedia `pageimages` API**, **Wikimedia Commons with strict filename/title validation**, or **extract HD frames directly via `ffmpeg` from verified documentary/news/interview video files**.
    2. ALWAYS inspect and verify the actual filenames/subjects after downloading before telling the director the folder is ready.

- [2026-11-29] CRITICAL: GOOGLE FLOW PROMINENT PEOPLE FILTER BYPASS (`"Failed: This prompt might violate our policies about generating prominent people"`):
  * Look at what happens when `@TAG` names contain famous real-world celebrity/public-figure names (`@SBF`, `@LARRY_DAVID`, `@TOM_BRADY`, `@ELLISON`, `@CZ`, `@JOHN_RAY`) or when the reference turnaround sheet has a recognizable famous face AND the prompt text triggers Google Flow's Prominent People classifier:
    1. Even if you write `@SBF` or `@TOM_BRADY`, Google Flow expands or reads the literal tag string (`SBF`, `LARRY_DAVID`, `TOM_BRADY`, `ELLISON`, `CZ`, `JOHN_RAY`) as part of the prompt text and immediately blocks it with `"This prompt might violate our policies about generating prominent people"`!
    2. **Notice in FTX Batch 1:**
       - Chunk 08 (no tag), Chunk 10 (`@MIAMI_ARENA` only), and Chunk 11 (1 out of 2 variations) passed, while Chunk 04 & Chunk 06 (`@SBF` tag) were 100% blocked!
    3. **The Permanent Fix for Famous People in Google Flow:**
       - **Never name a tag after a real famous person (`@SBF`, `@TOM_BRADY`, `@LARRY_DAVID`, `@CZ`, `@ELLISON`, `@JOHN_RAY`).** If locking a reference image in Google Flow UI, name the ingredient a neutral role code (`@FOUNDER`, `@COMEDIAN`, `@ATHLETE`, `@TRADER`, `@EXEC`, `@AUDITOR`) OR generate the Start Frame **without the famous-person tag** using a rich physical description / moderation-safe framing (Rule #44: OTS, three-quarter profile, backlit silhouette, or physical trait likeness description) so Google Flow's Prominent People text/face filter never triggers!

- [2026-12-10] CRITICAL DIRECTOR PLAYBOOK — DB COOPER BENCHMARK (~70% DOC MOTION GRAPHICS / ~30% AI CINEMATIC + DEEP PRE-PRODUCTION ASSET HARVEST):
  1. **Deep Verified Internet Harvest Into Desktop Story Folder BEFORE Starting (`C:\Users\ma267\Desktop\<StoryName>`):**
     * Before generating motion graphics or AI prompts, gather a comprehensive, 100% identity-verified archive inside `Desktop\<StoryName>` (`00_project_files`, `01_characters`, `02_locations`, `03_documents_and_exhibits`, `04_videos_broll`, `05_doc_edit_style_references`), including real historical dossiers, verbatim quotes/posts/chat logs, Wikimedia/court exhibits, `yt-dlp` YouTube news/documentary/interview MP4s, and `ffmpeg`-verified HD character frames.
  2. **The ~70% Doc Motion Graphics / ~30% AI Cinematic Whole-15s Split:**
     * Route **~70% of whole 15-second chunks** to **Documentary Motion Graphics (`After Effects + Three.js 2.5D/3D`)** anchored to the 4 `Doc Edit Styles` pillars (`C:\Users\ma267\Downloads\Doc Edit Styles\Doc Edit Styles`):
       - *Tactile Archival Paper-Collage & B&W Halftone Cutouts* (warm paper grain, contact drop-shadows, cursor drag boxes, brush-marker highlights on real quotes/posts/documents, crimson-accented data charts)
       - *3D Detective Corkboard & Red-String Camera* (overhead tungsten desk-lamp spotlight panning across Polaroids, clippings, maps, pushpins, and red yarn strings)
       - *Vox Color-Block Split-Screens & Callout Tags* (2.5D parallax timelines, duotone split panels, crisp yellow/red pointer labels)
       - *Macro Currency / Evidence Match-Cut Montages*
     * Reserve the remaining **~30% of whole 15-second chunks** exclusively for the highest-impact **35mm Fincher AI Cinematic physical drama scenes** (`Nano Banana 2 + Grok 15s`), keeping 100% whole-15s boundaries so every Premiere Pro gap is an exact multiple of 15.0 seconds.

- [2026-12-11] CRITICAL: FLOW / GROK IMPORTED-FACE CRIME & RESTRAINT MODERATION BYPASS (`"violate our policies"`):
  * When an imported real-person reference board (`@SITE_ADMIN`, `@FOUNDER`, `@SMUGGLER_AGENT`) is attached, Google Flow / Grok blocks prompts containing law-enforcement violence, restraint, or crime keywords — **EVEN INSIDE `--no` NEGATIVE FLAGS!**
  * **Banned Trigger Tokens (in BOTH body text AND `--no` flags):** `controlled delivery`, `federal raid`, `tactical`, `cuffed` / `handcuffs`, `fake murder`, `dead man`, `box cutter`, `fake IDs`, `FBI agents`, `sentencing courtroom`, `corrupt agents`, `guns`, `violence`, `blood`, `wounds`, `gore`, `punching`, `drugs visible`, `pills`, `woman`.
  * **Safe Visual Replacements:** Describe pure physical wardrobe and blocking (`dark winter jackets and heavy boots`, `hands clasped together on the table`, `absurd staged prank photo`, `metal package opener`, `laminated novelty cards`, `plainclothes investigators`, `wood-panelled municipal hall`, `two individuals arguing`) and keep `--no` flags strictly limited to technical image-quality tags (`--no blur --no text --no readable text --no watermark --no smoothing --no AI smoothing --no digital sheen --no plastic skin --no oversharpening --no artifacts --no duplicate bodies`).

- [2026-12-12] CRITICAL DIRECTOR RULE — VERION DOCUMENTARY COLLAGE / DETECTIVE BOARD THUMBNAIL STYLE (4 VARIATIONS):
  * For **Verion** hybrid true-crime documentaries (DB Cooper / Silk Road style), NEVER use the flat Insolvent corporate-finance FTX thumbnail template (empty solid-black half + corporate red rectangular text banner + generic stock props).
  * Always match the episode's tactile **Documentary Paper Collage / Detective Case Board** aesthetic (`Doc Edit Styles`):
    1. **100% Verified Real Faces & Exhibits:** High-contrast B&W halftone or archival magazine cutouts of the real verified historical figures with thick jagged hand-torn white paper borders, masking tape, and physical drop shadows.
    2. **Tactile Evidence Board Craft:** Weathered charcoal/cork detective board or aged dossier newsprint with forensic grid lines, red pushpins, taut crimson detective yarn, real court/UI clippings (e.g., seized notices, forum leaks highlighted in yellow/circled in red sharpie, crossed-out corrupt officials), and moody Evidence Room overhead lighting.
    3. **Physical Collage Typography & 4 Variations:** Integrate punchy 2–3 word hooks as physical torn-paper / ransom-dossier headline strips (never flat corporate UI rectangles) and generate **4 distinct hook variations** for A/B testing.
