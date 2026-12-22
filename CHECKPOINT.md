# CHECKPOINT: sesi 2b, 22 Des 2026

## Selesai
- bpy 5.3.1 terpasang (disetujui), level B / profil B.
- Lulus: smoke scene; rig asli (kartu, cahaya, bayangan, IK, pose, foot plant, kedip/napas/spring, determinisme).
- Matriks dan laporan diperbarui. Source `kit/` tidak berubah.

## Sesi baru
    pip install bpy==5.3.1          # minta izin lagi; paket tidak bertahan
    python runtime/detect.py --probe
    cp -r kit /tmp/render_kit
    python runtime/run_blender.py tests/blender/smoke_rig.py -- /tmp/render_kit/rick-match/stories/01-salted-cows /tmp/rig_out 50 32

## Berikutnya (urut)
1. Klip 48 frame (33%, 12 spp, sekitar 5 menit render): MP4 dengan ffmpeg, lalu motion_check.py, freezedetect, shimmer.py pada render nyata (Tes 7 dan 8).
2. Kamera move-land-hold dengan EaseCam (shotlib.py) dan EaseTurn (camlib.py) asli (Tes 6).
3. Lingkungan kecil dari sets.py/farm.py; cek aset apa yang harus diunggah (Tes 5).
4. render_queue.py dengan render Blender nyata (resume).

## Pending persetujuan
Tidak ada. Unduhan atau render panjang berikutnya perlu disebut biayanya dulu.

## Penghambat
Tanpa GPU; lambat di CPU. Aset Poly Haven/Freesound/GLB harus diunggah manual.

## File berubah sejak stage2
tests/blender/*, tests/results/blender/*, tests/results/detect_session2_probe.json,
FEATURE_PARITY_MATRIX.md, PORTING_REPORT.md, CHECKPOINT.md
