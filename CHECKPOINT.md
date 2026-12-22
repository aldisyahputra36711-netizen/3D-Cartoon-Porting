# CHECKPOINT: 22 Des 2026, setelah tahap 4

## Posisi
- Runtime terakhir: level B / profil B (bpy 5.3.1, Cycles CPU).
- Matriks: 16 FULLY PORTED, 9 ADAPTED, 0 PARTIALLY, 5 NOT PORTABLE, 32 NOT TESTED (62).
- Sudah terbukti: rig asli, kartu + cahaya + bayangan, IK, foot plant, EaseCam, klip 48 frame MP4, resume render_queue, QA dasar.
- Belum ada short yang jadi. Set asli, suara pada render nyata, motion blur, full-res belum diuji.

## Berikutnya (urut)
1. Tes 5, lingkungan: baca `kit/rick-match/stories/01-salted-cows/sets.py` dan `farm.py`, daftar aset (tekstur/HDRI/GLB) yang dibutuhkan beserta ukuran, minta user mengunggah. Coba dulu builder yang paling sedikit butuh aset.
2. Bake/render split (`shot_bake.py`, `shot_render.py`).
3. `render_mblur` pada beberapa frame, ukur biaya.
4. Perakitan dengan klip render nyata + audio (butuh VO/foley dari user).

## Persetujuan yang berlaku
Tidak ada yang terbawa. Minta lagi untuk instalasi, unduhan, render panjang.

## Penghambat
Tanpa GPU; aset eksternal harus diunggah manual; contoh Salted Cows tidak bisa dirender utuh (tekstur, voice, musik tidak disertakan).
