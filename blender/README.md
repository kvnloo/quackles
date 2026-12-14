# First-frame Blender studio

The landing hero is a **Cycles still**, not CSS set dressing. This folder rebuilds that still.

## What is in the scene

- Official Microduck (`public/robot/mjlab/microduck.glb`) assembled from `kinematics.json` (MJCF Z-up, classic cream materials).
- Cream cyclorama + alcove arch, cobalt Apollo bust panel, limestone plinths, glass orb, cobalt square frame, Creation-of-Adam print, leaf.
- Three lighting plates: **white** (poster cream), **cobalt**, **dark**.

## Rebuild

Blender 4.2.x on `$PATH` (install: `~/.local/blender-4.2.23`, symlink `~/.local/bin/blender`).

```bash
python3 blender/prepare_textures.py
PATH="$HOME/.local/bin:$PATH" blender --background --python blender/build_poster.py -- \
  --plate all --samples 48 --res 430 932
python3 blender/export_jpeg.py
```

Outputs:

- `blender/out/frame-{white,cobalt,dark}.png`
- `public/poster/frame-{white,cobalt,dark}.jpg` (and `.png`)
- `blender/poster_studio.blend` (gitignored)

Layout inspect (fast):

```bash
PATH="$HOME/.local/bin:$PATH" blender --background --python blender/build_poster.py -- \
  --plate white --preset balanced --res 430 932
```

## Render presets

`--preset {fast,balanced,hero}` picks a Cycles CPU sample budget. OIDN denoising is on in all of them. Default is `hero` (48 spp), so existing calls behave the same. An explicit `--samples N` overrides the preset's sample count.

| Preset | spp | Adaptive threshold | Wave C4 row | s/frame | Speedup | Crop SSIM |
|---|---|---|---|---|---|---|
| `fast` | 8 | 0.04 | `s8-oidn` | 1.639 | 3.61x | 0.942 |
| `balanced` | 16 | 0.04 | `s16-oidn` | 2.465 | 2.40x | 0.955 |
| `hero` | 48 | 0.04 | `base-48-oidn` | 5.917 | 1.00x | 0.968 |

Receipt (64 rows): `gs://kraj-gpu-credits-phase0/creative-waves/c4/cycles_clean.jsonl`. Use `hero` for shipped poster frames. Preset tests: `python3 -m unittest blender.test_cycles_presets`.

Quarry PBR maps live in `blender/assets/` (gitignored, `quarry_wall_*`). If they are missing the script falls back to procedural limestone.
