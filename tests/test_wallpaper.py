import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('wallpaper', ROOT/'app/welcome/wallpaper.py')
wallpaper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wallpaper)


class Settings:
    def __init__(self, values):
        self.values = dict(values)
        self.pending = None
        self.locked = set()
        self.fail = None

    def get_string(self, key): return self.values[key]
    def is_writable(self, key): return key not in self.locked
    def delay(self): self.pending = self.values.copy()
    def set_string(self, key, value):
        if key == self.fail: return False
        self.pending[key] = value
        return True
    def apply(self): self.values = self.pending; self.pending = None
    def revert(self): self.pending = None


class WallpaperTests(unittest.TestCase):
    def fixture(self, root):
        light, dark, guide = wallpaper.paths(root)
        for p in (light, dark, guide): p.touch()
        values = dict(zip(wallpaper.KEYS, (light.as_uri(), dark.as_uri())))
        values['picture-options'] = 'zoom'
        return Settings(values)

    def test_explicit_toggle_changes_both_appearances_and_restores_clean_pair(self):
        with tempfile.TemporaryDirectory() as tmp:
            settings = self.fixture(tmp)
            original = settings.values.copy()
            self.assertEqual(wallpaper.state(settings, tmp), (False, True))
            self.assertEqual(settings.values, original)
            wallpaper.set_visible(settings, True, tmp)
            self.assertEqual(settings.values['picture-options'], 'scaled')
            self.assertEqual(wallpaper.state(settings, tmp), (True, True))
            wallpaper.set_visible(settings, False, tmp)
            self.assertEqual(settings.values, original)

    def test_other_background_chosen_since_review_is_preserved(self):
        with tempfile.TemporaryDirectory() as tmp:
            settings = self.fixture(tmp)
            self.assertTrue(wallpaper.state(settings, tmp)[1])
            settings.values['picture-uri-dark'] = 'file:///personal/photo.png'
            original = settings.values.copy()
            with self.assertRaises(ValueError): wallpaper.set_visible(settings, True, tmp)
            self.assertEqual(settings.values, original)

    def test_locked_or_missing_asset_never_changes_preferences(self):
        with tempfile.TemporaryDirectory() as tmp:
            settings = self.fixture(tmp)
            original = settings.values.copy()
            settings.locked.add('picture-uri-dark')
            with self.assertRaises(ValueError): wallpaper.set_visible(settings, True, tmp)
            settings.locked.clear()
            wallpaper.paths(tmp)[2].unlink()
            with self.assertRaises(ValueError): wallpaper.set_visible(settings, True, tmp)
            self.assertEqual(settings.values, original)

    def test_rejected_second_key_reverts_the_pair(self):
        with tempfile.TemporaryDirectory() as tmp:
            settings = self.fixture(tmp)
            original = settings.values.copy()
            settings.fail = 'picture-uri-dark'
            with self.assertRaises(ValueError): wallpaper.set_visible(settings, True, tmp)
            self.assertEqual(settings.values, original)
            self.assertIsNone(settings.pending)

    def test_rejected_scaling_reverts_images_as_well(self):
        with tempfile.TemporaryDirectory() as tmp:
            settings = self.fixture(tmp)
            original = settings.values.copy()
            settings.fail = 'picture-options'
            with self.assertRaises(ValueError):
                wallpaper.set_visible(settings, True, tmp)
            self.assertEqual(settings.values, original)


if __name__ == '__main__': unittest.main()
