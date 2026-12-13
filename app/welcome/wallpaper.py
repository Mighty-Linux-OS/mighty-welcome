# SPDX-License-Identifier: GPL-3.0-or-later
"""Explicit per-user switch between the two Blueprint wallpaper variants."""
from pathlib import Path

KEYS = ('picture-uri', 'picture-uri-dark')
BASE = Path('/usr/share/backgrounds/mighty')


def paths(base=BASE):
    base = Path(base).resolve()
    return tuple(base / name for name in ('blueprint-light.png', 'blueprint.png', 'blueprint-shortcuts-en.png'))


def state(settings, base=BASE):
    light, dark, guide = paths(base)
    allowed = {p.as_uri() for p in (light, dark, guide)}
    current = tuple(settings.get_string(key) for key in KEYS)
    active = current == (guide.as_uri(), guide.as_uri())
    available = all(p.is_file() for p in (light, dark, guide))
    supported = all(value in allowed for value in current)
    writable = all(settings.is_writable(key) for key in (*KEYS, 'picture-options'))
    return active, available and supported and writable


def set_visible(settings, visible, base=BASE):
    # Re-read when clicked: never replace another wallpaper chosen meanwhile.
    if not state(settings, base)[1]:
        raise ValueError('Select the installed Mighty Blueprint wallpaper first.')
    light, dark, guide = paths(base)
    values = (guide, guide) if visible else (light, dark)
    settings.delay()
    try:
        for key, value in zip(KEYS, values):
            if not settings.set_string(key, value.as_uri()):
                raise ValueError('Wallpaper preference is not writable.')
        # Fit the whole guide on 16:10 and other displays. Clean Blueprint uses zoom.
        if not settings.set_string('picture-options', 'scaled' if visible else 'zoom'):
            raise ValueError('Wallpaper scaling is not writable.')
        settings.apply()
    except Exception:
        settings.revert()
        raise
