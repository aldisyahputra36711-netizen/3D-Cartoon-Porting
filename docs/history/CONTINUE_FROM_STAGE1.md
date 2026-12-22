# CONTINUE FROM STAGE 1 — Cartoon Shorts Kit Web Port

**Purpose:** Resume the existing porting work in a new Claude Web session. This is a continuation checkpoint, not a request to restart the project.

## 1. Files to treat as authoritative

The uploaded `cartoon-shorts-web_tahap1_resume.zip` contains the current adapted project. Work from that archive, not from a fresh copy of the original project.

Read these files first:
1. `cartoon-shorts-web/PORTING_REPORT.md`
2. `cartoon-shorts-web/FEATURE_PARITY_MATRIX.md`
3. `cartoon-shorts-web/PORT_CHANGES.diff`
4. `cartoon-shorts-web/README.md`
5. `cartoon-shorts-web/SKILL.md`
6. `cartoon-shorts-web/tests/results/noblender.json`

The separate uploaded `PORTING_REPORT.md` and `FEATURE_PARITY_MATRIX.md` are matching status snapshots. If they disagree with the copies inside the ZIP, identify the discrepancy instead of silently choosing one.

## 2. Verified checkpoint — 22 December 2026

- Current project state: **Stage 1, source/runtime adaptation; no real 3D render yet**.
- Runtime profile in the previous session: **Profile C (Source and Export)**; Blender availability level **D**.
- Previous environment: Ubuntu 24.04 x86_64, Python 3.13.18, 2 vCPU, approximately 7.8 GB RAM, no GPU.
- No Blender executable was found. `bpy` was not installed.
- A compatible `bpy==5.3.1` wheel was listed on PyPI for CPython 3.13, approximately 427.6 MB. It was **not installed**. User approval is still required before attempting this large installation.
- Blender download host and several asset services were blocked in the previous environment. PyPI/GitHub were accessible. This may differ in a new session.
- FFmpeg 6.1.1 was present in the previous environment.
- The previous session reported 15/15 tests passing in `tests/results/noblender.json`. Important: several tests used fixtures/fake renderers and prove pipeline utilities, not real Blender rendering or finished-short quality.
- A set of 300 rig-part PNGs was reported pixel-identical to the supplied originals. This is not proof that the 3D character rig renders correctly.
- The current archive includes the ported source, `PORT_CHANGES.diff`, tests, logs, references, report, and feature parity matrix.

## 3. What is complete and what is not

The feature matrix currently records 62 feature rows:
- 11 FULLY PORTED
- 7 ADAPTED
- 5 NOT PORTABLE
- 39 NOT TESTED
- 0 PARTIALLY PORTED

Do not present these counts as full production completion. No finished short has been produced.

Completed work includes source audit and selected portability edits, runtime detection/runner/asset import/render queue/font helpers, and no-Blender fixture tests. The exact changed files and evidence are in `PORTING_REPORT.md` and `PORT_CHANGES.diff`.

Not yet verified: a real `bpy` scene render, 2D card lighting and real shadows, Blender character rig/IK/keyframes, environment construction, EaseCam/EaseTurn in Blender, real rendered video, and full-resolution output.

## 4. Exact next actions

Do these in order. Do not restart the original audit or rewrite the project from scratch.

1. Extract the uploaded Stage 1 archive into a new working directory. Preserve it unchanged as the checkpoint; make a separate working copy for edits.
2. Read the status files listed above and confirm that the archive matches this checkpoint.
3. Run only the current-session runtime probe first:
   `python runtime/detect.py`
   The previous session's environment facts must not be assumed to hold in this session.
4. If `bpy` is absent, report the exact installation plan and ask the user for explicit approval before installing. The previously identified candidate was `pip install bpy==5.3.1` (about 427.6 MB, requires compatible CPython 3.13 / Linux wheel). Re-check compatibility and package availability in the current session before asking. Do not install without approval.
5. If installation is approved and succeeds, run:
   `python runtime/detect.py --probe`
   Only a real Blender-rendered test frame qualifies as proof of Blender rendering. If the probe fails, capture the exact error and remain in Profile C or the appropriate detected profile.
6. After a successful real render probe, run focused Blender smoke tests, beginning with a minimal cube/camera/light/material scene and PNG render. Then test the original camera-facing card, scene lighting and real shadows, followed by a basic original-compatible rig/keyframe test.
7. Continue through the original feature matrix in priority order. Update each row only with evidence. Preserve all original code and use versioned changes; do not overwrite approved outputs.
8. If Blender remains unavailable, continue source-level portability and documentation only. Do not substitute another renderer or fake Blender output.

Do not rerun the entire five-minute no-Blender test suite merely to recreate already packaged results, unless the source changed, a test result is missing, or the current environment materially differs and the test is needed to diagnose it. Do not redo the 31-video research or source inventory unless a source file is missing or an audit inconsistency is found.

## 5. Session and token management

This project is too large for one long Claude response. Work in bounded milestones. At the end of each milestone:
- Save all changed files in the project folder.
- Update `PORTING_REPORT.md` and `FEATURE_PARITY_MATRIX.md`.
- Create `CHECKPOINT.md` containing completed work, exact next command, blockers, pending approvals, and changed files.
- Package the working project into a new versioned ZIP, e.g. `cartoon-shorts-web_stage2.zip`.
- Never rely on temporary files or installed packages surviving into a new session.

Do not spend tokens re-explaining the entire source. Give a short status update and continue from the next action.

## 6. Instructions for Claude in the new session

You are resuming an existing engineering project. The files in the Stage 1 archive and this checkpoint are the context. Do not start from the original porting prompt and do not repeat completed work.

First verify the uploaded archive and current runtime. Then continue from **Exact next actions, step 3** above. The immediate goal is to determine whether this new session can install and genuinely render with Blender Python (`bpy`). Ask permission before the 427.6 MB installation if it is still required.

Before doing any long or expensive operation, state its purpose, approximate download/resource cost, and expected output, then obtain approval. Be exact about what ran and what did not. Never claim a real Blender render without an actual rendered image file that you can inspect.
