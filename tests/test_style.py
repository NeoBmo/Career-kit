import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class StyleTests(unittest.TestCase):
    def test_hyphenation_is_disabled(self) -> None:
        """Una palabra partida al final de línea puede ocultar una keyword a un ATS."""
        style = (ROOT / "styles" / "modern.tex").read_text(encoding="utf-8")
        self.assertRegex(style, r"\\hyphenpenalty\s*=\s*10000")
        self.assertRegex(style, r"\\exhyphenpenalty\s*=\s*10000")

    def test_style_gives_the_justifier_room(self) -> None:
        """Sin guionado, una línea muy justa puede desbordar; emergencystretch lo evita."""
        style = (ROOT / "styles" / "modern.tex").read_text(encoding="utf-8")
        self.assertRegex(style, r"\\emergencystretch\s*=\s*2em")


if __name__ == "__main__":
    unittest.main()
