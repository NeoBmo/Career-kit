import unittest

from scripts.page_count import pages_from_log


class PageCountTests(unittest.TestCase):
    def test_one_page(self) -> None:
        self.assertEqual(pages_from_log("Output written on cv.pdf (1 page)."), 1)

    def test_several_pages(self) -> None:
        self.assertEqual(
            pages_from_log("Output written on cv.pdf (3 pages, 12345 bytes)."), 3)

    def test_log_without_output_line(self) -> None:
        self.assertIsNone(pages_from_log("Transcript written on cv.log."))

    def test_wrapped_line_is_not_guessed(self) -> None:
        self.assertIsNone(pages_from_log("Output written on cv.pdf\n(3 pages)."))


if __name__ == "__main__":
    unittest.main()
