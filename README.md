# Cartoon Shorts Kit - port web (tahap 1)

Kit asli (Windows + Blender 5.3 + GPU) yang disesuaikan untuk sesi cloud Claude, dengan HP sebagai layar.

**Status: belum pernah merender 3D.** Baca `PORTING_REPORT.md` dan `FEATURE_PARITY_MATRIX.md` sebelum berharap hasil.

## Memakai dari Android

1. Simpan ZIP ini di HP (folder Download).
2. Buka aplikasi Claude, mulai chat baru, lampirkan ZIP.
3. Ketik: `Ekstrak ZIP ini, baca SKILL.md, lalu jalankan FIRST RUN.`
4. Claude harus melaporkan profil (A/B/C) dan meminta izin sebelum memasang apa pun. Bila instalasi paket ditolak, cek pengaturan Capabilities (eksekusi kode & akses jaringan package manager) lewat claude.ai di browser.
5. Akhir setiap sesi minta: `Kirim ZIP berisi folder cerita, skrip, preview yang disetujui, dan log.` Di chat baru, lampirkan ZIP itu lagi: **file dan paket tidak dijamin bertahan**.

Mengunduh hasil: ketuk kartu file di chat, lalu unduh/simpan. Kuota pesan plan Free bisa habis di tengah pekerjaan panjang; simpan ZIP sering.

## Instalasi (dalam sesi)

```bash
pip install bpy==5.3.1            # minta izin dulu; wheel 428 MB, Python 3.13
pip install -r requirements.txt   # opsional, sisanya (words.py dll.)
python runtime/detect.py --probe  # harus merender frame nyata untuk profil A/B
cd kit && python set_root.py && cd ..
python runtime/fonts.py /tmp/cfonts && export CARTOON_FONTS=/tmp/cfonts
```

`set_root.py` mengubah file di tempat, seperti di kit asli: jalankan pada salinan kerja.

## Uji pertama

`python tests/test_noblender.py` (sekitar 5 menit; `--assembly` menambah uji perakitan penuh). Harus 0 gagal. Uji ini bekerja pada salinan sementara.

## Alur produksi

Delapan fase di `SKILL.md`; ringkasan di `ORIGINAL_WORKFLOW.md`. Render panjang:

```bash
cd kit/rick-match/stories/NN-judul
python ../../../../runtime/render_queue.py --frames 1-233 --chunk 8 --out dbg/r_river_v1 -- \
  python ../../../../runtime/run_blender.py shot_render.py -- --shot dbg/shot_river --out {out} --frames {frames}
```
Kode keluar 75 = jalankan perintah yang sama lagi.

## Aset yang harus Anda unggah

`python runtime/asset_import.py checklist` menampilkan daftar Poly Haven + sapi Quaternius. Unduh di HP, unggah, lalu Claude mengimpornya. Suara/musik: unduh dari Freesound (hanya CC0/CC BY), catat pembuat & lisensi. VO: rekaman Anda atau alat suara pilihan Anda.

## Keterbatasan & pemecahan masalah

| Gejala | Arti / tindakan |
|---|---|
| `No Blender here` | bpy belum terpasang di sesi ini |
| `pip install bpy` gagal | Python harus 3.13; atau jaringan package manager dimatikan |
| `import bpy` gagal karena `lib*.so` | pustaka sistem kurang; laporkan nama file yang hilang |
| Unduhan 403 | situs diblokir sandbox: unduh di HP lalu unggah |
| Render diputus | jalankan ulang perintah antrean; turunkan `--chunk` |
| `locked by another render job` | tunggu; hanya satu render sekaligus |
| Huruf papan terlihat beda | font pengganti; unggah font asli, `fonts.py <dir> --user <folder>` |
| `words.py` gagal | butuh faster-whisper + model yang diunggah (`--model-dir`) |
| Final full-res terlalu lama | render final di PC ber-GPU dengan kit asli; bawa skrip cerita Anda |
