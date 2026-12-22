# CHECKPOINT: sesi 2, 22 Des 2026

## Selesai
- Arsip Tahap 1 diverifikasi terhadap original (484 identik, 18 diubah, 0 baru di `kit/`).
- Probe runtime: level D / profil C. Belum ada render 3D.
- Ketersediaan `bpy==5.3.1` dan library sistem diperiksa.

## Menunggu persetujuan user
Instalasi `bpy==5.3.1` (unduhan 427,6 MB dari PyPI, plus cattrs, cython, zstandard).

## Perintah berikutnya (setelah disetujui), dari folder proyek
    pip install bpy==5.3.1
    python runtime/detect.py --probe
Probe gagal: catat error persis, tetap profil C.
Probe lulus: smoke test cube/kamera/lampu/material -> PNG (lihat hasilnya), ukur detik/frame;
lalu kartu sejajar kamera + cahaya + bayangan nyata; lalu rig/keyframe dasar.
Jalankan di salinan kerja sebelum `set_root.py` (mengubah file di tempat).

## Penghambat
- Tanpa GPU (Eevee/OptiX tidak tersedia); waktu render CPU belum diukur.
- Aset Poly Haven/Freesound/GLB harus diunggah manual.

## File berubah di sesi ini
CHECKPOINT.md (baru), PORTING_REPORT.md (bagian Sesi 2), tests/results/detect_session2.json (baru).
Tidak ada perubahan source.
