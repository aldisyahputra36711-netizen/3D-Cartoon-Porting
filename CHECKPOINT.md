# CHECKPOINT: sesi 2c, 22 Des 2026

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
1. Lingkungan kecil dari sets.py/farm.py asli; daftar aset (tekstur/HDRI/GLB) yang harus diunggah user (Tes 5).
2. Shot bake/render split (shot_bake.py, shot_render.py).
3. render_mblur pada beberapa frame (ukur biaya).

## Selesai di sesi 2c
Klip 48 f (EaseCam, render_queue resume, MP4), motion_check, freezedetect, shimmer, check_clip, EaseTurn.

## Pending
Tidak ada. Unduhan atau render panjang berikutnya perlu disebut biayanya dulu.

## Penghambat
Tanpa GPU; lambat di CPU. Aset Poly Haven/Freesound/GLB harus diunggah manual.

## File berubah sejak stage2 (stage4 menambah tests/blender/clip.py, turn_check.py, results/blender/clip)
tests/blender/*, tests/results/blender/*, tests/results/detect_session2_probe.json,
FEATURE_PARITY_MATRIX.md, PORTING_REPORT.md, CHECKPOINT.md
