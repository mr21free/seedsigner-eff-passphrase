from PIL import Image, ImageDraw

# Must precede any seedsigner.gui import; mocks out RPi hardware dependencies.
import base  # noqa: F401

from seedsigner.gui.keyboard import Keyboard


def _make_draw():
    image = Image.new("RGB", (240, 240))
    return ImageDraw.Draw(image)


def test_keyboard_display_uppercase_only_affects_rendered_letter():
    """
    `display_uppercase` must only change what's drawn (`Key.letter`), never the
    `Key.code` used for matching/active-key logic against the (lowercase) wordlist.
    """
    keyboard = Keyboard(draw=_make_draw(), charset="abc", rows=1, cols=3, additional_keys=[], display_uppercase=True)

    keys = keyboard.keys[0]
    assert [key.letter for key in keys] == ["A", "B", "C"]
    assert [key.code for key in keys] == ["a", "b", "c"]


def test_keyboard_display_uppercase_defaults_to_lowercase_rendering():
    keyboard = Keyboard(draw=_make_draw(), charset="abc", rows=1, cols=3, additional_keys=[])

    keys = keyboard.keys[0]
    assert [key.letter for key in keys] == ["a", "b", "c"]
    assert [key.code for key in keys] == ["a", "b", "c"]
