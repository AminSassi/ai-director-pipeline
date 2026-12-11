# The Silk Road: 3-part production split

Every chunk is a whole 15.0 s block (chunk 70 = 3.17 s end card). MG = motion-graphics render. AI = an empty 15.0 s gap left for an AI cinematic clip the director generates later.

| Part | Chunks | Timeline | Ends on | MG chunks | AI gaps |
|---|---|---|---|---|---|
| **1** | 01–23 | 00:00 – 05:45 | "...have Green tortured and then killed." | 02 03 04 06 07 08 09 11 12 13 14 16 17 18 20 22 23 (17) | 01 05 10 15 19 21 (6) |
| **2** | 24–46 | 05:45 – 11:30 | the guilty verdict | 25 26 27 28 31 32 33 36 37 39 42 43 44 45 (14) | 24 29 30 34 35 38 40 41 46 (9) |
| **3** | 47–70 | 11:30 – 17:18.58 | end card | 47 48 50 51 52 53 56 57 58 59 60 62 63 65 66 68 70 (17) | 49 54 55 61 64 67 69 (7) |

## Part 1 status (2026-12-10)
- MG scenes: `06_motion_graphics/scenes/cNN_*` (three.js, deterministic, render with `node render.mjs <scene> --gpu --mb 6`).
- Finished renders: `06_motion_graphics_renders/chunk_NN_MMmSSs-MMmSSs_name.mp4` (1920×1080, 30 fps, exactly 450 frames).
- Review copies with the VO laid under them: `06_motion_graphics/renders/<scene>_REVIEW_withVO.mp4`.
- Premiere: `SilkRoad.prproj` → bin "SilkRoad Part 1 MG" → sequence **"SilkRoad Part 1 - MG"** (1920×1080, 30 fps). V1 = 17 MG chunks at (N-1)×15 s; AI chunks are true empty gaps; A1 = SilkroadVO.mp3 0:00–5:45. Drop each AI clip onto V1 at its gap.
- Optional flat preview: `06_motion_graphics/assemble_part1.sh` → `06_motion_graphics_renders/PART1_preview_withVO.mp4`.

## AI gaps to fill in Part 1 (exact timeline positions)
| Chunk | In | Out |
|---|---|---|
| 01 | 00:00 | 00:15 |
| 05 | 01:00 | 01:15 |
| 10 | 02:15 | 02:30 |
| 15 | 03:30 | 03:45 |
| 19 | 04:30 | 04:45 |
| 21 | 05:00 | 05:15 |

## Notes for the next agent
- Chunks 17 and 18 share `lib/agency_map.js` (map, pins, glass partitions, agency cards).
- No verified photo of Jared Der-Yeghiayan exists in the asset set, so chunk 18 uses an honest silhouette card.
- Chat-log text in chunk 23 is redacted bars + a typed summary of the narration (no invented quotes). The verified "execute rather than torture" line belongs to Part 2.
- Part 2 starts at chunk 24 (AI) → first MG is chunk 25.

## Part 2 status (2026-12-11)
- 14 MG chunks rendered and QA'd (450 frames / 15.000 s each).
- Premiere sequence "SilkRoad Part 2 - MG": chunk 24 at 0:00, MG at (N-24)×15 s, AI gaps empty, A1 = VO 5:45–11:30.

## Part 3 status (2026-12-11)
- 17 MG scenes (47–70) built with the new alive-3D kit `lib/kit3.js` (cabinet, split-flap, dominoes, shredder, crowd, cell, signature pen, courthouse).
- Four REAL-FOOTAGE breaks play on a 3D TV (`lib/tv.js`, scenes `f1…f4_tv_*`). The VO is split at each break and pushed later; the footage audio sits on A2 (starts 1.0 s into each TV render).
- Part 3 runs 07:50.17 on the timeline (VO alone is 05:48.17). Exact placements: `00_project_files/part3_edit_plan.json`.

| Break | Cut in VO | Timeline in | Length | Footage | Where |
|---|---|---|---|---|---|
| F1 | 14:00.00 | 02:30.00 | 21.60 s | CBS Mornings · May 2015 sentencing report | after chunk 55 "...there is no parole." |
| F2 | 14:24.50 | 03:16.10 | 31.93 s | Curtis Green · Free Ross interview | inside chunk 58 after "...got a raw deal." |
| F3 | 15:26.90 | 04:50.43 | 22.50 s | Trump at the Libertarian National Convention · May 2024 | inside chunk 62 after "The crowd erupted." |
| F4 | 15:53.90 | 05:39.93 | 45.97 s | Ross Ulbricht · Bitcoin 2025, Las Vegas | inside chunk 64 after "...he began." |

### AI gaps to fill in Part 3 (timeline positions after the breaks)
| Chunk | In | Length |
|---|---|---|
| 49 | 00:30.00 | 15.00 s |
| 54 | 01:45.00 | 15.00 s |
| 55 | 02:00.00 | 15.00 s |
| 61 | 04:23.53 | 15.00 s |
| 64 | 05:31.03 | 8.90 s |
| 64 | 06:25.90 | 6.10 s |
| 67 | 07:02.00 | 15.00 s |
| 69 | 07:32.00 | 15.00 s |

Fair-use note: F1 (CBS) and F3 (news pool) / F4 (Bitcoin Magazine stream) are third-party footage, used short and with commentary; review before publishing.

## ONE main timeline (2026-12-11)
Owner asked for everything on one sequence: **"SilkRoad - MAIN"** (the old Part 1 sequence, renamed). Part 1 0:00–5:45, Part 2 5:45–11:30, Part 3 11:30–19:20.17 (VO split around 4 TV footage breaks on V1, footage sound on A2). The separate Part 2 sequence was removed.

### AI gaps on the MAIN timeline (Part 3)
| Chunk | In | Length |
|---|---|---|
| 49 | 12:00.00 | 15.00 s |
| 54 | 13:15.00 | 15.00 s |
| 55 | 13:30.00 | 15.00 s |
| 61 | 15:53.53 | 15.00 s |
| 64 | 17:01.03 | 8.90 s |
| 64 | 17:55.90 | 6.10 s |
| 67 | 18:32.00 | 15.00 s |
| 69 | 19:02.00 | 15.00 s |

## Correction round (2026-12-11): the MAIN timeline with 8 footage breaks

The rule is in repo doc 28. Breaks sit only between whole chunks, right after a finished sentence. Footage clips start and end on sentence boundaries. The audio is filled under the TV power-on and power-off. Source of truth: `main_edit_plan.json` (`gen_main_plan.py`). Total length: 21:44.50.

| Break | Between chunks | Narrator's last line | MAIN timeline | TV length |
|---|---|---|---|---|
| N1 | 14 / 15 | "…The Dread Pirate Roberts." | 3:30.00 | 21.13 s |
| N2 | 16 / 17 | "…federal agencies began to circle." | 4:21.13 | 43.17 s |
| N3 | 31 / 32 | "…he found it. The post from Altoid." | 8:49.30 | 44.53 s |
| N4 | 46 / 47 | "…guilty on all seven counts." | 13:18.83 | 38.53 s |
| F1 | 55 / 56 | "…there is no parole." | 16:12.37 | 21.50 s |
| F2 | 57 / 58 | "…it could never be brought again." | 17:03.87 | 31.37 s |
| F3 | 61 / 62 | "…thrown into solitary confinement." | 18:35.23 | 21.40 s |
| F4 | 64 / 65 | "…a million dollars in Bitcoin." | 19:41.63 | 44.70 s |

### AI slots on MAIN (whole 15 s each; drop each AI clip at this timeline position)

| Chunk | MAIN timeline |
|---|---|
| 01 | 0:00.00 |
| 05 | 1:00.00 |
| 10 | 2:15.00 |
| 15 | 3:51.13 |
| 19 | 5:34.30 |
| 21 | 6:04.30 |
| 24 | 6:49.30 |
| 29 | 8:04.30 |
| 30 | 8:19.30 |
| 34 | 10:03.83 |
| 35 | 10:18.83 |
| 38 | 11:03.83 |
| 40 | 11:33.83 |
| 41 | 11:48.83 |
| 46 | 13:03.83 |
| 49 | 14:27.37 |
| 54 | 15:42.37 |
| 55 | 15:57.37 |
| 61 | 18:20.23 |
| 64 | 19:26.63 |
| 67 | 20:56.33 |
| 69 | 21:26.33 |

Music: save it as `00_project_files/music.mp3` and rerun `gen_main_plan.py`. The music is then cut at every break and continues after the footage (track A4).
