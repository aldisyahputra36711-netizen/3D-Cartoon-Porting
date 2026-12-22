# Arsitektur original

Disusun dari analisis import (AST) atas semua file Python, bukan dari dokumentasi saja. Peran per file ada di `ORIGINAL_INVENTORY.md`.

## Lapisan

```
SKILL.md + references/          aturan, angka, alur (dibaca AI)
        |
Riset & cerita                  ricks-clips-study/tools: cuts.py <- measure_shorts.py
Suara & waktu kata              cartoon-daily/tools/words.py          (ffmpeg, faster-whisper, soundfile)
Aset                            scripts/polyhaven.py, rick-match/fetch_assets.py, sfx_library/fetch_freesound.py
        |
Lukis 2D (Python biasa)         kit2/vec.py -> kit2/rick10.py -> stories/.../chars/cast.py -> rig/toonparts.py, cards.py
                                kit2/flat_paint.py (normal_map), tex_paint*.py, s2_paint*.py
        |
Blender (bpy)                   sets.py <- props_lib.py, cow3d/toon_cow.py, farm.py
                                rig/toonrig.py <- kit2/flatshade.py, rig/lipsync.py
                                anim_*.py <- sets, r4lib, r4crowd, s2lib, s3lib, r5lib_*, r6lib_pen, toonrig
        |
Bake / render                   shot_bake.py -> shot.blend + state.pkl + meta.json -> shot_render.py (shotlib, camlib)
        |
QA                              tools/motion_check.py, study_camera/{camera_measure,gate,analyse}.py, world/w10_s09/{shimmer,check_clip}.py
        |
Rakit                           assemble_r6.py (ffmpeg), fullres_build.py, xray_anatomy_anim.py
```

## Ketergantungan yang perlu diperhatikan

- **Import berbasis `sys.path`**, bukan paket. Tata letak folder `kit/` harus dipertahankan; karena itu porting ini tidak memindahkan modul ke folder `character/`, `camera/`, dll.
- **`exec` antarskrip:** `anim_r4_ranch.py` meng-`exec` `s1b_c_stage.py`, `s1b_c_render.py`, `s2c_inject.py`, `s2c_render.py`; `anim_r4_s2a.py` meng-`exec` `s2a_*.py`; `clipA_*` dan `*_extra.py` disuntikkan lewat `shot_bake.py --inject` / `shot_render.py --extra`.
- **Subprocess Python dari dalam Blender:** `rig/toonrig.paint_faces` -> `rig/toonparts.py faces` (multiprocessing); `r5lib_flood.paint_faces_r6` -> `r5lib_flood_faces.py`; `anim_r5_xray.py` -> `r5_xray_diag.py`.
- **Cache:** set di `dbg/cache/*.blend` (kunci = opsi + hash sumber), wajah di `rig/faces/<role>/<md5>.png`.
- **Kunci proses:** folder `dbg/gpu_lock` (satu pekerjaan render).

## Dependensi pihak ketiga (dari import nyata)

| Paket | Dipakai oleh (jumlah file) | Disebut SKILL.md? |
|---|---|---|
| bpy / mathutils / bmesh / bpy_extras | 55 / 54 / 15 / 10 | ya (Blender 5.3) |
| numpy | 68 | ya |
| Pillow | 42 | ya |
| scipy | 5 | ya |
| opencv (`cv2`) | 3 | ya |
| faster_whisper | 1 (words.py) | ya |
| requests | 1 | ya |
| **soundfile** | 1 (words.py) | **tidak** |
| **matplotlib** | 1 (analyse.py) | **tidak** |
| ffmpeg (biner) | 9 | ya |

## Asumsi platform di source original

- Path `C:\cartoon-kit` (19 file; `set_root.py` menggantinya).
- Font `C:/Windows/Fonts/...` (12 file).
- Cycles `device="GPU"`, `compute_device_type="OPTIX"` (8 file).
- `tasklist` / `taskkill` (`render/watchdog.py`), PowerShell (`stay_awake_while_rendering.ps1`).

## Peta modul yang diminta instruksi porting -> lokasi nyata

| Modul | Lokasi |
|---|---|
| Orkestrasi AI | `SKILL.md`, `references/` |
| Cerita & riset | `references/research.md`, `kit/ricks-clips-study/` |
| Utilitas Python | `runtime/`, `scripts/`, `kit/set_root.py` |
| Eksekusi bpy | `runtime/run_blender.py` |
| Karakter | `kit/rick-match/kit2/`, `stories/01-salted-cows/{chars,rig,cow3d}/` |
| Lingkungan | `sets.py`, `farm.py`, `props_lib.py`, `r5lib_*` |
| Kamera & animasi | `shotlib.py`, `camlib.py`, `anim_*.py`, `r4lib.py`, `r4crowd.py` |
| Render & bake | `shot_bake.py`, `shot_render.py`, `runtime/render_queue.py`, `render/watchdog.py` |
| Audio | `words.py`, `rig/lipsync.py`, `sfx_library/` |
| Perakitan | `assemble_r6.py`, `fullres_build.py` |
| QA | `tools/`, `study_camera/`, `world/w10_s09/`, `tests/` |
| Aset | `runtime/asset_import.py`, `scripts/polyhaven.py` |
