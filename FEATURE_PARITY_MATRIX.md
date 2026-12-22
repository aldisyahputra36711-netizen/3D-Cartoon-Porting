# Matriks paritas fitur

Status: FULLY PORTED (dipertahankan + diuji), ADAPTED (implementasi berbeda + diuji), PARTIALLY PORTED, NOT PORTABLE, NOT TESTED.
Verifikasi **produksi penuh: belum ada satu pun** (belum ada short yang dibuat). "Fixture" = data buatan untuk uji.

| Status | Jumlah |
|---|---:|
| FULLY PORTED | 16 |
| ADAPTED | 9 |
| PARTIALLY PORTED | 0 |
| NOT PORTABLE | 5 |
| NOT TESTED | 32 |
| Total | 62 |

## Fase 1 - Story
| Fitur | Status | Source | Runtime | Eksekusi | Visual | Bukti / penghambat |
|---|---|---|---|---|---|---|
| Aturan riset cerita, gerbang konsep, struktur naskah, sumber vs rekaan, persetujuan | NOT TESTED | ada | ya | belum | - | Teks utuh di SKILL.md; belum dijalankan untuk cerita nyata |
| Cek orisinalitas YouTube/TikTok/Reels/Facebook, >=2 frasa | NOT TESTED | ada | perlu web search | belum | - | Mesin pencari tidak menjamin cakupan TikTok/Reels/Facebook |
| Label bukti Measured/Seen/Inferred | NOT TESTED | ada | ya | belum | - | references/research.md utuh |
| Alat ukur short (measure_shorts.py) | NOT TESTED | ada (patch font) | perlu faster-whisper + model | belum | - | Model tidak bisa diunduh (Hugging Face diblokir) |
| Deteksi framing (cuts.py) | FULLY PORTED | ada | ya | ya (lewat camera_measure) | - | test camera_measure.py + cuts.py |

## Fase 2 - Beat sheet & kamera
| Fitur | Status | Source | Runtime | Eksekusi | Visual | Bukti / penghambat |
|---|---|---|---|---|---|---|
| Waktu kata VO (words.py) | NOT TESTED | ada | faster-whisper, soundfile belum ada | belum | - | Paket belum dipasang; model butuh upload user |
| Rencana beat/kamera (813 framing), angka frame | NOT TESTED | ada | ya | belum | - | references/camera.md utuh |
| EaseCam (shotlib.py) | FULLY PORTED | ada | bpy CPU | ya | ya | klip 48 f move-land-hold; zoom 0 saat hold, puncak 0,126 saat push |
| EaseTurn (camlib.py) | FULLY PORTED | ada | bpy | ya (angka) | belum | pan 140 deg: langkah awal/akhir 0, simetris (turn_check.py); belum dirender |
| Gate kamera (camera_measure.py) | FULLY PORTED | ada | ya | ya | - | pan 0,100 fw/s diukur 0,100 (frame fixture) |
| Gate kamera (gate.py) | FULLY PORTED | ada | ya | ya | - | lolos/gagal sesuai rentang (JSON fixture) |
| Banding kamera (analyse.py) | NOT TESTED | ada | matplotlib ada | belum | - | Butuh data/*.json yang tidak disertakan |

## Fase 3 - Sets
| Fitur | Status | Source | Runtime | Eksekusi | Visual | Bukti / penghambat |
|---|---|---|---|---|---|---|
| Heightfield, cincin bukit, ground_mat, detail tanah | NOT TESTED | ada | bpy | belum | belum | bpy 5.3.1 terpasang di sesi 2; fitur ini belum diuji |
| Sembilan builder set (sets.py, farm.py) | NOT TESTED | ada (patch font) | bpy + aset | belum | belum | bpy 5.3.1 terpasang di sesi 2; fitur ini belum diuji; tekstur Poly Haven harus di-upload |
| Langit HDRI terpisah, siang/malam, night_tint | NOT TESTED | ada | bpy + HDRI | belum | belum | bpy 5.3.1 terpasang di sesi 2; fitur ini belum diuji; HDRI harus di-upload |
| Satu bayangan dominan, fill, practical (one_shadow_check) | NOT TESTED | ada | bpy | belum | belum | one_shadow_check lolos dengan 1 sun; fill dan practical belum diuji |
| Atmosfer: haze, mist, asap, motes | NOT TESTED | ada | bpy | belum | belum | bpy 5.3.1 terpasang di sesi 2; fitur ini belum diuji |
| Ink outline inverted-hull | NOT TESTED | ada | bpy | belum | belum | bpy 5.3.1 terpasang di sesi 2; fitur ini belum diuji |
| Cache set (.blend) | NOT TESTED | ada | bpy | belum | belum | bpy 5.3.1 terpasang di sesi 2; fitur ini belum diuji |
| Air/flood (r5lib_river, r5lib_flood) | NOT TESTED | ada | bpy | belum | belum | bpy 5.3.1 terpasang di sesi 2; fitur ini belum diuji |
| Tekstur papan/tanda lukis (tex_paint*, s2_paint*) | ADAPTED | ada (patch font) | ya | ya (83 png) | belum | Font pengganti: tampilan huruf berbeda dari asli |
| Unduh Poly Haven otomatis (polyhaven.py, fetch_assets.py) | NOT PORTABLE | ada | diblokir | - | - | Proxy 403 ke api/dl.polyhaven; plan Free hanya bisa mengizinkan package manager |
| Pengambilan aset manual (runtime/asset_import.py) | ADAPTED | baru | ya | ya (file dummy) | - | Belum diuji dengan unduhan Poly Haven asli |

## Fase 4 - Cast
| Fitur | Status | Source | Runtime | Eksekusi | Visual | Bukti / penghambat |
|---|---|---|---|---|---|---|
| Desain karakter 2D, pakaian, aksesori, ekspresi (cast.py, vec.py, rick10.py) | FULLY PORTED | ada | ya | ya | ya (sheet) | 300/300 png rig identik piksel; 4 wajah diperiksa |
| Lukis parts rig + normal map (toonparts.py) | FULLY PORTED | ada | ya | ya | ya | rig_parts_parity.json |
| Lukis wajah per frame, cache md5, multiprocessing | FULLY PORTED | ada | ya | ya | ya | faces_painted_on_linux.png |
| Kartu statis (cards.py, shots.py) | NOT TESTED | ada | ya | belum | belum | Belum dijalankan |
| Lip sync (rig/lipsync.py) | FULLY PORTED | ada | ya | ya (audio fixture) | - | 43 baris; belum dicocokkan ke VO manusia |
| Toonrig: IK 2 tulang, limb Bezier, foot planting, napas/kedip/sway, spring | FULLY PORTED | ada | bpy CPU | ya | ya (still) | IK ~1 px, plant 0 px, kedip/napas/spring terukur; klip 48 f. Jalan/turn belum diuji |
| Kartu sejajar kamera, kena cahaya (flatshade), bayangan nyata | FULLY PORTED | ada | bpy CPU | ya | ya | sudut 0; 15233 px bayangan dari proxy; pindah lampu membalik sisi terang (light_check.txt). Set sederhana |
| render_mblur | NOT TESTED | ada | bpy | belum | belum | bpy 5.3.1 terpasang di sesi 2; fitur ini belum diuji |
| Sapi 3D Quaternius (toon_cow.py, gait, lidah) | NOT TESTED | ada | bpy + GLB | belum | belum | bpy 5.3.1 terpasang di sesi 2; fitur ini belum diuji; quaternius_cow.glb harus di-upload |
| Kuda, ayam, vulture | NOT TESTED | ada | bpy + aset | belum | belum | bpy 5.3.1 terpasang di sesi 2; fitur ini belum diuji; GLB/blend tidak disertakan |
| Crowd anti-tembus (r4crowd.py) | NOT TESTED | ada | bpy | belum | belum | bpy 5.3.1 terpasang di sesi 2; fitur ini belum diuji |
| Efek X-ray (r5lib_xray, xray_anatomy_anim) | NOT TESTED | ada (patch font) | bpy/cv2 | belum | belum | bpy 5.3.1 terpasang di sesi 2; fitur ini belum diuji |

## Fase 5 - Sections
| Fitur | Status | Source | Runtime | Eksekusi | Visual | Bukti / penghambat |
|---|---|---|---|---|---|---|
| Skrip per seksi + CLI (--out --samples --pct --frames --lock --nocache --simonly) | NOT TESTED | ada | bpy | belum | belum | bpy 5.3.1 terpasang di sesi 2; fitur ini belum diuji; contoh Salted Cows tidak bisa dirender (aset tidak disertakan) |
| Runner pengganti 'blender -b -P' (run_blender.py) | ADAPTED | baru | bpy CPU | ya | - | menjalankan skrip uji dengan bpy 5.3.1 |
| Bake/render split (shot_bake.py, shot_render.py) | NOT TESTED | ada | bpy | belum | belum | bpy 5.3.1 terpasang di sesi 2; fitur ini belum diuji |
| Render sebagian frame + resume (render_queue.py) | ADAPTED | baru | bpy CPU | ya | ya | render Blender nyata 48 f, resume tanpa render ulang |
| Seed tetap, anti-flicker, Cycles settings | FULLY PORTED | ada | bpy CPU | ya | - | render_settings asli: frame sama dua kali, beda 0. Flicker antar-frame pada video belum diuji |
| Cycles GPU OptiX | NOT PORTABLE | ada | tidak ada GPU | - | - | Tidak ada /dev/nvidia*, /dev/dri |
| Cycles CPU | ADAPTED | - | bpy CPU | ya | ya | device GPU -> CPU setelah render_settings asli; 6-32 dtk/frame pada uji |
| Preview Eevee (--eevee, r4lib.use_eevee) | NOT TESTED | ada | diragukan | belum | belum | bpy 5.3.1 terpasang di sesi 2; fitur ini belum diuji; tidak ada GPU, kemungkinan gagal |
| Gate motion_check.py | FULLY PORTED | ada | ya | ya | - | PASS pada render nyata bertekstur; buta terhadap kamera bila latar polos |
| Gate flicker shimmer.py | ADAPTED | patch glob | ya | ya | - | render nyata: hold 3,92 PASS; positif palsu saat kamera bergerak di atas tekstur (terbukti dengan zoom digital) |
| check_clip.py | ADAPTED | patch glob | ya | ya | - | jalan pada render nyata 48 f |
| freezedetect | FULLY PORTED | ada | ya | ya | - | 0 event pada klip render nyata |
| Watchdog render | ADAPTED | patch POSIX | ya | ya | - | proses macet dimatikan, rc 124 |
| Keep-awake PowerShell | NOT PORTABLE | ada | bukan Windows | - | - | Diganti render_queue (tidak setara: tidak bisa render saat sesi berhenti) |
| Persetujuan per seksi, lead-in 1 dtk | NOT TESTED | ada | ya | belum | - | Aturan di SKILL.md |

## Fase 6 - Notes
| Fitur | Status | Source | Runtime | Eksekusi | Visual | Bukti / penghambat |
|---|---|---|---|---|---|---|
| Perubahan terkecil, versi _vN, tidak menimpa | NOT TESTED | ada | ya | belum | - | Aturan di SKILL.md; render_queue & asset_import menolak menimpa (diuji) |
| Inject chain, --extra, --cam, --frames/--base | NOT TESTED | ada | bpy | belum | belum | bpy 5.3.1 terpasang di sesi 2; fitur ini belum diuji |

## Fase 7 - Sound & assembly
| Fitur | Status | Source | Runtime | Eksekusi | Visual | Bukti / penghambat |
|---|---|---|---|---|---|---|
| Perakitan assemble_r6.py (concat, mix, loudnorm, limiter, laporan) | FULLY PORTED | ada | ya | ya | belum | 77,54 dtk, 1861 frame, 1080x1920; frame & audio FIXTURE, mix -12 LUFS (nada uji) |
| assemble_full.py, assemble_r5.py, clipA_compose.py, s2_assemble.py | NOT TESTED | ada | ya | belum | belum | Belum dijalankan |
| Loudness VO -14 LUFS | FULLY PORTED | ada | ya | ya | - | nada fixture dinormalisasi -14,0 |
| Foley nyata Freesound + CC0/CC BY (fetch_freesound.py) | NOT PORTABLE | ada | diblokir | - | - | Proxy 403; user unduh & upload, impor dengan asset_import.py file |
| Aturan lisensi & atribusi | ADAPTED | baru (ASSET_LOG.csv) | ya | ya (tolak NC) | - | test asset_import |
| Satu musik, satu hit per aksi, tanya caption | NOT TESTED | ada | ya | belum | - | Aturan di SKILL.md |

## Fase 8 - Final
| Fitur | Status | Source | Runtime | Eksekusi | Visual | Bukti / penghambat |
|---|---|---|---|---|---|---|
| Render 1080x1920 penuh | NOT TESTED | ada | bpy CPU | belum | belum | Belum dirender; 50% 32 spp = 29-32 dtk/frame pada set sederhana, full-res kemungkinan tidak praktis |
| Guard preview vs full (fullres_build.py) | NOT TESTED | ada | ya | belum | belum | Butuh render nyata |
| fullres_compare.py / fullres_queue.sh | NOT PORTABLE | TIDAK ADA di ZIP | - | - | - | Tidak disertakan di original; tidak direka ulang |
| Salinan HP 720x1280 | NOT TESTED | perintah di SKILL | ya | belum | - | Belum dijalankan |
