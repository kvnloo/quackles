"""Named Cycles CPU render presets (pure Python; importable without bpy).

Measured in Wave C4 (receipt: gs://kraj-gpu-credits-phase0/creative-waves/c4/cycles_clean.jsonl):
  fast      s8-oidn       1.639 s/frame  3.61x vs 48 spp  crop SSIM 0.942
  balanced  s16-oidn      2.465 s/frame  2.40x            crop SSIM 0.955
  hero      base-48-oidn  5.917 s/frame  1.00x            crop SSIM 0.968
"""
from __future__ import annotations

DEFAULT_PRESET = "hero"

_COMMON = {
    "use_denoising": True,
    "denoiser": "OPENIMAGEDENOISE",
    "adaptive_threshold": 0.04,
}

PRESETS = {
    "fast": {"samples": 8, **_COMMON},
    "balanced": {"samples": 16, **_COMMON},
    "hero": {"samples": 48, **_COMMON},
}


def add_preset_args(parser):
    """Add --preset and --samples. --samples defaults to None so an explicit value can win."""
    parser.add_argument("--preset", default=DEFAULT_PRESET, choices=sorted(PRESETS))
    parser.add_argument(
        "--samples",
        type=int,
        default=None,
        help="Override the preset's sample count (default: the preset's)",
    )


def resolve_cycles_settings(preset, samples=None):
    """Return Cycles settings for `preset`; an explicit `samples` overrides the preset's count."""
    if preset not in PRESETS:
        raise ValueError(f"unknown preset {preset!r}; choose from {sorted(PRESETS)}")
    settings = dict(PRESETS[preset])
    if samples is not None:
        settings["samples"] = samples
        # Legacy rule for explicit --samples: tighter threshold on long renders.
        settings["adaptive_threshold"] = 0.04 if samples < 64 else 0.02
    return settings
