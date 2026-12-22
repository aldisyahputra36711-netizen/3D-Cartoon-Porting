# Konflik, instruksi usang, dan hal yang hilang di source original

Default porting: **SKILL.md menang** atas riset/sistem, kecuali user menyetujui perubahan.

## Konflik antar dokumen

| # | Konflik | Sumber A | Sumber B | Default yang dipakai |
|---|---|---|---|---|
| C1 | Frame rate output | research.md §7.4: 30 fps | SKILL.md: 24 fps | 24 fps |
| C2 | Dissolve | research.md §7.4 (6-8 f saat pindah tempat); camera.md (27% framing dimulai dissolve; time change boleh dissolve) | SKILL aturan 15: tidak pernah | tidak pernah |
| C3 | Wipe / benda melintas lensa | camera.md aturan 6: wipe mengganti tempat/waktu | SKILL 15: tanpa wipe sapi, tanpa whip smear | dilarang |
| C3b | Kode memakai yang dilarang | `anim_r6_s2.py` dibuka "behind the wipe cow" (`r6lib_pen.py`); `clipA_compose.py` membuat dissolve | SKILL 15; `assemble_r6.py` tanpa crossfade | jangan dipakai sebagai templat |
| C4 | Tinggi kamera | research.md §4: sudut rendah dekat tinggi karakter; lensa ~0,8x | SKILL 14: setinggi mata atau sedikit di atas, tidak pernah mendongak | SKILL |
| C5 | Caption | research: caption 1-2 kata di 70% | Salted Cows tanpa caption; SKILL: tanyakan user | tanyakan |
| C6 | Loudness master | research: -14 LUFS, LRA 2,3 | SKILL 7: VO -14, hasil campuran ~-15,8 | SKILL (catat bila user ingin -14) |
| C7 | Durasi/tempo | SKILL: 55-66 dtk, ~3,7 w/s | Salted Cows terkirim 77 dtk, 2,74 w/s (diakui di SKILL) | 55-66 |
| C8 | Platform | SKILL First run: "If this is the Claude chat, a phone... cloud session, stop" ; START_HERE: tidak jalan di HP, butuh plan berbayar + tab Code | Permintaan porting ini | SKILL adaptasi mengganti aturan ini dengan deteksi profil jujur |
| C9 | Resolusi render final | world.md §6: slot dirender 40-50% lalu di-upscale | catatan di dokumen yang sama: digantikan full-res 2026-12-05 | full-res (Fase 8) |
| C10 | Pengaturan 160 spp + atadenoise | world.md (S09) | Salted Cows: 4-8 spp, tanpa atadenoise | Salted Cows |

## Dokumentasi vs implementasi

| # | Temuan | Status di porting |
|---|---|---|
| I1 | `words.py` butuh `soundfile`; tidak ada di daftar pip SKILL | ditambahkan ke requirements.txt |
| I2 | `analyse.py` butuh `matplotlib` | ditambahkan |
| I3 | `words.py` menulis `<slug>/words.json` & `voice/voice.wav`; SKILL/`lipsync.py` mengharapkan `audio/vo_words.json` & `vo.mp3`; argumennya `shorts/<slug>`, SKILL memakai `stories/NN-slug` | tidak diubah; SKILL adaptasi menyuruh menyalin/konversi ke nama baru |
| I4 | `shimmer.py`/`check_clip.py` mencari `f_*.png`, frame Salted Cows `f%04d.png` (diakui di SKILL) | diperbaiki (glob) + diuji |
| I5 | Docstring `shimmer.py` menyebut lolos jika p95 wilayah < 6; kode menggagalkan berdasarkan p99 area datar < 5 | kode dibiarkan |
| I6 | `toon_cow.py` docstring "Solidify, flipped"; implementasi = duplikat + Displace (diakui di world.md) | dibiarkan |
| I7 | Penomoran aturan SKILL melompat (tidak ada 8; ada 4b); kalimat "lists every note from Salted Cows" kehilangan nama file | dicatat; daftar catatan itu tidak ada di kit |

## Dirujuk tetapi tidak disertakan

- **Audio:** `audio/vo.mp3`, `vo_words.json`, musik, 22 file foley yang dipakai `assemble_r6.py`.
- **Gambar:** tekstur lukis `tex/`, kartu `cards/`, wajah `rig/faces/` (bisa dibuat ulang oleh painter; diuji).
- **Aset:** semua Poly Haven, `quaternius_cow.glb`, `quaternius_horse.glb`, `chickenV2.blend`, `nasa_moon`, `fire_footage` (Mixkit, bukan CC0).
- **Dokumen arahan:** `DIRECTION_S1A_V3/S1B_V1/S2_V1/S3_V1.md`, `ACTING_PLAN_V1.md`, `WHAT_WENT_WRONG.md`, `study_camera/framing/CAMERA_RULES.md`, `ANIMATION_PRINCIPLES.md` (isinya ada sebagai `references/animation.md`).
- **Skrip:** `dbg/fullres_compare.py`, `fullres_queue.sh` (Fase 8), `grade.sh`, `build_frame01.py`, `look_test.py`, beberapa file `dbg/*`.

Akibatnya **contoh Salted Cows tidak bisa dirender apa adanya, bahkan di PC Windows** (SKILL.md §2 mengakuinya).

## Catatan teknis

- `kit2/rick10.py` dan `rick10_cast.py` diawali BOM UTF-8. Python mengimpornya normal; alat yang membaca dengan `utf-8` polos akan menganggapnya error sintaks.
- `props_lib.py` menyisipkan `C:/cartoon-kit/...` di docstring contoh.
