# Alur produksi original

Sumber: `SKILL.md` bagian 1-4 (salinan utuh di `references/SKILL_ORIGINAL.md`) dan `Cartoon_Shorts_System.pdf`. Angka di bawah dikutip dari sana.

| # | Fase | Masukan -> keluaran | Alat di kit | Gerbang untuk lanjut |
|---|---|---|---|---|
| 0 | First run | komputer -> Blender 5.3/5.2, Python, ffmpeg, paket; `set_root.py` | - | user setuju instalasi |
| 1 | Story | kisah nyata -> `SOURCES.md`, naskah (hook ~12 kata/3 dtk, "You see", payoff = kata terakhir), 55-66 dtk, ~3,7 kata/dtk | pencarian orisinalitas 4 platform, >=2 frasa | naskah disetujui; biaya suara disebut; take suara disetujui |
| 1b | Waktu kata | `vo_words.json` `[{w,s,e}]`; `f = round((s - T0)*24) + 1` | `words.py` | - |
| 2 | Beat & kamera | per kalimat: subjek, ukuran akhir, durasi tahan, cara kamera sampai, beat akting + frame, gag, transisi | aturan `camera.md` | rencana disetujui |
| 3 | Sets | heightfield + cincin bukit, material 3 tekstur, rumput & prop Poly Haven, langit HDRI terpisah, 1 matahari/bulan, atmosfer, ink hull, cache | `sets.py`, `farm.py`, `props_lib.py` | cek dekat 2-3 sudut; `one_shadow_check()` |
| 4 | Cast | kartu 2D, wajah per frame, rig IK, lip sync, sapi 3D | `cast.py`, `toonparts.py`, `toonrig.py`, `lipsync.py`, `toon_cow.py` | tes akting bergerak low-res; strip wajah 30 frame |
| 5 | Sections | 1 skrip per seksi (`--out --samples --pct --frames --lock --nocache --simonly`), bake sekali, render ulang hanya yang berubah; preview pct 40-55, 4-8 sampel, + 1 dtk lead-in | `shot_bake.py`, `shot_render.py` | motion_check, freezedetect=0, shimmer p99<5, gate kamera, wajah margin >=5%, cek kontak, mata sendiri; **tiap klip disetujui** |
| 6 | Notes | catatan -> perubahan terkecil di versi terakhir, `_vN` baru, `--inject/--extra/--cam/--frames --base` | - | semua gerbang diulang |
| 7 | Sound | VO -14 LUFS, 1 musik ~-31, foley nyata CC0/CC BY -36..-40 (benturan -30..-34), campuran ~-15,8; tanya soal caption | `fetch_freesound.py`, `assemble_r6.py` | laporan freeze + LUFS |
| 8 | Full res | semua seksi disetujui -> pct 100, satu job, log, hitung frame, bandingkan dengan preview, `fullres_build.py`, rakit, salinan HP 720x1280 crf 27 | `fullres_build.py` | guard blob <0,1% frame; freeze & motion sama dengan preview |

## Aturan lintas fase (ringkas; teks penuh di SKILL_ORIGINAL.md)

- Nyatakan rencana + biaya sebelum build/render/suara/unduh; satu "ya" hanya untuk langkah yang disebut.
- Tidak pernah menimpa skrip/render yang sudah dilihat user.
- Render dan kirim per klip; tidak ada gabungan sebelum semua disetujui.
- Kartu selalu sejajar kamera, menerima cahaya adegan, menjatuhkan bayangan; wajah selalu menghadap depan.
- Kamera: bergerak, mendarat, tahan. Tanpa crossfade, wipe sapi, whip-smear, atau suara swish.
- Seed tetap 0, tanpa animated seed, tanpa adaptive sampling, OIDN, motion blur Cycles mati.
- Aset gratis saja, Poly Haven dulu; unduhan butuh persetujuan dengan file, sumber, ukuran.
