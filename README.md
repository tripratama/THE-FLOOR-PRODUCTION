# THE FLOOR — Production Hub (public edition)

Source of truth for production on Muse. This repository contains the original project documents and official visual references; it is not a video generation service, not a model, and is shared publicly at the owner’s request; no extra license is granted.

## 1. Read these files first

- [Master Produksi Terpadu — Revisi 18.1.1](MASTER/THE_FLOOR_MASTER_PRODUKSI_TERPADU.md) — full canon, script, production locks, and technical rules.
- [Skill Video Production — Revisi 4.6.2](MASTER/Skill%20THE%20FLOOR%20Video%20Production.md) — operational rules.
- [Visual Reference Pack guide](VISUAL_REFERENCE_PACK/00_README_UPLOAD_MUSE.md) — asset provenance, visual roles and scene workflow.
- [Scene handoff template](CONTINUITY/01_SCENE_HANDOFF_TEMPLATE.md) — copy and update after each accepted scene.
- [Current production checkpoint](CONTINUITY/CURRENT_CHECKPOINT.md) — historical snapshot; verify against the owner's newest instructions before any generation.
- [Start frames](START_FRAMES/README.md) — exact last decoded frame from an approved prior clip, never an invented stand-in.
- [Access test](ACCESS_TEST.md) — read-only proof of access. Do not generate any clip during the test.

Master Revisi 18.1.1 and Skill 4.6.2 are the active production documents; canon (Master Parts C/D) and existing reference images remain unchanged. This public repository reorganizes the expanded Visual Reference Pack and adds navigation/test/handoff instructions; two third-party visual study sheets have been replaced by original text-only technique notes, without reproducing the private study images. Master and confirmed latest user instructions remain authoritative.

## 2. Visual Reference Pack
All images are under VISUAL_REFERENCE_PACK/. Select assets for the actual target, not a previous battle:
- CHARACTER_REFERENCE.jpg — official main character identity.
- VILLAIN_REFERENCE_FLOOR_01-05.jpg — relevant villain identities.
- GRAPHIC_REFERENCE.jpg — Episode 1 Scene 6 graphic style.
- WEAPON_REFERENCE.jpg — historical weapon example only; actual accepted frame + canon define weapon geometry.
- COMBAT_REFERENCE_STUDY_ONLY.md and BATTLE_SKILL_REFERENCE_STUDY_ONLY.md — public text-only study notes in place of the two private study images. Do not copy distinctive designs/shots/audio. Treat the equivalent JPG paths in Master/Skill/guide as local-only assets; the text notes fulfill their study role here.
- CINEMATIC_CAMERA_REFERENCE.jpg — camera technique study.
- FAMILY_REFERENCE_RAI_MIRA.webp and VILLAIN_REFERENCE_FLOOR_06-10.webp — owner-supplied official latest sheets: Rai/Mira, and Veyk/Mordak/Nox/Sylvara/Silas/Gazan (floors 6–10; floor 9 has two guardians). Original JPG copies remain compatibility references, not alternative designs. KARA_REFERENCE.jpg — load only if relevant to target.
- LOGO_THE_FLOOR.png — generic official overlay asset during post-production, not mandatory generator input. TITLE_EPISODE_01_MALAM_DESA_TERBAKAR.webp — owner-supplied official E01 title card; do not reuse its Episode 1 text in another episode.

The nine original THE FLOOR image assets from the initial public pack remain unchanged. Three later owner-supplied WEBP images (villains floors 6–10, Rai/Mira, and Episode 1 title card) are also preserved byte-for-byte. Two third-party study-image sheets are not published; notes substitute for them. No videos, audio, character redesigns or copyrighted soundtrack files are included. The story and original visual assets are public at the owner’s explicit request. Do not infer a license to reuse them; keep private-source study files, credentials and any sensitive production material out of this public repository.

## 3. Workflow for each Muse account

1. Use authorized repository read access; no passwords, secrets, or tokens in prompts, files, or commit history. Read current branch/commit, verify real file content and locally accessible image bytes. If access fails, stop and report; do not pretend to have read the repo.
2. Confirm target, prior accepted clip, actual PNG, continuity state and any pending job. Update the handoff only with verified facts. Do not overwrite or reopen LOCKED scenes.
3. Default PORTABLE_IMAGE_MODE: actual prior-end PNG + relevant official character/graphic references only when supported. No video input. Study sheets and text are planning material, not automatic generator attachments. A GitHub link alone does not establish that an image is bound to a generator; the Muse app must retrieve the real image and attach it in the supported input field. If unable, report what needs manual upload.
4. Apply the successful E03S05 method: exact prior accepted PNG, official full-body targeted crops and scale-comparison anchor where relevant; preserve adult proportions and Scene 6 2D style. Fresh 30-second clean plate, no baked text or blur bands. After render, add sharp JP-synced Indonesian subtitles and canon overlays in post only. Use 1-second QC contact sheets + last decoded frame, full motion/audio playback and metadata; do not count editing/QC as an extra video job. See [method audit](CONTINUITY/METHOD_AUDIT_R18.md).
5. **Alternative only:** [Lightweight 3-image fallback](CONTINUITY/METHOD_AUDIT_R18_1.md), after explicit user choice and terminal previous job status. New clean project, exact prior PNG-derived JPG + single official two-character full-body scale composite + Scene 6 graphic, exactly 3 images/0 videos, 30.000s 1280×720; compact complete canon brief, clean plate, fresh target audio, post-only overlays and 2-layer QC. No auto retry, no duplicate pending jobs, no extra image binding. Select only one mode; approval does not override terminal status gate. PARTIAL is not LOCKED. [Follow-up compatibility audit](CONTINUITY/METHOD_AUDIT_R18_1_1.md).
6. Use 30 seconds standalone, 16:9; no extension, previous_video, timeline shortening, or automatic retry. Apply both audio locks, voice identity channel or user-approved alternative, fresh target Japanese dialog and Indonesian subtitles. Follow all Master/Skill constraints, including weapon topology, damage, aura, canon and camera.
7. After accepted clip, save new exact ending PNG in START_FRAMES/ and update CONTINUITY/ with current handoff and confirmation. Keep prior accepted PNGs and status history. Repository read access is sufficient for Muse; owner controls writes.
8. Do not put API keys, tokens, passwords or private voice identity sample files in GitHub. This repository is public by owner choice; Muse may use read-only public access if supported. Do not grant write access or publish secrets simply to pass a test.

## 4. Versioning

Initial import: Master 17 + Skill 4.5 + Visual Reference Pack V1. Active: Master 18.1.1 + Skill 4.6.2; pack images unchanged; targeted crops derived as needed. Update these files only on explicit approved revisions. Use meaningful commit messages. Keep 30 seconds per scene. No generation during GitHub access verification.
