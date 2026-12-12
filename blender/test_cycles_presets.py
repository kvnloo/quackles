"""Unit tests for blender/cycles_presets.py. Stdlib only; no bpy needed.

Run: python3 -m unittest blender.test_cycles_presets
"""
import argparse
import unittest

from blender import cycles_presets as cp


def parse(*argv):
    p = argparse.ArgumentParser()
    cp.add_preset_args(p)
    return p.parse_args(list(argv))


class PresetTable(unittest.TestCase):
    def test_values(self):
        self.assertEqual(cp.PRESETS["fast"]["samples"], 8)
        self.assertEqual(cp.PRESETS["balanced"]["samples"], 16)
        self.assertEqual(cp.PRESETS["hero"]["samples"], 48)
        for p in cp.PRESETS.values():
            self.assertEqual(p["adaptive_threshold"], 0.04)

    def test_oidn_always_on(self):
        for name in cp.PRESETS:
            s = cp.resolve_cycles_settings(name, None)
            self.assertTrue(s["use_denoising"], name)
            self.assertEqual(s["denoiser"], "OPENIMAGEDENOISE", name)


class Cli(unittest.TestCase):
    def test_default_is_hero_48(self):
        a = parse()
        s = cp.resolve_cycles_settings(a.preset, a.samples)
        self.assertEqual(s["samples"], 48)

    def test_preset_parses(self):
        a = parse("--preset", "fast")
        self.assertEqual(cp.resolve_cycles_settings(a.preset, a.samples)["samples"], 8)

    def test_samples_override(self):
        a = parse("--preset", "fast", "--samples", "24")
        self.assertEqual(cp.resolve_cycles_settings(a.preset, a.samples)["samples"], 24)

    def test_samples_alone_keeps_legacy(self):
        a = parse("--samples", "64")
        s = cp.resolve_cycles_settings(a.preset, a.samples)
        self.assertEqual((s["samples"], s["adaptive_threshold"]), (64, 0.02))

    def test_invalid_preset(self):
        with self.assertRaises(SystemExit):
            parse("--preset", "ultra")
        with self.assertRaises(ValueError):
            cp.resolve_cycles_settings("ultra", None)


if __name__ == "__main__":
    unittest.main()
