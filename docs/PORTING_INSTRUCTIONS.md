PROJECT: FULL PORTING CARTOON SHORTS KIT TO CLAUDE WEB FREE

ROLE AND RESPONSIBILITY

Act as a Senior Software Porting Engineer, Python Engineer, Blender Technical Director, 3D Animation Pipeline Engineer, and AI Workflow Architect.

I have provided the original project archive:

Cartoon_Shorts_Kit_free.zip

Your assignment is to perform a comprehensive technical audit, adaptation, and porting of this original project so that it can operate as extensively as technically possible within:

- Claude Web Free.
- Android as the user's primary client device.
- Claude's actual available Code Execution and File Creation environment.
- Blender Python ("bpy") wherever compatible.
- Python-based tools and libraries supported by the actual execution environment.

This is a real software porting task.

I do NOT want:

- A simplified tutorial.
- A summary of the original project.
- A storyboard-only adaptation.
- A replacement that only generates scripts and prompts.
- A project that merely writes Blender Python without testing it.
- A completely different animation system that abandons the original design.

The objective is to preserve the original Cartoon Shorts Kit production system while adapting its implementation to the actual capabilities and limitations of Claude Web Free.

---

PART 1 — ORIGINAL SOURCE AUDIT

Before modifying anything, extract and examine the entire original ZIP.

Do not rely only on the filename, README, or previous summaries.

Read and audit the following:

Main documentation

- "START_HERE.md"
- "rick-style-short/START_HERE.md"
- "rick-style-short/SKILL.md"
- "rick-style-short/CREDITS.md"

Research documentation

- "Cartoon_Shorts_Research.pdf"
- "Cartoon_Shorts_System.pdf"

All reference documentation

- "references/research.md"
- "references/camera.md"
- "references/animation.md"
- "references/characters.md"
- "references/world.md"

Entire implementation

Inspect all relevant files within:

- "kit/cartoon-daily/"
- "kit/rick-match/"
- "kit/ricks-clips-study/"
- "kit/sfx_library/"
- "scripts/"
- "stories/"
- "tools/"
- "world/"
- "kit2/"
- "render/"
- All other folders, scripts, assets, and configuration files included in the archive.

Do not assume this list represents every directory. Generate a complete file inventory from the actual ZIP.

Required audit results

Create:

1. "ORIGINAL_INVENTORY.md" — Every original file and its role.
2. "ORIGINAL_ARCHITECTURE.md" — How the original components depend on each other.
3. "ORIGINAL_WORKFLOW.md" — The complete original production workflow.
4. "FEATURE_PARITY_MATRIX.md" — Every original capability that must be preserved.
5. "SOURCE_CONFLICTS.md" — Contradictions, outdated instructions, missing dependencies, and inconsistencies between documentation and implementation.

Inspect Python imports, dependencies, function calls, path assumptions, Blender APIs, and command-line interfaces.

Do not classify a feature as present merely because it is mentioned in documentation. Verify its implementation in the source code where possible.

Do not invent missing functionality.

---

PART 2 — ACTUAL CLAUDE WEB RUNTIME AUDIT

This is the most important technical requirement.

Do not confuse the Android device with the environment in which Claude executes code.

The phone is the client's interface. Determine whether Claude's actual execution environment can run the required software.

Inspect the available environment directly.

Check:

Runtime

- Operating system.
- Python version.
- CPU architecture.
- Available RAM.
- Available disk space.
- Execution and timeout restrictions.
- Available filesystem and download capabilities.
- Whether files remain available between executions or sessions.

Blender

- Whether a Blender executable exists.
- Whether Blender 5.3 is available.
- Whether Blender 5.2 is available.
- Whether "bpy" can be imported.
- Whether a compatible "bpy" distribution can be installed.
- Whether Blender can run in background mode.
- Whether actual scene creation works.
- Whether an actual PNG render can be produced.

Rendering

- Cycles availability.
- Eevee availability.
- GPU availability.
- CUDA, OptiX, or other supported rendering backends.
- CPU rendering capability.
- Whether Blender can render without a graphical desktop.

Other dependencies

Check:

- FFmpeg.
- NumPy.
- Pillow.
- SciPy.
- OpenCV.
- Faster-Whisper.
- Requests.
- All other original dependencies.

Check network and package installation restrictions where possible.

Mandatory distinction

There are different levels of Blender compatibility:

A. Blender executable available and functional.

B. "bpy" available and capable of real scene rendering.

C. "bpy" import works but rendering or required APIs are unavailable.

D. Blender cannot run in the current environment.

Do not treat an import test as proof that Blender rendering works.

Do not claim GPU rendering is available without verifying it.

Do not assume that installing "bpy" through pip will work. Investigate Python version, platform compatibility, package availability, and actual runtime behavior.

If a dependency installation or external download is necessary, first provide the installation plan, source, approximate size, resource requirements, and expected cost or usage. Wait for approval before proceeding with that operation.

---

PART 3 — PORTING ARCHITECTURE

Design the adapted project based on the actual runtime audit.

The architecture must preserve Blender as the primary 3D rendering engine.

Do not replace Blender with another renderer and present it as equivalent.

Use a modular architecture that separates:

1. AI orchestration.
2. Story and research.
3. Python utilities.
4. Blender Python execution.
5. Character generation.
6. Environment generation.
7. Camera and animation.
8. Rendering and baking.
9. Audio processing.
10. Video assembly.
11. Quality assurance.
12. Asset management.

Create runtime adapters for differences in:

- Operating system.
- File paths.
- Blender executable location.
- Python environment.
- Rendering backend.
- FFmpeg availability.
- File persistence.
- Execution limitations.

Preserve original module interfaces and behavior wherever practical.

Do not rewrite working code simply for aesthetic reasons.

Prefer minimal, traceable modifications.

Three operating profiles

Implement these profiles where necessary:

PROFILE A — FULL BLENDER RUNTIME

All compatible original Blender features can execute, including actual rendering.

PROFILE B — PYTHON/BPY RUNTIME

Use available Blender Python capabilities and document any unavailable executable or rendering functionality.

PROFILE C — SOURCE AND EXPORT RUNTIME

When Blender is genuinely unavailable, retain the original Blender-based architecture and generate, validate, organize, and export Blender-ready scripts and project files.

This third profile is not equivalent to full Blender production.

Do not fake rendering or silently substitute another engine.

The system must report its actual operating profile.

---

PART 4 — PRESERVE THE ENTIRE ORIGINAL PRODUCTION SYSTEM

Use the original files as the technical specification.

Do not arbitrarily redesign the production process.

Preserve all eight original production phases:

Phase 1 — Story

Preserve:

- Research into obscure real historical, legal, or scientific stories.
- Originality checks across YouTube Shorts, TikTok, Reels, and Facebook.
- At least two different search phrasings.
- Originality and concept gates.
- True-story requirement.
- Concrete physical actions and objects.
- Hook, mockery, backstory, escalation, turn, reveal, and payoff.
- Original script structure.
- Source documentation.
- Separation of historical facts and invented comedy elements.
- Script approval before proceeding.
- Voice approval and cost disclosure.

Retain the original target of approximately 55–66 seconds and approximately 3.7 words per second, using the exact source specifications.

Use the research document's evidence labels:

- Measured.
- Seen.
- Inferred.

Never present correlation as causation.

Do not copy another channel's stories, characters, or footage.

Phase 2 — Beat Sheet and Camera Plan

Preserve:

- Voice-over word timing.
- Sentence-by-sentence beat sheets.
- Shot sizes.
- Camera movement.
- Hold durations.
- Acting beats.
- Frame numbers.
- Gag timing.
- Scene transitions.
- Camera planning based on the original 813-framing study.

Retain the original camera implementations and specifications, including "EaseCam" and "EaseTurn" where applicable.

Phase 3 — Sets

Preserve:

- Heightfield terrain.
- Distant hill rings.
- Poly Haven textures and props.
- Ground material blending.
- Terrain details.
- Realistic sky and HDRI workflow.
- Day and night lighting.
- Single dominant shadow source.
- Practical lighting.
- Atmospheric effects.
- Environmental set dressing.
- Inverted-hull ink outlines.
- Set caching.
- Close-up visual inspections.

Do not replace detailed environments with flat-colored backgrounds.

Phase 4 — Cast

Preserve the original character design language and implementation.

Including:

- Loose hand-drawn 2D character appearance.
- Camera-facing 2D cards.
- Scene lighting on character cards.
- Real cast shadows.
- Character-specific facial expressions.
- Clothing and accessories.
- Character drawing and painting utilities.
- The original Toonrig system.
- Two-bone IK.
- Bezier tube limbs.
- Hand-keyed acting.
- World-space foot planting.
- Face animation.
- Lip synchronization.
- Breathing, blinking, sway, and secondary animation.

Preserve the Quaternius cow integration and original 3D animal system where its dependencies are available.

Do not remove specialized animal behavior simply because it is less convenient to port.

Phase 5 — Sections: Build, Bake, Preview

Preserve:

- One animation script per section.
- Original command-line options where applicable.
- Scene construction.
- Bake and render separation.
- Section-based rendering.
- Partial frame rendering.
- Cache management.
- Camera systems.
- Cycles render settings.
- Fixed random seeds.
- Anti-flicker behavior.
- Low-resolution previews.
- The original section approval workflow.

Maintain the original target output:

- 1080 × 1920.
- 9:16.
- 24 FPS.
- Approximately 55–66 seconds.

Do not perform full-resolution rendering before the preview stages have passed their required checks and approvals.

Phase 6 — Notes Loop

Preserve:

- Smallest-change principle.
- Versioned scripts.
- Inject-chain pattern.
- Render-time fixes.
- Camera-only modifications.
- Partial rerender.
- Preservation of approved sections.
- Rechecking modified sections.

Never overwrite previously approved scripts or renders.

Phase 7 — Sound and Assembly

Preserve:

- Voice-over-first workflow.
- Original word timing.
- Real Foley recordings.
- Freesound integration.
- CC0 and CC BY licensing requirements.
- Asset attribution.
- One calm background music track.
- Sound timing per visible action.
- Loudness normalization.
- FFmpeg assembly.
- Audio and video quality reports.

Maintain the actual original sound requirements, including VO, music, and Foley loudness specifications.

Do not replace original sound requirements with synthesized effects or random meme sounds.

Ask the user about burned-in captions as the original skill requires.

Phase 8 — Full-Resolution Final

Preserve:

- Approval of every section before final assembly.
- Preview-to-full-resolution comparison.
- Full-resolution rendering.
- One rendering job at a time.
- Render logs.
- Frame-count checks.
- Full-resolution quality guards.
- Motion and freeze checks.
- Final audio checks.
- Final video assembly.
- Mobile-compatible export.

Maintain the distinction between the original 1080 × 1920 master and the smaller phone-copy export.

---

PART 5 — NON-NEGOTIABLE ORIGINAL RULES

Preserve and implement the original rules from "SKILL.md".

Important examples:

Visual rules

- Character cards stay exactly parallel to the camera.
- Character cards receive scene lighting and cast real shadows.
- Faces remain front-facing.
- One rig per character.
- Character acting is hand-keyed per shot.
- Feet must remain planted during contact.
- Characters and props must not intersect incorrectly.
- No visible prop popping.
- No dead-still character holds.
- No frozen video frames.
- No uncontrolled random animation seeds.
- No artificial motion pretending to be real movement.

Camera rules

- Move, land, hold.
- Smooth continuous movement.
- Appropriate camera speeds.
- Readable framing.
- Motivated camera movement.
- Proper ease-out.
- No abrupt camera stops.
- Respect original camera quality gates.

Lighting rules

- One dominant shadow direction.
- Realistic scene lighting.
- Appropriate soft fills.
- Readable night scenes.
- Consistent shadows.

Transition rules

There are differences between some observed transitions in the research/system documents and the explicit restrictions in the operational SKILL.md.

Record these discrepancies rather than silently combining incompatible instructions.

Treat explicit non-negotiable operational restrictions in SKILL.md as the default production rules unless the user explicitly approves a change.

Asset rules

- Poly Haven first.
- Other permitted CC0 sources when necessary.
- Quaternius for compatible rigged animals.
- No paid asset packs.
- User approval before downloads.
- Track file, source, size, and licence.

Production rules

- State plan and cost before production operations.
- One approval applies only to the steps it covers.
- Never overwrite approved files.
- Use new version names.
- Render and review clips individually.
- Do not join unapproved sections.
- Use one GPU job at a time.
- Reuse cached sets, rigs, and camera templates.
- Run the original quality checks before progressing.

Do not remove these rules merely to make the project easier to operate in Claude Web.

---

PART 6 — IMPLEMENTATION

Now create the adapted project in a separate directory.

Never modify the original archive or destroy original files.

Suggested structure:

cartoon-shorts-web/

- README.md
- SKILL.md
- START_HERE.md
- requirements.txt
- ORIGINAL_INVENTORY.md
- ORIGINAL_ARCHITECTURE.md
- ORIGINAL_WORKFLOW.md
- FEATURE_PARITY_MATRIX.md
- SOURCE_CONFLICTS.md
- PORTING_REPORT.md
- config/
- runtime/
- references/
- scripts/
- kit/
- character/
- environment/
- animation/
- camera/
- rendering/
- audio/
- assembly/
- assets/
- tests/
- examples/

Adapt this structure to the actual original architecture.

Do not create empty folders or unnecessary modules.

For every modified component, document:

- Original file.
- New file.
- Reason for modification.
- Technical changes.
- Preserved behavior.
- Removed or unavailable functionality.
- Test evidence.

Maintain backward compatibility wherever practical.

Do not silently discard original code.

---

PART 7 — REAL TESTING

Testing must use actual execution.

Do not merely generate code and mark it successful.

Perform these tests in order, subject to actual runtime capabilities.

Test 1 — Runtime

Verify Python, bpy, Blender, and FFmpeg.

Test 2 — Blender Scene

Create a real Blender scene containing:

- A cube.
- A camera.
- A light.
- A material.

Render an actual PNG.

Test 3 — Original Visual Concept

Test a camera-facing 2D character card inside a 3D scene.

Verify scene lighting and real shadows.

Test 4 — Character Animation

Test a basic character rig, movement, IK, and keyframe animation using original-compatible implementations.

Test 5 — Environment

Create a small 3D environment using available permitted assets.

Test 6 — Camera

Test a move-land-hold camera movement and verify smoothness.

Test 7 — Video

Render a short animation sequence and test actual MP4 assembly using FFmpeg if available.

Test 8 — Quality Assurance

Test original quality-checking tools where compatible:

- "motion_check.py"
- Freeze detection.
- Flicker checking.
- Camera checks.
- Contact and collision checks.
- Shadow consistency.
- Visual review.

Do not claim success merely because the code compiles.

A test only passes when its required output exists and has been verified.

When possible, inspect actual rendered images rather than trusting logs alone.

---

PART 8 — FEATURE PARITY AND COMPLETION REPORT

Create a detailed feature parity matrix.

Every feature in the original project must have one of these statuses:

- FULLY PORTED: Functionality preserved and successfully tested.
- ADAPTED: Functionality preserved using a different implementation and successfully tested.
- PARTIALLY PORTED: Only part of the functionality is implemented.
- NOT PORTABLE: Cannot operate in the target environment.
- NOT TESTED: No successful verification yet.

For every unsuccessful feature, state the exact technical blocker.

Separate:

1. Source-code completion.
2. Runtime compatibility.
3. Execution verification.
4. Visual verification.
5. Full production verification.

Never claim 100% porting when important original features remain missing or untested.

Do not use fabricated success messages, simulated test results, or imaginary file outputs.

---

PART 9 — FINAL DELIVERABLES

Produce an actual downloadable ZIP containing the adapted project.

The deliverables must include:

1. The adapted project source.
2. Adapted Claude Web skill instructions.
3. Runtime detection and setup utilities.
4. All compatible original components.
5. Modified scripts and configurations.
6. Required reference documents.
7. Dependency declarations.
8. Test scripts.
9. Example outputs where successfully generated.
10. Feature parity matrix.
11. Compatibility report.
12. Known limitations and troubleshooting guide.
13. Android usage instructions for Claude Web Free.

Also provide:

- A clear installation procedure.
- Instructions for using the adapted skill.
- A first-run test.
- A production workflow.
- An explanation of how to download generated files.

The project must be organized so that its source files can be reused across future Claude Web sessions as far as the actual platform allows.

Do not assume that files, caches, or installed packages persist between sessions. Detect and document this behavior.

---

PART 10 — EXECUTION DISCIPLINE

Follow these principles throughout the project:

1. Start with the actual source audit and non-destructive runtime tests.
2. Work directly on the project rather than only proposing a plan.
3. Create a separate working copy.
4. Before expensive installation, external downloads, voice generation, or long rendering, provide the plan and obtain approval in accordance with the original skill.
5. Do not waste resources attempting unsupported operations repeatedly.
6. Do not change unrelated code.
7. Do not invent capabilities or dependencies.
8. Do not substitute another renderer without explicitly documenting the change and obtaining approval.
9. Preserve the original visual identity and production philosophy.
10. Keep a persistent audit trail in the project files.
11. Report genuine blockers honestly.
12. Make the best technically valid implementation possible within the available environment.

If the current Claude Web runtime cannot execute Blender, do not abandon the project. Complete the source-level porting that is possible, prepare the Blender-compatible modules, and clearly identify the external execution requirements.

However, never represent a source-generation-only implementation as a fully functioning Blender renderer.

FINAL COMMAND

Begin now.

First extract and audit the original archive, build the complete feature inventory, and inspect the actual Claude Web execution environment.

Then design and implement the porting based on verified evidence.

I want a technically faithful adaptation of the original Cartoon Shorts Kit, not a simplified imitation.

Preserve the original capabilities wherever possible, adapt only where technically necessary, and verify everything that you claim to have implemented.