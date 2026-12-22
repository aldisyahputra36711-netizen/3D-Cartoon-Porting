# Inventaris file original

Sumber: `Cartoon_Shorts_Kit_free.zip` (SHA-256 `61868a6ac566b02b0ddc7040a1610a9481fc46e732f6ef5d20f1e8a1a67c1e45`). 514 file, 17.0 MB terekstrak.
Path relatif terhadap folder `Cartoon Shorts Kit (free)/`. Peran file Python diambil dari baris pertama docstring aslinya.

| File | Byte | SHA-256 (12) | Peran |
|---|---:|---|---|
| `Cartoon_Shorts_Research.pdf` | 735086 | 9c6fdd2a9c6b | Riset 31 short (versi PDF dari references/research.md) |
| `Cartoon_Shorts_System.pdf` | 445133 | 7f88242aa6be | Sistem 8 langkah, gerbang cek, aturan kamera & animasi |
| `START_HERE.md` | 2120 | 3866981c8964 | Panduan pemasangan untuk manusia (Windows + Claude Code) |
| `rick-style-short/CREDITS.md` | 535 | f65bd903cb5c | Lisensi aset |
| `rick-style-short/SKILL.md` | 24544 | 127484388f95 | Spesifikasi operasional utama (aturan + 8 fase) |
| `rick-style-short/START_HERE.md` | 2120 | 3866981c8964 | Salinan identik START_HERE.md |
| `rick-style-short/kit/cartoon-daily/tools/words.py` | 5844 | b73e6bd338dc | Voice finishing + word timings for a cartoon short. |
| `rick-style-short/kit/rick-match/fetch_assets.py` | 1644 | 3e72aac154b6 | Download CC0 assets from Poly Haven (glTF models + texture maps at 1k) into assets/<id>/. |
| `rick-style-short/kit/rick-match/kit2/anim2.py` | 10246 | 543a71c67d5d | Smooth procedural animation for kit2 characters (build2.PARTS). Everything is keyed every frame from continuous |
| `rick-style-short/kit/rick-match/kit2/bake2.py` | 6748 | 4b4fc6b291ec | Paint pass: turn every character part into a FLAT painted image (the people in his style are flat pictures painted to |
| `rick-style-short/kit/rick-match/kit2/build2.py` | 25842 | 5b3906f14f75 | kit2 Blender builder: our cast as glossy 3D toy bodies (painted clothes) + inflated cream head cards + 3D hats/topknots + |
| `rick-style-short/kit/rick-match/kit2/cast2.py` | 2432 | 2107e6d6971b | Shared character specs for kit2 (painter + Blender builder). Metres. Body = glossy 3D capsule (elliptic cross-section), |
| `rick-style-short/kit/rick-match/kit2/cast8.py` | 52767 | e27fe602bf36 | w8 cast: all seven of our characters in his vector style, built on chars8's turning-sphere primitives. |
| `rick-style-short/kit/rick-match/kit2/chars8.py` | 23710 | 230f16a5f275 | w8 characters in his vector style (user review 2026-11-20). Every piece is drawn on a sphere/ellipsoid that can turn |
| `rick-style-short/kit/rick-match/kit2/flat_paint.py` | 30044 | 7cf93cd7ba8d | 2D character painter (his style: every person is a flat picture painted to look a little round). |
| `rick-style-short/kit/rick-match/kit2/flatshade.py` | 8420 | b693d7248f16 | Live light for the flat painted cards (p172). Every card shades itself from the fire's real position: |
| `rick-style-short/kit/rick-match/kit2/head_paint.py` | 1974 | 10460546dd3e | paint soft form shading onto the flat head drawings (kit2/tex/<n>_head.png -> kit2/flat/<n>_head.png): |
| `rick-style-short/kit/rick-match/kit2/limbs2d.py` | 4068 | d53d2438a024 | smooth painted 2D limbs in his style: soft charcoal noodles (cubic Bezier, round ends, a faint sheen along one side) |
| `rick-style-short/kit/rick-match/kit2/make_grin.py` | 2048 | f7e6a75241ce | w7: a 'grin' face (S09: half-lidded smug eyes + a big open laugh), built from the character's own smug + happy faces. |
| `rick-style-short/kit/rick-match/kit2/paint2.py` | 31394 | 6997c2392ec7 | kit2 painter: crisp, saturated clothing textures for the 3D capsule bodies, plus head cards and face stickers. |
| `rick-style-short/kit/rick-match/kit2/pose_preview.py` | 3220 | fad0c207033a | w9: a quick 2D preview of one posed flat character (no Blender): the same cards, painted limbs, upper-body roll and |
| `rick-style-short/kit/rick-match/kit2/poses.py` | 16413 | 59a51f29b162 | w7: shot poses for the flat puppets (character space: x = screen right, z up, feet at 0; units = character metres, |
| `rick-style-short/kit/rick-match/kit2/puppet2d.py` | 13735 | e0239d48cd11 | Flat 2D puppets: layout of the painted cards (kit2/flat2) + per-frame painted limbs. |
| `rick-style-short/kit/rick-match/kit2/rick10.py` | 22051 | b70a1c73c4fc | w10 (user 2026-11-22: "they are shaped weird, their faces look like shit, their clothes are so lazily made"). |
| `rick-style-short/kit/rick-match/kit2/rick10_cast.py` | 26305 | 3804e8592be2 | w10: the other five role characters, hand-built the same way as the S09 soldier in rick10.py. |
| `rick-style-short/kit/rick-match/kit2/rick10_export.py` | 3860 | 374cc5d62498 | w10: export the hand-drawn cast (rick10.py soldier + rick10_cast.py roles) into the puppet card set kit2/flat3, the same |
| `rick-style-short/kit/rick-match/kit2/rick10_faces.py` | 1455 | ec37c77f8181 | w10 anim: the S09 soldier's face variants for the laugh cycle (same card rect as his exported face, so they swap 1:1). |
| `rick-style-short/kit/rick-match/kit2/rick10_faces_tween.py` | 1473 | f2978225750e | w10 tween faces (user 2026-11-27: "his eyes should be animated into the next image not just switch"): |
| `rick-style-short/kit/rick-match/kit2/rick10_faces_v5.py` | 1675 | b81f3673c6cf | w10 v5 (user: "the people all have the same face"): the S09 soldier's full-face ladder - eyes AND brows AND mouth change. |
| `rick-style-short/kit/rick-match/kit2/shapes8.py` | 8968 | 2e55a7a2b59c | w8b shapes (user 2026-11-20: "the people still look like shit, they are too round and perfect, not like the reference"). |
| `rick-style-short/kit/rick-match/kit2/sheet2d.py` | 2524 | 4b431aedee87 | 2D assembly preview of the flat cast (body, face/head, arms, hat order) with simple stroke limbs |
| `rick-style-short/kit/rick-match/kit2/vec.py` | 9999 | 276871fb80bd | w8 vector painter (user, 2026-11-20: "find a different way to paint, matching their style"). |
| `rick-style-short/kit/rick-match/props_lib.py` | 92550 | da12e8dbab9c | props_lib.py - camp props matching the rick-match reference frame (forensics/t300_full.png). |
| `rick-style-short/kit/rick-match/render/stay_awake_while_rendering.ps1` | 1056 | ca968f692aa0 | Menahan Windows agar tidak tidur saat render |
| `rick-style-short/kit/rick-match/render/watchdog.py` | 3106 | 481e2ef79c7d | Render watchdog (user 2026-11-27: "a multi hour render for 3 seconds is unacceptable" - nothing may hang for hours). |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/acting_1a.py` | 9302 | ae5044a093f4 | r5 acting test for 1a (2026-12-02), injected by shot_bake.py --inject. User: mouths not synced to the words, faces rigid, |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/anim_r4_ranch.py` | 18742 | f6760e5d23cc | 01 salted cows r4 (Rick mix, 2026-11-30): the ranch shots after the dump, each its own clip; hard cuts between clips |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/anim_r4_s1a.py` | 84237 | 605fba6c5566 | 01 salted cows r4 (Rick mix, 2026-11-30): shot 1 + THE STAMPEDE. User: "the acting [of] the first clip is good, but the cows should all start running at him". |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/anim_r4_s1b3.py` | 40338 | 46643efa1b11 | 01 salted cows - section 1b v3 (user 2026-12-01, after v2): "You should have a shot of the cows licking the salt, and then from |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/anim_r4_s2.py` | 65687 | 9db3fc15b614 | 01 salted cows r4 - SECTION 2 (DIRECTION_S2_V1.md), the TOWN render: S2 frames 36-114 (VO 14.95-18.20 s), morning. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/anim_r4_s2a.py` | 5857 | bb1c0412aa2c | 01 salted cows - SECTION 2a (ACTING_PLAN_V1 s2, 2026-12-01): the CORRAL half of S2, S2 frames 1-38 (VO 13.46-15.04 s), |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/anim_r4_s2c.py` | 4195 | 8f0e795e32ad | 01 salted cows r4 - SECTION 2, the CORRAL render: S2 frames 1-38 (night), the continuation of 1b (shot C). |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/anim_r4_s3.py` | 46311 | a67e0e76d3be | 01 salted cows r4: SECTION 3 - "And these cows were skinny. Two hundred miles of walking skinny." (DIRECTION_S3_V1.md) |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/anim_r5_flood.py` | 54599 | 7f97d963fc17 | 01 salted cows r6 v11 - FLOOD (VO 60.54-68.04 s, 180 frames, section frame 1 = 60.54 s). Noon, the road out of town. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/anim_r5_river.py` | 56378 | 200a9eea2b0d | 01 salted cows r5: section `river` - VO 26.21-35.92 s, 233 frames (frame 1 = 26.21 s). |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/anim_r5_scale.py` | 60902 | 17ddd4328c11 | 01 salted cows r5 - section `scale` (REBUILD_PLAN_V2 rows 35.9-41.6, 41.6-42.9, 42.9-46.8). VO 35.92-46.79 s, 261 frames |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/anim_r5_wallst.py` | 36009 | 7dbe7725007d | 01 salted cows r5: section WALLST - "Years later, he moved to Wall Street and pulled the exact same trick with company |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/anim_r5_xray.py` | 73200 | b7722a0afb82 | 01 salted cows r6 v4 - section XRAY: VO 46.79-60.54 s, 330 frames (frame 1 = 46.79 s). (v3: dbg/anim_r6p_xray_v3_src.py) |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/anim_r6_s2.py` | 72666 | 60fdd0952fa6 | r6 TOWN (user notes 2026-12-02): opens behind the wipe cow (r6lib_pen.py; the corral is anim_r6_s2a.py, cut at f32). |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/anim_r6_s2a.py` | 6193 | d4f68e3bf49e | r6 PEN (user notes 2026-12-02): no crane-up / cloud bank / dissolve. The camera stays at eye level on hand3 and the lick, |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/anim_r6_s3.py` | 57181 | 898bebc1d867 | 01 salted cows r4: SECTION 3 - "And these cows were skinny. Two hundred miles of walking skinny." (DIRECTION_S3_V1.md) |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/anim_s01.py` | 22889 | 7ffb919ef5f2 | 01 salted cows r3: shot 1 as a moving clip (the user: "he needs to walk in with the huge wheelbarrow and tip it over, |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/anim_s01_rig.py` | 33548 | b19ac4ce8bfe | 01 salted cows r3c: shot 1 with the RIGGED characters (rig/toonrig.py) - see anim_s01.py for the barrow/salt/camera notes. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/anim_s13_rig.py` | 21713 | 99911c22e926 | 01 salted cows r3d: shot 13 (the gate kick) as a RIGGED clip - the user's demo of the new rig. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/anim_section.py` | 25682 | a882a8d0b928 | 01 salted cows, full-short build (2026-11-30 overnight): one SECTION of the short (one set, one time of day) rendered as a |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/assemble_full.py` | 3558 | 354ed3d84724 | 01 salted cows: join the sections into the full short and mix the sound. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/assemble_r5.py` | 6436 | 47e0edd62dde | 01 salted cows r5 (2026-12-02, overnight full build): join every section into the full short for review. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/assemble_r6.py` | 9502 | 8dfbdd376a6d | 01 salted cows r6 (2026-12-04): the full reel from the user-approved section renders. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/bigtongue.py` | 5693 | 58d7c7971b01 | A bigger, fatter cartoon tongue for the lick strokes (2026-12-04, user: "the tongue ... looks kind of weird"). |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/build_shot.py` | 9107 | 4042de943c75 | 01 salted cows: build and render the test frame of one shot. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/camlib.py` | 1246 | a4576bd5bf90 | Camera paths for shot_render (2026-12-02). EaseTurn: like shotlib.EaseCam (each segment eases out of one key and into the |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/cards.py` | 8250 | 6cd98163138f | 01 salted cows: paint every person card the shots need (chars/cast.py person() in the passed w10 style), one PNG per |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/chars/cast.py` | 38077 | 75fb570dace2 | 01 salted cows: the 1860s cast, hand-drawn with the passed w10 kit (kit2/rick10.py: brush ink, bean bodies with the |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/chars/cow.py` | 19908 | 49b4759725f5 | 01 salted cows: a painted longhorn card, drawn the way his horses/goat are (ref ks_01 12-14 s: flat vector card, |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA2_bake.py` | 9344 | 17dc75e6d8ae | Clip A r6 (2026-12-02, user review of full_r5_v3): ONE continuous 1a shot, 0-13.46 s (323 frames). No dissolve to a night layer. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA2_extra.py` | 12438 | d52fcb70abbf | Clip A r6 render extras (2026-12-02), run by shot_render.py --extra on the clipA2 bake (one continuous shot, 323 frames). |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA3_bake.py` | 10119 | fcf5e1c5b326 | Clip A r6 v3 (2026-12-02, 350 frames: the cow keeps licking the dozer up to the hard cut to town at 14.58 s; the corral scoot/hat beat is cut). |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA3_extra.py` | 12280 | 07f391165013 | Clip A r6 render extras (2026-12-02), run by shot_render.py --extra on the clipA2 bake (one continuous shot, 350 frames, clipA3 bake). |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA4_bake.py` | 10656 | 017f942be1c6 | Clip A r6 v4 (2026-12-03): as clipA3 but the lick targets are world-space points on his face (clipA3 aimed through the face card axes, which turn with the camer |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA4_extra.py` | 12280 | da52eed0cd74 | Clip A r6 render extras (2026-12-02), run by shot_render.py --extra on the clipA2 bake (one continuous shot, 350 frames, clipA3 bake). |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA5_bake.py` | 11074 | 81fa01a2ca08 | Clip A r6 v5 (2026-12-03): lick targets around his FINAL face position (measured from the clipA3 bake: dozer_face at (-6.02, 2.17, 1.16)), because at inject tim |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA5_extra.py` | 12280 | c848bf08dfef | Clip A r6 render extras (2026-12-02), run by shot_render.py --extra on the clipA2 bake (one continuous shot, 350 frames, clipA3 bake). |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA_1a_acting.py` | 590 | b1b4e760b12f | Clip A 1a layer with the r5 acting (2026-12-02): the clip A camera inject (clipA_1a_cam.py) and the fence acting inject |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA_1a_acting2.py` | 591 | a4566d22663f | Clip A 1a layer with the r5 acting (2026-12-02): the clip A camera inject (clipA_1a_cam.py) and the fence acting inject |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA_1a_acting3.py` | 591 | bed54325dceb | Clip A 1a layer with the r5 acting (2026-12-02): the clip A camera inject (clipA_1a_cam.py) and the fence acting inject |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA_1a_acting4.py` | 12112 | a8b6488d2d60 | Clip A 1a layer, acting v4 (2026-12-03) = clipA_1a_acting3.py (cam3 + acting_1a) plus the user's two notes on opening v7, |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA_1a_acting5.py` | 1615 | 31637ee3a8d8 | Clip A 1a layer, acting v5 (2026-12-04) = acting4 with ONLY the user's note on opening v8 for this layer: |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA_1a_cam.py` | 966 | 5a183aae6d37 | Clip A, 1a layer camera (2026-12-02): injected into anim_r4_s1a.py by shot_bake.py --inject, so the toon cards are posed |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA_1a_cam2.py` | 1124 | 7cf2cba93edd | Clip A, 1a layer camera (2026-12-02): injected into anim_r4_s1a.py by shot_bake.py --inject, so the toon cards are posed |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA_1a_cam3.py` | 856 | 53f3b5e0640f | Clip A 1a camera v3 (2026-12-03): cam2 with ONE change - the turn back to the farmer starts at f160 (from wherever the |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA_1a_extra.py` | 3359 | 6094831238e3 | Clip A, 1a layer extras (2026-12-02), run by shot_render.py --extra on the baked 1a shot (sunset): |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA_1a_extra2.py` | 6482 | 3f33e51c1772 | Clip A 1a extras v2 (2026-12-04) = clipA_1a_extra.py + the salt grains rebuilt every frame from the saved sim |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA_board.py` | 6481 | 35e24e972906 | Clip A storyboard stills (2026-12-02): the locked aerial at sunset (1a set) and at night (1b set), the same |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA_common.py` | 6927 | 6fedc6a8dbd8 | Clip A shared pieces (2026-12-02): the giant salt mounds and how they shrink over the night, the herd ring round them |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA_compose.py` | 2461 | 93faba80e1c8 | Clip A preview (2026-12-02): 1a frames (sunset) then the same-composition dissolve into the night layer during the |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA_night.py` | 2274 | 3aadedf62b5f | Clip A night layer (2026-12-02): injected into anim_r4_s1b3.py by shot_bake.py --inject. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA_night3.py` | 7912 | e7225f47f1b5 | Clip A night layer v3 (2026-12-03, user notes on r5): r5's night layer (clipA_night.py) with ONLY these changes - |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA_night4.py` | 2346 | 04d515f423b5 | Clip A night layer v4 (2026-12-03, user notes on r6p_clipA_v5): night3 plus ONLY these changes - |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA_night5.py` | 1814 | 96ff8248b6ec | Clip A night layer v5 (2026-12-04) = night4 with ONLY the user's note on opening v8 for this layer: |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/clipA_night_extra.py` | 300 | 1f4b029aff11 | Clip A, night layer extras (2026-12-02), run by shot_render.py --extra: the hay heap the west mound cuts through is removed. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/cow3d/cow_design.py` | 3365 | add8f2f1c0f5 | cow design check: one cow in three views (front, 3/4, side) + options from env: |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/cow3d/cow_motion.py` | 6053 | 787ef1f8f1da | cow motion proof: three cows (skinny walk, normal walk, bloated gallop) moving across the ground with |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/cow3d/toon_cow.py` | 35202 | f88dc2b8ef40 | 01 salted cows: the 3D toon longhorn (user 2026-11-28: his horse is 3D - a toon-shaded model with an ink outline, |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/farm.py` | 45703 | d74441532163 | 01 salted cows r2: background farm buildings so every frame is busy (user 2026-11-28: "put a barn in the background"). |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/fullres_build.py` | 6214 | 48e4d56de2e2 | 01 salted cows: build the full-resolution (1080x1920) slot folders from the overnight queue (dbg/fullres_queue.sh). |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/r4crowd.py` | 14850 | 8af988eec62d | r4 t6: CROWD - nothing passes through anything (2026-11-30). |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/r4lib.py` | 29838 | 809b1db6d19b | 01 salted cows r4 (after the full_v1 rejection, 2026-11-30): shared pieces for the rebuild. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/r5_xray_diag.py` | 12652 | a50f44a6c04e | v5 X-ray DIAGRAM painter (run with the system python -I, called by anim_r5_xray.py). |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/r5lib_flood.py` | 30542 | f8389b40a111 | r5 FLOOD section kit (anim_r5_flood.py). New code only; sets/r4lib/s3lib/toonrig are imported, never edited. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/r5lib_flood_faces.py` | 2390 | 399ed6a9ba19 | r6 flood face painter (plain python, outside Blender): rig/toonparts.py's `faces` runner, with ONE change for this section - |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/r5lib_river.py` | 34383 | 200c074d70be | r5 RIVER helpers (2026-12-02 overnight build, section `river`, VO 26.21-35.92 s). |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/r5lib_wallst.py` | 19308 | 67e43d790596 | r5 wallst: set additions for the Wall Street section (anim_r5_wallst.py). New file; sets.py is used, never edited. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/r5lib_xray.py` | 28800 | 22e68a0c2633 | r5 section XRAY helpers (anim_r5_xray.py). New file: nothing shared is edited. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/r6_s2a_tail.py` | 10129 | e17c561e647f | r6: ekor S2a + sapi wipe (exec) |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/r6lib_pen.py` | 22974 | 0aa568938e21 | r6 PEN -> TOWN (user notes 2026-12-02): the cow that walks across the lens. Used by BOTH anim_r6_s2a.py (corral, night) |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/lipsync.py` | 5751 | 46a61e8f6aaa | Lip sync for the toon rig (2026-12-02, user: "the mouths aren't synced with the words... clip arty, not really animated"). |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/buyer/body.png` | 74473 | 038acba233fb | Lukisan kartu badan 'buyer' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/buyer/body_n.png` | 45575 | dfefd2e4a720 | Normal map kartu badan 'buyer' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/buyer/hat.png` | 20060 | b85ebe0a7f75 | Lukisan kartu topi 'buyer' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/buyer/hat_n.png` | 39062 | 6e921622e2ed | Normal map kartu topi 'buyer' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/buyer/head.png` | 45188 | 4bbfa23f0c8d | Lukisan kartu kepala 'buyer' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/buyer/head_n.png` | 40773 | f490eaad7859 | Normal map kartu kepala 'buyer' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/buyer/meta.json` | 773 | 8caa85de771b | Skeleton/warna rig 'buyer' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/buyer/tails.png` | 13548 | a9261f58ed34 | Lukisan kartu ekor mantel 'buyer' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/buyer/tails_n.png` | 24434 | 4915c4dc0f73 | Normal map kartu ekor mantel 'buyer' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/e4/body.png` | 58164 | 75b48eb0e2d4 | Lukisan kartu badan 'e4' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/e4/body_n.png` | 35355 | e85e9fc8a29b | Normal map kartu badan 'e4' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/e4/hat.png` | 29765 | 0d482405aabb | Lukisan kartu topi 'e4' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/e4/hat_n.png` | 43780 | 947d5c7ec257 | Normal map kartu topi 'e4' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/e4/head.png` | 45104 | aa9ee3cec54d | Lukisan kartu kepala 'e4' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/e4/head_n.png` | 41004 | 62a68c054462 | Normal map kartu kepala 'e4' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/e4/meta.json` | 866 | 437e8d2a6dab | Skeleton/warna rig 'e4' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/e9/body.png` | 74295 | 3876c27d4265 | Lukisan kartu badan 'e9' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/e9/body_n.png` | 43678 | 97ca21a9ae2c | Normal map kartu badan 'e9' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/e9/hat.png` | 21986 | 6b199ba6a76a | Lukisan kartu topi 'e9' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/e9/hat_n.png` | 36261 | 3b914ff6db29 | Normal map kartu topi 'e9' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/e9/head.png` | 47391 | e51eec62b48e | Lukisan kartu kepala 'e9' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/e9/head_n.png` | 42789 | ee760dbe6558 | Normal map kartu kepala 'e9' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/e9/meta.json` | 857 | 139dafc56369 | Skeleton/warna rig 'e9' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/hand1/body.png` | 57007 | 569875146989 | Lukisan kartu badan 'hand1' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/hand1/body_n.png` | 38439 | cdaca9721f51 | Normal map kartu badan 'hand1' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/hand1/hat.png` | 25999 | 429c6837d37e | Lukisan kartu topi 'hand1' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/hand1/hat_n.png` | 33287 | b2a118c7bb54 | Normal map kartu topi 'hand1' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/hand1/head.png` | 46352 | b3025f7c2ba0 | Lukisan kartu kepala 'hand1' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/hand1/head_n.png` | 40773 | f490eaad7859 | Normal map kartu kepala 'hand1' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/hand1/meta.json` | 744 | 173f6c9adb88 | Skeleton/warna rig 'hand1' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/hand2/body.png` | 73103 | d4cf7d88724d | Lukisan kartu badan 'hand2' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/hand2/body_n.png` | 37217 | 3ea96b92f1d6 | Normal map kartu badan 'hand2' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/hand2/hat.png` | 52758 | 53e16cb122e6 | Lukisan kartu topi 'hand2' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/hand2/hat_n.png` | 43943 | ef92c18ecb40 | Normal map kartu topi 'hand2' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/hand2/head.png` | 45188 | 4bbfa23f0c8d | Lukisan kartu kepala 'hand2' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/hand2/head_n.png` | 40773 | f490eaad7859 | Normal map kartu kepala 'hand2' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/hand2/meta.json` | 786 | f4821b72d7d5 | Skeleton/warna rig 'hand2' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/hand3/body.png` | 63144 | 0b1da8b3065c | Lukisan kartu badan 'hand3' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/hand3/body_n.png` | 39171 | 39850bc0b89c | Normal map kartu badan 'hand3' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/hand3/hat.png` | 28760 | 95f4641de6e2 | Lukisan kartu topi 'hand3' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/hand3/hat_n.png` | 35117 | e663476ed131 | Normal map kartu topi 'hand3' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/hand3/head.png` | 45640 | 144e060ece6c | Lukisan kartu kepala 'hand3' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/hand3/head_n.png` | 40773 | f490eaad7859 | Normal map kartu kepala 'hand3' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/hand3/meta.json` | 730 | d6112607c32b | Skeleton/warna rig 'hand3' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/he/body.png` | 66494 | 1688a639cf7e | Lukisan kartu badan 'he' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/he/body_n.png` | 37542 | 40dbf2ac16f1 | Normal map kartu badan 'he' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/he/hat.png` | 31526 | bd70cb61f861 | Lukisan kartu topi 'he' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/he/hat_n.png` | 42721 | 068544ac28e3 | Normal map kartu topi 'he' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/he/head.png` | 46089 | 64a049a50adf | Lukisan kartu kepala 'he' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/he/head_n.png` | 40773 | f490eaad7859 | Normal map kartu kepala 'he' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/he/meta.json` | 714 | 19919dbceefe | Skeleton/warna rig 'he' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/he/tails.png` | 17204 | c93bebff20a5 | Lukisan kartu ekor mantel 'he' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/he/tails_n.png` | 26453 | d4af759ed891 | Normal map kartu ekor mantel 'he' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/he_suit/body.png` | 40036 | 652f0f33de7d | Lukisan kartu badan 'he_suit' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/he_suit/body_n.png` | 38486 | 464c7f6d2324 | Normal map kartu badan 'he_suit' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/he_suit/hat.png` | 19376 | 25bf80b492c1 | Lukisan kartu topi 'he_suit' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/he_suit/hat_n.png` | 37999 | 2be8149df60a | Normal map kartu topi 'he_suit' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/he_suit/head.png` | 46089 | 64a049a50adf | Lukisan kartu kepala 'he_suit' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/he_suit/head_n.png` | 40773 | f490eaad7859 | Normal map kartu kepala 'he_suit' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/he_suit/meta.json` | 718 | 3511c4b89af1 | Skeleton/warna rig 'he_suit' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/he_suit/tails.png` | 10366 | 4d10ea8773cc | Lukisan kartu ekor mantel 'he_suit' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/he_suit/tails_n.png` | 21342 | 91b179488bf3 | Normal map kartu ekor mantel 'he_suit' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t20/body.png` | 70439 | 6fc6405e0476 | Lukisan kartu badan 't20' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t20/body_n.png` | 39837 | 1abe64577009 | Normal map kartu badan 't20' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t20/head.png` | 51096 | 88773e401354 | Lukisan kartu kepala 't20' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t20/head_n.png` | 54078 | b5ac94a03f47 | Normal map kartu kepala 't20' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t20/meta.json` | 864 | 657d79f4980e | Skeleton/warna rig 't20' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t21/body.png` | 47990 | 42d187ac341e | Lukisan kartu badan 't21' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t21/body_n.png` | 41788 | 8027a277c4ea | Normal map kartu badan 't21' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t21/head.png` | 55969 | 919571c55fe0 | Lukisan kartu kepala 't21' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t21/head_n.png` | 61555 | 5ee6e187066b | Normal map kartu kepala 't21' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t21/meta.json` | 869 | 6d7f0e83bfe5 | Skeleton/warna rig 't21' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t22/body.png` | 53897 | 9dd50401c1fa | Lukisan kartu badan 't22' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t22/body_n.png` | 43021 | d0f65d92d804 | Normal map kartu badan 't22' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t22/head.png` | 52280 | ce28f7ef3182 | Lukisan kartu kepala 't22' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t22/head_n.png` | 47321 | 08dde419531b | Normal map kartu kepala 't22' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t22/meta.json` | 868 | f1b5bdb62efd | Skeleton/warna rig 't22' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t23/body.png` | 52272 | 588c397af415 | Lukisan kartu badan 't23' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t23/body_n.png` | 40150 | dcaa81fba68b | Normal map kartu badan 't23' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t23/head.png` | 51048 | c9b758b852bf | Lukisan kartu kepala 't23' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t23/head_n.png` | 45819 | c556271251fe | Normal map kartu kepala 't23' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t23/meta.json` | 872 | bf7f020fa2da | Skeleton/warna rig 't23' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t24/body.png` | 44281 | ebffb775478b | Lukisan kartu badan 't24' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t24/body_n.png` | 38789 | d2546ef54930 | Normal map kartu badan 't24' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t24/head.png` | 48210 | f5333a4ed5cd | Lukisan kartu kepala 't24' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t24/head_n.png` | 42647 | bda9e158d13e | Normal map kartu kepala 't24' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t24/meta.json` | 868 | 6f56852f0282 | Skeleton/warna rig 't24' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t25/body.png` | 54995 | 46a1442ef594 | Lukisan kartu badan 't25' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t25/body_n.png` | 37928 | 65cde3a9bbf7 | Normal map kartu badan 't25' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t25/head.png` | 46266 | 25909d48fd03 | Lukisan kartu kepala 't25' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t25/head_n.png` | 42119 | f4074154bbee | Normal map kartu kepala 't25' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t25/meta.json` | 859 | f063209bb667 | Skeleton/warna rig 't25' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t26/body.png` | 49657 | c238de427075 | Lukisan kartu badan 't26' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t26/body_n.png` | 42613 | 8243721dbefc | Normal map kartu badan 't26' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t26/head.png` | 52687 | e3bddcabb895 | Lukisan kartu kepala 't26' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t26/head_n.png` | 61625 | bccb8f8d560f | Normal map kartu kepala 't26' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t26/meta.json` | 868 | ccf5abbc0084 | Skeleton/warna rig 't26' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t27/body.png` | 63609 | 5c3b2ce63753 | Lukisan kartu badan 't27' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t27/body_n.png` | 37343 | 3af8912d5a32 | Normal map kartu badan 't27' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t27/head.png` | 56625 | 41bdc95d60ba | Lukisan kartu kepala 't27' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t27/head_n.png` | 61245 | 0ad060403252 | Normal map kartu kepala 't27' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t27/meta.json` | 869 | a0cfd4c99cf3 | Skeleton/warna rig 't27' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t28/body.png` | 57877 | 80874d375dcd | Lukisan kartu badan 't28' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t28/body_n.png` | 40000 | 17bd15b4d0ce | Normal map kartu badan 't28' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t28/head.png` | 57293 | b9b645588789 | Lukisan kartu kepala 't28' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t28/head_n.png` | 50542 | 98ab82c5abfe | Normal map kartu kepala 't28' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t28/meta.json` | 872 | fdc5a8961132 | Skeleton/warna rig 't28' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t29/body.png` | 65330 | 606823a0449d | Lukisan kartu badan 't29' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t29/body_n.png` | 37457 | 91b3adc11cd4 | Normal map kartu badan 't29' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t29/head.png` | 55631 | d224e27e07d5 | Lukisan kartu kepala 't29' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t29/head_n.png` | 48672 | 97137f3d387d | Normal map kartu kepala 't29' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t29/meta.json` | 868 | b1ada9a19d06 | Skeleton/warna rig 't29' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t30/body.png` | 49808 | 7e04fd85e3fc | Lukisan kartu badan 't30' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t30/body_n.png` | 39140 | 3fa2b0d17539 | Normal map kartu badan 't30' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t30/head.png` | 54327 | 5356af0fb541 | Lukisan kartu kepala 't30' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t30/head_n.png` | 51236 | 8339c1fbf67a | Normal map kartu kepala 't30' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t30/meta.json` | 872 | c1237e7e4e67 | Skeleton/warna rig 't30' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t31/body.png` | 74519 | 3de5eea402a7 | Lukisan kartu badan 't31' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t31/body_n.png` | 42879 | 818ea3f64e50 | Normal map kartu badan 't31' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t31/head.png` | 42996 | 925ccc21b910 | Lukisan kartu kepala 't31' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t31/head_n.png` | 38987 | bb42fc59a925 | Normal map kartu kepala 't31' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t31/meta.json` | 866 | c065d979a6bc | Skeleton/warna rig 't31' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t32/body.png` | 47264 | eba0b4fd820b | Lukisan kartu badan 't32' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t32/body_n.png` | 41431 | 18f535c9f0f1 | Normal map kartu badan 't32' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t32/head.png` | 45701 | 89f3876af04a | Lukisan kartu kepala 't32' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t32/head_n.png` | 41111 | 117fa56ed092 | Normal map kartu kepala 't32' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t32/meta.json` | 866 | dbe387bd2695 | Skeleton/warna rig 't32' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t33/body.png` | 62771 | cfbef65814fc | Lukisan kartu badan 't33' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t33/body_n.png` | 38586 | 21dc28c9988f | Normal map kartu badan 't33' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t33/head.png` | 52706 | dd37c28c1918 | Lukisan kartu kepala 't33' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t33/head_n.png` | 50465 | 01ecbb2473fa | Normal map kartu kepala 't33' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t33/meta.json` | 870 | 0b89b53cc6e8 | Skeleton/warna rig 't33' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t34/body.png` | 61063 | d4a14753c7e1 | Lukisan kartu badan 't34' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t34/body_n.png` | 42325 | 9a3a358806b6 | Normal map kartu badan 't34' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t34/head.png` | 54423 | f3ae7ef01a94 | Lukisan kartu kepala 't34' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t34/head_n.png` | 47318 | 8084a6bb6b02 | Normal map kartu kepala 't34' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t34/meta.json` | 865 | 0ccffc600d86 | Skeleton/warna rig 't34' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t35/body.png` | 61256 | c331174e5241 | Lukisan kartu badan 't35' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t35/body_n.png` | 40819 | 29b1e960b726 | Normal map kartu badan 't35' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t35/head.png` | 56339 | d6b729e0314a | Lukisan kartu kepala 't35' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t35/head_n.png` | 59981 | d2494bf15dbf | Normal map kartu kepala 't35' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t35/meta.json` | 872 | d0d9281f968a | Skeleton/warna rig 't35' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t40/body.png` | 49407 | 8fe018682e40 | Lukisan kartu badan 't40' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t40/body_n.png` | 41267 | 8d472c080b19 | Normal map kartu badan 't40' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t40/head.png` | 53671 | e78a3be9ac16 | Lukisan kartu kepala 't40' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t40/head_n.png` | 55217 | b6532364e966 | Normal map kartu kepala 't40' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t40/meta.json` | 864 | 77acb4cea360 | Skeleton/warna rig 't40' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t41/body.png` | 72317 | 838ddbc5d109 | Lukisan kartu badan 't41' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t41/body_n.png` | 42342 | afb05f3739a9 | Normal map kartu badan 't41' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t41/head.png` | 48362 | c6f8c7ac6b30 | Lukisan kartu kepala 't41' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t41/head_n.png` | 43120 | 12caec9ce7d5 | Normal map kartu kepala 't41' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t41/meta.json` | 868 | 733429512f8b | Skeleton/warna rig 't41' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t42/body.png` | 59341 | f80d62f9ba2a | Lukisan kartu badan 't42' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t42/body_n.png` | 42036 | f15db12f647a | Normal map kartu badan 't42' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t42/head.png` | 51992 | d1a733390835 | Lukisan kartu kepala 't42' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t42/head_n.png` | 58432 | 7d771ed0898a | Normal map kartu kepala 't42' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t42/meta.json` | 868 | 1c5034bf4b6f | Skeleton/warna rig 't42' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t43/body.png` | 46164 | 57c31214accd | Lukisan kartu badan 't43' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t43/body_n.png` | 38382 | 0301a9b1aac1 | Normal map kartu badan 't43' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t43/head.png` | 49073 | b5a1e963279b | Lukisan kartu kepala 't43' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t43/head_n.png` | 48634 | e65774e8578a | Normal map kartu kepala 't43' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t43/meta.json` | 868 | fd612e914da7 | Skeleton/warna rig 't43' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t60/body.png` | 59080 | e7423b58ea93 | Lukisan kartu badan 't60' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t60/body_n.png` | 40518 | bd6ce411c175 | Normal map kartu badan 't60' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t60/head.png` | 50095 | df1d74376ddb | Lukisan kartu kepala 't60' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t60/head_n.png` | 54569 | b12353749ad2 | Normal map kartu kepala 't60' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t60/meta.json` | 872 | 70d97bd02861 | Skeleton/warna rig 't60' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t61/body.png` | 60462 | 1b7c3b1a0573 | Lukisan kartu badan 't61' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t61/body_n.png` | 42938 | 93d2b4f67a2c | Normal map kartu badan 't61' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t61/head.png` | 57045 | d4190ac25896 | Lukisan kartu kepala 't61' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t61/head_n.png` | 50708 | 306d8ca8461d | Normal map kartu kepala 't61' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t61/meta.json` | 871 | 46918e2ab1a1 | Skeleton/warna rig 't61' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t62/body.png` | 52271 | 56e9d8369ad3 | Lukisan kartu badan 't62' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t62/body_n.png` | 38626 | 4032e85ed537 | Normal map kartu badan 't62' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t62/head.png` | 57862 | 3a34a46a9f7c | Lukisan kartu kepala 't62' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t62/head_n.png` | 59859 | 2f55e261fc1a | Normal map kartu kepala 't62' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t62/meta.json` | 872 | 2dc710b63d8e | Skeleton/warna rig 't62' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t63/body.png` | 68823 | ec90c03ecda3 | Lukisan kartu badan 't63' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t63/body_n.png` | 41571 | cd7de80982c4 | Normal map kartu badan 't63' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t63/head.png` | 53684 | b35a5fc3b093 | Lukisan kartu kepala 't63' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t63/head_n.png` | 56660 | ce9d47d44309 | Normal map kartu kepala 't63' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t63/meta.json` | 867 | 1f0f2f87a859 | Skeleton/warna rig 't63' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t64/body.png` | 52796 | d4175301ce9e | Lukisan kartu badan 't64' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t64/body_n.png` | 39808 | 7f3c4fa8b8c4 | Normal map kartu badan 't64' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t64/head.png` | 54869 | a49c81bd3b62 | Lukisan kartu kepala 't64' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t64/head_n.png` | 60855 | c20c6582a7b2 | Normal map kartu kepala 't64' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t64/meta.json` | 870 | e34862d96d68 | Skeleton/warna rig 't64' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t65/body.png` | 63833 | f906109af0fc | Lukisan kartu badan 't65' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t65/body_n.png` | 37472 | fd94dc7859ed | Normal map kartu badan 't65' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t65/head.png` | 49747 | 59387b028577 | Lukisan kartu kepala 't65' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t65/head_n.png` | 59789 | ed513ba22837 | Normal map kartu kepala 't65' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t65/meta.json` | 872 | 69493e6b6ca1 | Skeleton/warna rig 't65' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t66/body.png` | 55045 | 32c16944dde9 | Lukisan kartu badan 't66' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t66/body_n.png` | 38630 | f86a4791979c | Normal map kartu badan 't66' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t66/head.png` | 54581 | 6c6b026d5e63 | Lukisan kartu kepala 't66' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t66/head_n.png` | 60255 | 96d29a32ed3e | Normal map kartu kepala 't66' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t66/meta.json` | 869 | de1d7023fef7 | Skeleton/warna rig 't66' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t67/body.png` | 49852 | c6fddf4d09aa | Lukisan kartu badan 't67' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t67/body_n.png` | 40925 | 7baeb3cb0b33 | Normal map kartu badan 't67' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t67/head.png` | 49688 | 04863d10d058 | Lukisan kartu kepala 't67' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t67/head_n.png` | 54671 | a77b4b280bb7 | Normal map kartu kepala 't67' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t67/meta.json` | 868 | 82d6558003c5 | Skeleton/warna rig 't67' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t68/body.png` | 53709 | 2d4a78ee7f2c | Lukisan kartu badan 't68' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t68/body_n.png` | 37598 | c6ec854d8920 | Normal map kartu badan 't68' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t68/head.png` | 46799 | 95eb2a05faf1 | Lukisan kartu kepala 't68' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t68/head_n.png` | 47042 | ed54fe29254e | Normal map kartu kepala 't68' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t68/meta.json` | 869 | a8f3d9662ca3 | Skeleton/warna rig 't68' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t69/body.png` | 64040 | 8b9e7fff0188 | Lukisan kartu badan 't69' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t69/body_n.png` | 37643 | 070ea44f0686 | Normal map kartu badan 't69' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t69/head.png` | 49697 | cc273bf0d08a | Lukisan kartu kepala 't69' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t69/head_n.png` | 59968 | d777f6608025 | Normal map kartu kepala 't69' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t69/meta.json` | 873 | d71bdfffdcc5 | Skeleton/warna rig 't69' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t70/body.png` | 61948 | 38f53c7eb3fb | Lukisan kartu badan 't70' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t70/body_n.png` | 42639 | df8849f97024 | Normal map kartu badan 't70' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t70/head.png` | 56704 | 3af9c14e5237 | Lukisan kartu kepala 't70' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t70/head_n.png` | 50599 | aaf6f1a5ca9a | Normal map kartu kepala 't70' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/t70/meta.json` | 872 | 10c94af41f9b | Skeleton/warna rig 't70' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x10/body.png` | 59389 | adfbdeadc63d | Lukisan kartu badan 'x10' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x10/body_n.png` | 41991 | d9b00faeb43a | Normal map kartu badan 'x10' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x10/hat.png` | 22192 | cebc7a5f4a19 | Lukisan kartu topi 'x10' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x10/hat_n.png` | 32930 | 214067309f64 | Normal map kartu topi 'x10' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x10/head.png` | 44348 | a6d446a87b76 | Lukisan kartu kepala 'x10' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x10/head_n.png` | 40315 | e2bf7335c915 | Normal map kartu kepala 'x10' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x10/meta.json` | 869 | 095b0f5594af | Skeleton/warna rig 'x10' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x10/tails.png` | 14779 | 8479420ffb9c | Lukisan kartu ekor mantel 'x10' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x10/tails_n.png` | 24217 | a215bea2ca76 | Normal map kartu ekor mantel 'x10' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x11/body.png` | 93783 | 9753b20b85e8 | Lukisan kartu badan 'x11' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x11/body_n.png` | 48146 | 8277d58377c4 | Normal map kartu badan 'x11' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x11/hat.png` | 28936 | 1f46e7812b35 | Lukisan kartu topi 'x11' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x11/hat_n.png` | 42360 | e95d44765afa | Normal map kartu topi 'x11' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x11/head.png` | 43780 | 38235a812099 | Lukisan kartu kepala 'x11' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x11/head_n.png` | 39684 | 8de509f815ba | Normal map kartu kepala 'x11' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x11/meta.json` | 865 | 8258c16d0197 | Skeleton/warna rig 'x11' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x12/body.png` | 47899 | 6a9b2dd584d1 | Lukisan kartu badan 'x12' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x12/body_n.png` | 43269 | 673bbd910120 | Normal map kartu badan 'x12' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x12/hat.png` | 33066 | 8546d71e95f3 | Lukisan kartu topi 'x12' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x12/hat_n.png` | 43743 | 064408c58463 | Normal map kartu topi 'x12' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x12/head.png` | 45697 | ad26294c7be9 | Lukisan kartu kepala 'x12' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x12/head_n.png` | 41048 | 1a7d614919bf | Normal map kartu kepala 'x12' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x12/meta.json` | 866 | ef5edc0a0e7e | Skeleton/warna rig 'x12' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x12/tails.png` | 12528 | b23054f508d3 | Lukisan kartu ekor mantel 'x12' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x12/tails_n.png` | 24120 | c9fb669eb39b | Normal map kartu ekor mantel 'x12' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x13/body.png` | 62765 | 358c62efd728 | Lukisan kartu badan 'x13' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x13/body_n.png` | 37739 | 2eeb0d7e2ee6 | Normal map kartu badan 'x13' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x13/head.png` | 47016 | d2387c3d0d8e | Lukisan kartu kepala 'x13' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x13/head_n.png` | 41967 | 8291f2475508 | Normal map kartu kepala 'x13' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x13/meta.json` | 870 | 0b456ab534ee | Skeleton/warna rig 'x13' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x14/body.png` | 50099 | b0a9474a4029 | Lukisan kartu badan 'x14' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x14/body_n.png` | 39839 | 8eb3dc8b29e8 | Normal map kartu badan 'x14' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x14/hat.png` | 18422 | f5aab782627a | Lukisan kartu topi 'x14' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x14/hat_n.png` | 35868 | a018f57743cb | Normal map kartu topi 'x14' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x14/head.png` | 43030 | a608190ed47f | Lukisan kartu kepala 'x14' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x14/head_n.png` | 38817 | be938725caf4 | Normal map kartu kepala 'x14' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x14/meta.json` | 865 | b01df52612cf | Skeleton/warna rig 'x14' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x14/tails.png` | 12983 | bfa4cf0bc4e4 | Lukisan kartu ekor mantel 'x14' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x14/tails_n.png` | 24089 | 852e02dfe160 | Normal map kartu ekor mantel 'x14' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x15/body.png` | 37353 | 9920557fa51f | Lukisan kartu badan 'x15' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x15/body_n.png` | 37149 | 1930e9827618 | Normal map kartu badan 'x15' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x15/hat.png` | 20138 | 6f112c8af3c7 | Lukisan kartu topi 'x15' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x15/hat_n.png` | 33121 | 26d285ca9854 | Normal map kartu topi 'x15' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x15/head.png` | 42472 | 7de2ec4bb195 | Lukisan kartu kepala 'x15' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x15/head_n.png` | 38801 | b7235b3792eb | Normal map kartu kepala 'x15' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x15/meta.json` | 870 | f3d71f25d037 | Skeleton/warna rig 'x15' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x15/tails.png` | 11608 | c6b5c586861e | Lukisan kartu ekor mantel 'x15' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x15/tails_n.png` | 21159 | ce6d820ebeda | Normal map kartu ekor mantel 'x15' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x16/body.png` | 41082 | d78a71a88dfe | Lukisan kartu badan 'x16' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x16/body_n.png` | 38188 | b43b19bda0c9 | Normal map kartu badan 'x16' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x16/hat.png` | 20999 | d1895045f2dc | Lukisan kartu topi 'x16' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x16/hat_n.png` | 34912 | e17750286230 | Normal map kartu topi 'x16' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x16/head.png` | 46260 | 36915611e2e3 | Lukisan kartu kepala 'x16' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x16/head_n.png` | 41261 | da6c90821613 | Normal map kartu kepala 'x16' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x16/meta.json` | 870 | be4b2445a67b | Skeleton/warna rig 'x16' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x16/tails.png` | 12053 | f238245fbc63 | Lukisan kartu ekor mantel 'x16' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x16/tails_n.png` | 21154 | 212ee4168858 | Normal map kartu ekor mantel 'x16' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x17/body.png` | 55449 | 54aeaf9a5dde | Lukisan kartu badan 'x17' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x17/body_n.png` | 40551 | 724a4ac1c1a1 | Normal map kartu badan 'x17' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x17/hat.png` | 20091 | 51d5b3dd5509 | Lukisan kartu topi 'x17' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x17/hat_n.png` | 32868 | c7f5528ac382 | Normal map kartu topi 'x17' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x17/head.png` | 44667 | 07cc52d3a7ab | Lukisan kartu kepala 'x17' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x17/head_n.png` | 40318 | 7641355c04e7 | Normal map kartu kepala 'x17' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x17/meta.json` | 863 | 3b8cfbf285bd | Skeleton/warna rig 'x17' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x17/tails.png` | 13753 | 0e3352827cc9 | Lukisan kartu ekor mantel 'x17' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x17/tails_n.png` | 21846 | d31cdd9af2da | Normal map kartu ekor mantel 'x17' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x18/body.png` | 49557 | 6b8b7102933d | Lukisan kartu badan 'x18' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x18/body_n.png` | 39587 | ab504377a5cb | Normal map kartu badan 'x18' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x18/hat.png` | 25746 | b9dca561fd5d | Lukisan kartu topi 'x18' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x18/hat_n.png` | 42333 | 18e5484866a3 | Normal map kartu topi 'x18' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x18/head.png` | 43490 | 8265f935d93d | Lukisan kartu kepala 'x18' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x18/head_n.png` | 39871 | f3c21a84d893 | Normal map kartu kepala 'x18' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x18/meta.json` | 864 | 0f5d8af1ee49 | Skeleton/warna rig 'x18' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x18/tails.png` | 14886 | 5f39e7e547e1 | Lukisan kartu ekor mantel 'x18' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x18/tails_n.png` | 22137 | 712abdf3cebd | Normal map kartu ekor mantel 'x18' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x3/body.png` | 70157 | 36031427eb46 | Lukisan kartu badan 'x3' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x3/body_n.png` | 38144 | 795b9df9430c | Normal map kartu badan 'x3' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x3/hat.png` | 17359 | 62f52fa4877d | Lukisan kartu topi 'x3' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x3/hat_n.png` | 32521 | 4a5479de3648 | Normal map kartu topi 'x3' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x3/head.png` | 43143 | f80becbf13f8 | Lukisan kartu kepala 'x3' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x3/head_n.png` | 38961 | 609dc2871724 | Normal map kartu kepala 'x3' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x3/meta.json` | 867 | 7374cd764fef | Skeleton/warna rig 'x3' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x30/body.png` | 44025 | 1752be21fd11 | Lukisan kartu badan 'x30' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x30/body_n.png` | 39037 | 3dc2963346e5 | Normal map kartu badan 'x30' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x30/hat.png` | 20976 | b566bbf833f5 | Lukisan kartu topi 'x30' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x30/hat_n.png` | 34375 | 3eb9ece136da | Normal map kartu topi 'x30' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x30/head.png` | 44186 | c57acbc9476c | Lukisan kartu kepala 'x30' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x30/head_n.png` | 40262 | c32488f77626 | Normal map kartu kepala 'x30' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x30/meta.json` | 870 | 458b46e5489c | Skeleton/warna rig 'x30' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x30/tails.png` | 12605 | 21f906f10c9b | Lukisan kartu ekor mantel 'x30' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x30/tails_n.png` | 21256 | 71b1fa5da5bb | Normal map kartu ekor mantel 'x30' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x31/body.png` | 79514 | 745d20b354ed | Lukisan kartu badan 'x31' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x31/body_n.png` | 42836 | 4d15956cd69e | Normal map kartu badan 'x31' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x31/hat.png` | 23387 | f9cb1eab6bf9 | Lukisan kartu topi 'x31' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x31/hat_n.png` | 35245 | 50adcd2fee56 | Normal map kartu topi 'x31' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x31/head.png` | 47897 | a2093c9d6397 | Lukisan kartu kepala 'x31' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x31/head_n.png` | 42681 | 3ad03265a800 | Normal map kartu kepala 'x31' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x31/meta.json` | 863 | 004d388e43c0 | Skeleton/warna rig 'x31' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x32/body.png` | 91671 | eba0f2aa66ae | Lukisan kartu badan 'x32' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x32/body_n.png` | 46639 | 9fb60af25232 | Normal map kartu badan 'x32' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x32/hat.png` | 23920 | 17f4f7e8442c | Lukisan kartu topi 'x32' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x32/hat_n.png` | 44348 | ef7d2dd0409f | Normal map kartu topi 'x32' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x32/head.png` | 46195 | b233713b8768 | Lukisan kartu kepala 'x32' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x32/head_n.png` | 41558 | 8f835766bd8c | Normal map kartu kepala 'x32' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x32/meta.json` | 867 | 01889e310769 | Skeleton/warna rig 'x32' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x5/body.png` | 51892 | 4f9d37f77ea2 | Lukisan kartu badan 'x5' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x5/body_n.png` | 41256 | f0c56ff044f9 | Normal map kartu badan 'x5' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x5/hat.png` | 38789 | 5c48d17dc248 | Lukisan kartu topi 'x5' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x5/hat_n.png` | 44530 | c0999b2457af | Normal map kartu topi 'x5' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x5/head.png` | 46538 | 372c804395db | Lukisan kartu kepala 'x5' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x5/head_n.png` | 41465 | cb2184a659c8 | Normal map kartu kepala 'x5' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x5/meta.json` | 857 | ba53f2a94b47 | Skeleton/warna rig 'x5' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x6/body.png` | 49419 | ce96693614ca | Lukisan kartu badan 'x6' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x6/body_n.png` | 37532 | 6b2f089c9224 | Normal map kartu badan 'x6' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x6/head.png` | 46757 | 564964f0d564 | Lukisan kartu kepala 'x6' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x6/head_n.png` | 41870 | 377e3286dfdc | Normal map kartu kepala 'x6' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x6/meta.json` | 856 | af33cdcc6724 | Skeleton/warna rig 'x6' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x7/body.png` | 62984 | 2946cb7ba091 | Lukisan kartu badan 'x7' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x7/body_n.png` | 37473 | f4117410c33e | Normal map kartu badan 'x7' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x7/hat.png` | 19430 | abc59e68a333 | Lukisan kartu topi 'x7' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x7/hat_n.png` | 36671 | 47eac2fc4b82 | Normal map kartu topi 'x7' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x7/head.png` | 43436 | daa0d3a490f8 | Lukisan kartu kepala 'x7' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x7/head_n.png` | 40162 | 5749f3bbd8f0 | Normal map kartu kepala 'x7' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x7/meta.json` | 861 | 4a3f6ef456d1 | Skeleton/warna rig 'x7' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x8/body.png` | 41444 | 2f3723c43c65 | Lukisan kartu badan 'x8' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x8/body_n.png` | 38652 | d3e2bcddd615 | Normal map kartu badan 'x8' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x8/hat.png` | 22748 | 528b6c74c74d | Lukisan kartu topi 'x8' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x8/hat_n.png` | 32647 | 7a005c59b3a0 | Normal map kartu topi 'x8' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x8/head.png` | 42309 | 2639ddaab65b | Lukisan kartu kepala 'x8' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x8/head_n.png` | 37927 | c78302bf3a89 | Normal map kartu kepala 'x8' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x8/meta.json` | 860 | b6cdbf00b9d4 | Skeleton/warna rig 'x8' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x8/tails.png` | 12086 | b7aab000a24e | Lukisan kartu ekor mantel 'x8' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x8/tails_n.png` | 24062 | bbb09470caaf | Normal map kartu ekor mantel 'x8' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x9/body.png` | 74295 | 3876c27d4265 | Lukisan kartu badan 'x9' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x9/body_n.png` | 43678 | 97ca21a9ae2c | Normal map kartu badan 'x9' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x9/hat.png` | 21986 | 6b199ba6a76a | Lukisan kartu topi 'x9' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x9/hat_n.png` | 36261 | 3b914ff6db29 | Normal map kartu topi 'x9' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x9/head.png` | 47391 | e51eec62b48e | Lukisan kartu kepala 'x9' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x9/head_n.png` | 42789 | ee760dbe6558 | Normal map kartu kepala 'x9' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/parts/x9/meta.json` | 857 | 6f0b5b71c077 | Skeleton/warna rig 'x9' |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/toonparts.py` | 6852 | 1a231339810d | Rig parts painter (runs outside Blender: python -I rig/toonparts.py ...). |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/rig/toonrig.py` | 42858 | acbb059e2bb0 | The character rig (Blender side). ONE rig for every person; their outfit (rig/parts/<role>) hangs on its bones. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/s1b_c_render.py` | 1095 | 6c1c7af5b9b1 | s1b: shot C render loop, exec'd inside anim_r4_ranch.py after s1b_c_stage.py (uses its dof_at, lantern_at, hat_override, ...). |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/s1b_c_stage.py` | 79716 | a7259ef3e10a | s1b (DIRECTION_S1B_V1.md): shot C staging, exec'd inside anim_r4_ranch.py's module globals (bpy, S, TC, TR, R4, cam, PATH, |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/s2_assemble.py` | 1204 | 1d2899d66ef9 | S2 preview assembly: corral S2 f1-38 + town f39-114 -> one numbered folder; contact sheet of every 4th frame. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/s2_paint.py` | 17992 | 5075fbe9e0dd | S2 (DIRECTION_S2_V1.md s5 items 4-5): paints the new 2D art outside Blender (python s2_paint.py -> tex/s2/). |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/s2_paint_watch.py` | 2067 | 702fec7ca114 | S2 v2 (ACTING_PLAN_V1 s2): the buyer's gold pocket watch (open, with a short swinging chain) -> tex/s2/watch.png. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/s2a_c4.py` | 5504 | fec8868925e4 | S2a: aksi sapi c4 (exec di dalam anim_r4_s1b3) |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/s2a_hand3.py` | 5283 | 3700833519e4 | S2a: akting hand3 (exec di dalam anim_r4_s1b3) |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/s2a_tail.py` | 11313 | cb17b576b8b4 | S2a: topi, awan time-lapse, cek, render (exec) |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/s2c_inject.py` | 11326 | a93b8e92c6ed | S2 corral continuation, exec'd inside anim_r4_ranch.py (via anim_r4_s2c.py) right after s1b_c_stage.py. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/s2c_render.py` | 5316 | b942a20bf7f7 | S2 corral render loop + checks, exec'd at the end of anim_r4_ranch.py (via anim_r4_s2c.py) in place of 1b's render. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/s2lib.py` | 18890 | 98bb396ae1f9 | S2 helpers (DIRECTION_S2_V1.md). Nothing in r4lib / sets is changed - copies live here. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/s3lib.py` | 32779 | 7a3c244779d8 | S3 helpers (DIRECTION_S3_V1.md): the night road, the milepost, rib relief, walking-cow bake with phase offsets, |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/sets.py` | 252253 | 2fb2cfabd0e7 | 01 salted cows: the nine sets (S1-S9), Blender 5.3 / Cycles. Imported by build_shot.py. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/shot_bake.py` | 4608 | c6e14f1e0200 | Bake a clip into a shot folder (2026-12-02, generic). The clip script is not edited: its source is patched in memory |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/shot_compare.py` | 1521 | 808320f234e7 | Compare frames from the normal run with frames from the shot file (2026-12-02). |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/shot_render.py` | 8394 | 36bf8182ffaa | Render a baked shot (2026-12-02): no solving, no herd, no rebuild. Opens <shot>/shot.blend, applies state.pkl per frame, |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/shotlib.py` | 11166 | 92e94f9fa090 | Shot cache (2026-12-02): bake a clip once, re-render it many times. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/shots.py` | 20632 | de1ce8990009 | Data 30 shot (kamera + kartu) untuk cards.py/build_shot.py |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/tex_paint.py` | 13169 | f7a46766eaee | 01 salted cows: painted textures for the sets (signs, dial, gauge, certificates, quote board), PIL only. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/tex_paint_r2.py` | 6882 | 3605b8148323 | 01 salted cows r2: painted textures for the money pile and the modern trading floor, PIL only. |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/tex_paint_r3.py` | 9892 | 1a68b0888a68 | 01 salted cows r3: painted textures for the 1980s trading floor (user r3: "a normal 1980s trading floor, people |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/tex_paint_r3b.py` | 6025 | 4dca85d246cc | 01 salted cows r3b: trading-floor v2 textures (user: "screens with moving graphs and headlines... a big stock display in |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/tex_paint_r3c.py` | 3449 | 57c5fa41f6ea | 01 salted cows r3c: bunting flag atlas (user 2026-11-29: "I like the pennant string... maybe add more detail onto those"). |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/tex_paint_r5_wallst.py` | 7342 | 0e3972dd99c2 | r5 wallst: paint the textures for the Wall Street section (new files only, tex/r5_wallst/). |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/tongue_up_extra.py` | 18465 | cbe1a5fcde6f | Tongue re-pose at render time v2 (2026-12-04, user on opening v9: "his tongue is still sticking out of his mouth weird" / |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/xray_anatomy_anim.py` | 23945 | 21048aaee8cb | X-ray anatomy, ANIMATED (2026-12-04, user on the reel: "you used the old xray clip" - he had seen the anatomical demo frame |
| `rick-style-short/kit/rick-match/stories/01-salted-cows/xray_anatomy_demo.py` | 19027 | f892313514b9 | X-ray anatomy demo (2026-12-04, user: "is there any way to make the xray more anatomical. Dont rebuild the xray one just |
| `rick-style-short/kit/rick-match/study_camera/analyse.py` | 9329 | c72794305e08 | Compare Rick's camera (31 shorts) with my salted-cows full_v1. Reads data/*.json from camera_measure.py. |
| `rick-style-short/kit/rick-match/study_camera/camera_measure.py` | 3904 | b8c8786e8c70 | Measure the camera in a vertical short: per-frame global motion + framing changes + blur. |
| `rick-style-short/kit/rick-match/study_camera/gate.py` | 1689 | d8aeb2a0539c | The camera gate every new rick-match section must pass (memory: rick-camera-measured). |
| `rick-style-short/kit/rick-match/study_camera/summary.json` | 16624 | 9744f993cbf8 | Angka kamera hasil pengukuran (Rick vs full_v1) |
| `rick-style-short/kit/rick-match/tools/make_ground_scuff.py` | 3101 | a64f389c7ca0 | p161b: his dirt = gently uneven clay with soft scooped DIVOTS (dark shallow dent + thin lit lip), no footprints. |
| `rick-style-short/kit/rick-match/tools/motion_check.py` | 18860 | a5aae9ac251b | motion_check.py - find jerky camera motion and dead-still holds in rendered frames. |
| `rick-style-short/kit/rick-match/world/w10_s09/check_clip.py` | 1593 | 0d4a6a798b74 | w10 anim QA (system python): frame-to-frame brightness stability + motion smoothness for a rendered S09 sequence. |
| `rick-style-short/kit/rick-match/world/w10_s09/density.py` | 1048 | f09008bdcbf7 | Metrik kepadatan detail/tepi gambar |
| `rick-style-short/kit/rick-match/world/w10_s09/light_metrics.py` | 2019 | 65fec831c06c | Light numbers, ours vs his frame (the 'measure, don't ask' table). |
| `rick-style-short/kit/rick-match/world/w10_s09/relight.py` | 20435 | 7e93351d3c4d | Fast look loop on a saved, already-built shot (.blend): change light / mist / sky / materials only, render each variant. |
| `rick-style-short/kit/rick-match/world/w10_s09/s09_look_e18.json` | 928 | ceec335e38bf | Preset look untuk relight.py |
| `rick-style-short/kit/rick-match/world/w10_s09/shimmer.py` | 2035 | 1381f55c4ab1 | w10 (user 2026-11-27: "the flicker is back"): denoiser shimmer metric. check_clip.py only tracks mean brightness, which |
| `rick-style-short/kit/ricks-clips-study/tools/cuts.py` | 1600 | 6430b2f842eb | Shot-boundary detector for animated shorts with hard cuts AND short dissolves. |
| `rick-style-short/kit/ricks-clips-study/tools/measure_shorts.py` | 11877 | 01ae4928feae | Measure vertical Shorts: stats, word-timed transcript, cuts, loudness, colour, motion, contact sheets. |
| `rick-style-short/kit/set_root.py` | 515 | 4c65e9b8ab01 | Run once from your project folder if it is not C:\cartoon-kit:  python set_root.py |
| `rick-style-short/kit/sfx_library/fetch_freesound.py` | 2691 | 7adb5086513c | Fetch real CC0 / CC BY sound effects from Freesound previews (HQ mp3), with a manifest. |
| `rick-style-short/references/animation.md` | 28408 | 76b8313a761c | Prinsip animasi dalam angka 24 fps |
| `rick-style-short/references/camera.md` | 4202 | 898672bdd850 | Aturan kamera dari 813 framing |
| `rick-style-short/references/characters.md` | 33643 | 982e8a20e01e | Desain, rig, lip sync, sapi |
| `rick-style-short/references/research.md` | 32747 | 9a9547eb0250 | Riset konsep, naskah, gambar, suara |
| `rick-style-short/references/world.md` | 36645 | eada273bac51 | Poly Haven, material, ink, langit, lampu, render |
| `rick-style-short/scripts/polyhaven.py` | 7075 | acfb538ebe6f | Poly Haven (CC0) asset tool for rick-style shorts. Poly Haven is the source for EVERY texture, HDRI sky and prop model. |
