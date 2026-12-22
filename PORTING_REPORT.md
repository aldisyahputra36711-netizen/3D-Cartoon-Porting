# Laporan porting dan kompatibilitas

Laporan kronologis: bagian terbawah paling baru. Status ringkas saat ini ada di `CHECKPOINT.md`.

## Status Tahap 1 (historis, sebelum bpy dipasang; status terkini ada di bagian Sesi 2b)

Profil operasi **C (SOURCE AND EXPORT)**, level Blender **D**: tidak ada executable Blender dan `bpy` belum dipasang. **Belum ada satu pun gambar 3D yang dirender.** Tes 2-7 dari instruksi porting belum dijalankan.

## Audit runtime (diperiksa langsung di sesi ini)

| Hal | Hasil |
|---|---|
| OS / arsitektur | Ubuntu 24.04, kernel 6.18, x86_64, glibc 2.39 |
| Python | 3.13.18 (juga 3.11, 3.12) |
| CPU / RAM / disk | 2 vCPU Xeon (AVX-512) / 7,8 GB, tanpa swap / 60 GB kosong |
| GPU | tidak ada (`nvidia-smi`, `/dev/dri`, `/dev/nvidia*` tidak ada): CUDA/OptiX tidak tersedia |
| Blender 5.3 / 5.2 executable | tidak ada; download.blender.org diblokir |
| bpy | belum terpasang; PyPI menyediakan 5.3.1 cp313 manylinux x86_64, wheel 427,6 MB |
| FFmpeg | 6.1.1, libx264, aac, loudnorm, ebur128, freezedetect, atadenoise |
| Paket ada | numpy 2.5.3, Pillow 13, SciPy 1.18, OpenCV 5.0, requests, matplotlib |
| Paket tidak ada | faster-whisper, soundfile |
| Jaringan | package registry & GitHub jalan; Poly Haven, Freesound, Hugging Face, poly.pizza, download.blender.org ditolak (403) |
| Batas eksekusi | satu perintah maks 10 menit; proses latar berhenti beberapa menit setelah balasan selesai |
| Persistensi | file bertahan antar giliran dalam sesi ini (paling lama 30 hari, bisa kurang); sesi baru mulai kosong |

**Catatan penting:** ini hasil kontainer cloud sesi ini. Lingkungan chat Claude Free di Android bisa berbeda (CPU, RAM, izin jaringan). Jalankan `runtime/detect.py` di setiap sesi.

## Komponen yang diubah

Diff lengkap: `PORT_CHANGES.diff` (18 file). Kode lain di `kit/` byte-identik dengan original. `kit/` tetap memakai tata letak asli agar import tidak rusak.

| File original (= file baru, path sama) | Alasan | Perubahan teknis | Perilaku dipertahankan | Hilang | Bukti uji |
|---|---|---|---|---|---|
| 11 file painter/tool berfont Windows (`sets.py`, `tex_paint*.py`, `s2_paint.py`, `r5_xray_diag.py`, `r5lib_xray.py`, `xray_anatomy_*.py`, `measure_shorts.py`) + `assemble_r5.py` | Font `C:/Windows/Fonts` tidak ada di Linux | dibaca dari env `CARTOON_FONTS`, default Windows tetap | di Windows identik | rupa huruf asli (kecuali user upload) | 8 painter jalan; `sets.py`, xray, measure_shorts, assemble_r5 **belum diuji** |
| `rig/toonrig.py`, `r5lib_flood.py` | `"python"` & `-j 10` tetap | interpreter berjalan (`sys.executable`), job <= jumlah CPU | argumen & cache sama | - | hanya dikompilasi; fungsi painter yang dipanggil sudah diuji |
| `world/w10_s09/shimmer.py`, `check_clip.py` | glob `f_*` tidak cocok `f%04d` (diminta SKILL Fase 5) | `f[_0-9]*.png` | ambang sama | - | fixture lolos/gagal |
| `render/watchdog.py` | `tasklist/taskkill` | cabang POSIX (`pgrep`, process group) | cabang Windows sama | - | proses macet dimatikan |
| `set_root.py` | sisa path ber-backslash rusak di Linux | backslash -> `/` di non-Windows | di Windows sama | - | 18 file diarahkan, 0 sisa |

## Komponen baru

| File | Menggantikan / fungsi |
|---|---|
| `runtime/detect.py` | cek "First run"; level A-D dan profil; `--probe` wajib merender sebelum mengaku bisa |
| `runtime/run_blender.py` | `blender -b -y --factory-startup -P` (executable bila ada, kalau tidak `bpy`) |
| `runtime/render_queue.py` | keep-awake + antrean semalam: per potongan, resume, kunci `dbg/gpu_lock` |
| `runtime/fonts.py` | font pengganti, dicatat di `FONT_MAP.json` |
| `runtime/asset_import.py` | unduhan otomatis yang diblokir: impor file upload, log sumber/ukuran/lisensi |
| `SKILL.md` | aturan bagian 1 dan alur 3-4 verbatim; First run & Setup diganti |
| `tests/test_noblender.py` | 15 uji |

## Hasil uji

15/15 lulus (`tests/results/noblender.json`). Yang terkuat: 300 png rig yang dilukis ulang di Linux **identik piksel** dengan yang dikirim di ZIP. Uji QA, perakitan, audio, antrean memakai **fixture** (pola, nada, renderer palsu), jadi membuktikan pipanya jalan, bukan mutu short.

| Tes instruksi | Status |
|---|---|
| 1 Runtime | dilakukan (bpy/Blender: tidak ada) |
| 2 Scene Blender + PNG | belum, butuh bpy |
| 3 Kartu 2D dengan cahaya & bayangan | belum, butuh bpy |
| 4 Rig, IK, keyframe | belum, butuh bpy (lukisan parts sudah diuji) |
| 5 Lingkungan | belum, butuh bpy + aset upload |
| 6 Kamera move-land-hold | belum, butuh bpy |
| 7 Video pendek | ffmpeg diuji dengan fixture; render nyata belum |
| 8 QA | motion, freeze, flicker, kamera: diuji; kontak/tabrakan & konsistensi bayangan (di dalam Blender): belum |

## Risiko yang belum terukur

- **Waktu render CPU.** Original: ~6-10 dtk/frame untuk preview dan 8-25 dtk/frame full-res di GPU RTX. 2 vCPU jauh lebih lambat; faktornya belum diukur di sini. Satu short ~1.400 frame, jadi final full-res di sandbox ini **bisa jadi tidak praktis**. Akan diukur setelah bpy terpasang.
- **RAM** untuk set besar (kit: rumput ribuan instance, sapi 60 ekor) dalam 7,8 GB belum diuji.
- **Eevee** tanpa GPU kemungkinan tidak jalan.

## Sesi 2 (22 Des 2026): verifikasi checkpoint dan probe runtime

- `python runtime/detect.py`: level **D**, profil **C**; `bpy` dan Blender tidak ada (`tests/results/detect_session2.json`). Belum ada render.
- Integritas: `kit/` = 484 file byte-identik dengan original, 18 diubah (cocok dengan `PORT_CHANGES.diff`), 0 baru. Selain 18 file itu, semua file original punya salinan identik di working project.
- Matriks: 62 baris (11 / 7 / 0 / 5 / 39), sesuai ringkasan. Tidak ada status yang diubah.
- PyPI: `bpy==5.3.1` cp313 manylinux_2_28 x86_64, 427,6 MB, sha256 `840909a6f9295f38a9316372300cf2c98aa27831e1a75bf9e94d41c786c01177`; dependensi cattrs, cython, numpy>=2.2 (terpasang 2.5.3), requests, zstandard.
- Library sistem yang diperiksa (X11, Xi, Xxf86vm, Xfixes, Xrender, Xext, SM, ICE, xkbcommon, GL, EGL) tersedia. Ini belum membuktikan `bpy` bisa diimpor.
- `PORTING_REPORT.md` / `FEATURE_PARITY_MATRIX.md` terpisah tidak diunggah di sesi ini; yang dipakai salinan di dalam ZIP.
- Belum dijalankan ulang: `tests/test_noblender.py` (source tidak berubah).

## Sesi 2b (22 Des 2026): render nyata pertama

- `bpy==5.3.1` dipasang dengan persetujuan user (918 MB terpasang). Probe lulus: **level B, profil B (PYTHON/BPY)**. Tanpa GPU; Eevee tidak tersedia.
- Smoke scene (cube, kamera, sun, material): PNG nyata, bayangan 20.352 px, dua render identik.
- `toonrig.Toon`, `flatshade`, `toonparts`, `sets.render_settings` **tanpa perubahan source**; satu-satunya override: `cycles.device="CPU"`. Dua karakter, IK, key pose, bayangan proxy, cahaya kartu, foot plant, kedip/napas/spring diuji.
- Tidak ada file di `kit/` yang berubah. Uji dijalankan pada salinan `kit/` karena cache wajah ditulis ke `rig/faces`.
- Bukti: `tests/results/blender/`; skrip: `tests/blender/`.
- Waktu (2 vCPU, set polos): 6,2 dtk/frame (33%, 12 spp), 14,3 (50%, 12), 28,8 (50%, 32). Untuk ~1.400 frame itu sekitar 2,4 / 5,6 / 11 jam; set asli akan lebih lambat.
- Belum: video, motion_check/shimmer pada render nyata, EaseCam/EaseTurn, set, motion blur.

## Sesi 2c (22 Des 2026): video pendek, kamera, QA pada render nyata

- Klip 48 frame dengan EaseCam asli lewat `render_queue.py` (resume teruji dengan Blender), MP4 H.264 nyata. Rincian: `tests/results/blender/clip/checks.txt`. Tes 6, 7, 8 (sebagian) dijalankan.
- Skala 33% menghasilkan tinggi ganjil (633); libx264 menolak. Pakai `-vf "pad=ceil(iw/2)*2:ceil(ih/2)*2"` atau skala 50%.
- `motion_check.py` tidak mendeteksi gerak kamera bila latar tanpa tekstur: PASS pada latar polos tidak bermakna.
- `shimmer.py` memberi FAIL palsu saat kamera bergerak di atas tekstur halus; nilai hanya dipakai pada segmen hold. Kode dan ambang asli tidak diubah.
- Source `kit/` tetap tidak berubah. Belum diuji: kontak/tabrakan, konsistensi bayangan antar-frame, audio pada klip ini.

## Sesi 2d (22 Des 2026): dipindah ke repo git

- Ditambah `CLAUDE.md`, `original/`, `docs/`; `README.md`, `START_HERE.md`, `CHECKPOINT.md` ditulis ulang; checkpoint Tahap 1 pindah ke `docs/history/`.
- `tests/test_noblender.py`: salinan uji kini mengabaikan `.git` dan `original/`. Tidak ada perubahan di `kit/` atau `runtime/`.
