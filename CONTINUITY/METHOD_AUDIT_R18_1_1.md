# Compatibility re-audit — Master 18.1.1 / Skill 4.6.2

Owner requested a second audit of the active lightweight fallback. The prior R18.1 audit remains historical.

| Finding | Correction |
|---|---|
| Generic PNG-only template and Skill submit gate could be copied into fallback | Mode-exclusive prompt, Approved Start Frame Workflow, B §13, preflight and ledger now explicitly distinguish main PNG vs fallback JPG derivative/composite/style vs video mode. Exactly three actual images and zero videos in fallback. |
| Generic retry-risk message might be misread as permission to retry unknown jobs | Fallback requires terminal prior job or N/A on first attempt; owner approval alone does not replace terminal verification. New project does not reset canon or ledger. |
| Generic brief might invite baked subtitles | Audio Japanese target-only; subtitle Indonesia/required title/debut/ending overlays POST_ONLY, within 30s, opening exceptions preserved. |
| Resolution/format | Main mode target 1080p or supported 16:9; fallback exactly 1280×720 16:9. Every scene remains exactly 30.000 seconds; no extension, previous_video, splitting, time stretch, extra video generation or automatic retry. |
| QC | Actual inputs and job status PASS before quota; per-item PASS/FAIL/UNVERIFIED and post-render PARTIAL summary do not authorize LOCKED or subsequent production. 1s contact sheet plus complete playback and speech segmentation, preserve actual dialogue counts and canon repeats. |
| Compatibility | Both audio locks, dedicated voice/approved fallback, weapon/damage, adult proportions, arena, camera, battle skill/aura and debut ledger preserved. Full Video Reference Lock still applies to explicit video mode, not forced into image mode. 12×30=360s / separate opening 3×30=90s. |

No scene render, canon change, character image modification or progression update performed. Provider capacity and actual generation success remain unverified. Source Master Parts C/D preserved byte-for-byte.
