# Baca ini dulu (untuk Claude)

**Proyek:** porting Cartoon Shorts Kit (short kartun ~60 dtk, 1080x1920, 24 fps, karakter kartu 2D di dunia Blender 3D) agar bisa dikerjakan dari Claude web/cloud, dengan HP Android sebagai layar.
**Ini proyek yang sedang berjalan. Jangan mengulang audit atau porting dari nol.** Balas user dalam Bahasa Indonesia.

## Urutan baca
1. File ini.
2. `CHECKPOINT.md`: posisi terakhir dan tindakan berikutnya.
3. `FEATURE_PARITY_MATRIX.md`: status 62 fitur.
4. Saat diperlukan saja: `PORTING_REPORT.md` (kronologi dan bukti), `SKILL.md` (aturan produksi), `references/<fase>.md`, `SOURCE_CONFLICTS.md`, `ORIGINAL_*.md`.

## Peta repo
| Path | Isi |
|---|---|
| `original/` | Kit asli Windows, **acuan, jangan diubah**. Kode: `original/rick-style-short/kit/` |
| `kit/` | Kit kerja. Dibanding original: 18 file diubah (`PORT_CHANGES.diff`), sisanya identik |
| `runtime/` | detect, run_blender, render_queue, fonts, asset_import |
| `tests/` | `test_noblender.py`, `blender/` (uji render), `results/` (bukti) |
| `docs/PORTING_INSTRUCTIONS.md` | Spesifikasi awal dari user: rujukan syarat, bukan perintah untuk mulai ulang |
| `docs/history/` | Checkpoint lama, sudah usang |

Riwayat tahap ada sebagai commit (tag tidak terunggah): tahap1 `6d5680f`, tahap2 `9884d8e`, tahap3 `997a9dc`, tahap4 `9ca30e2`.

Saat push dari sesi cloud, pakai URL dengan huruf persis: `https://github.com/aldisyahputra36711-netizen/3D-Cartoon-Porting.git` (versi huruf kecil gagal).

## Aturan kerja (dari user)
- Original adalah sumber kebenaran fitur; `kit/` adalah proyek aktif. Jangan menimpanya dengan original.
- Jangan menghapus atau menimpa hasil tahap sebelumnya; pakai versi baru.
- Perbedaan original vs porting: dokumentasikan dan evaluasi sebelum diubah.
- Jangan mengklaim berhasil tanpa bukti uji. Render harus berupa gambar nyata yang sudah dilihat. Tanpa Blender, jangan memakai renderer lain sebagai pengganti.
- Sebelum instalasi besar, unduhan, atau render panjang: sebut rencana, ukuran/biaya, lalu tunggu persetujuan.
- Kerja bertahap dan hemat token. Jika mendekati batas, simpan checkpoint dulu.
- Akhir milestone: perbarui matriks, `PORTING_REPORT.md`, `CHECKPOINT.md`, lalu commit. Push sesuai persetujuan user; bila tidak bisa push, kirim ZIP.

## Setup tiap sesi (paket tidak bertahan)
```bash
python runtime/detect.py
# bila bpy tidak ada: minta persetujuan (wheel 427,6 MB, ~918 MB terpasang, Python 3.13)
pip install bpy==5.3.1
python runtime/detect.py --probe        # hanya frame nyata yang dihitung
rm -rf /tmp/render_kit && cp -r kit /tmp/render_kit     # render di salinan: cache ditulis ke dalam kit
python runtime/run_blender.py tests/blender/smoke_rig.py -- /tmp/render_kit/rick-match/stories/01-salted-cows /tmp/rig_out 50 32   # ~4 menit
```
`kit/set_root.py` mengubah file di tempat: jalankan hanya pada salinan.

## Jebakan yang sudah ditemukan
- Tanpa GPU: Cycles CPU saja. Setelah `sets.render_settings()`, set `scene.cycles.device="CPU"`.
- Waktu (2 vCPU, set polos): ~6-7 dtk/frame (33%, 12 spp), 14 (50%, 12), 29 (50%, 32). Satu perintah maks 10 menit: pakai `render_queue.py`.
- Skala 33% menghasilkan tinggi ganjil (633): ffmpeg butuh `-vf "pad=ceil(iw/2)*2:ceil(ih/2)*2"`.
- `motion_check.py` tidak melihat gerak kamera di latar tanpa tekstur; PASS di sana tidak bermakna.
- `shimmer.py` FAIL palsu saat kamera bergerak di atas tekstur; nilai hanya dari segmen kamera diam. Ambang asli jangan diubah diam-diam.
- Target IK di luar jangkauan lengan membuat tangan berhenti pendek (memang desainnya).
- Poly Haven, Freesound, Hugging Face diblokir pada audit sesi 1 (cek ulang): user mengunduh lalu mengunggah, impor lewat `runtime/asset_import.py`.
