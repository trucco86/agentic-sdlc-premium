import unittest
import fitz

from scripts.reader_layout import blank_band, compact_svg, compact_text


class ReaderLayoutTests(unittest.TestCase):
    def test_white_band_compaction_preserves_pixels_and_footer(self):
        with fitz.open() as doc:
            page = doc.new_page(width=595, height=842)
            page.insert_text((50, 60), "Chapter content")
            page.insert_text((50, 815), "Footer and page number")
            band = blank_band(page)
            self.assertIsNotNone(band)
            self.assertGreater(band[1] - band[0], 600)
            svg = page.get_svg_image(text_as_path=False)
            strips = compact_svg(svg, band)
            self.assertIsNotNone(strips)
            self.assertEqual(len(strips), 2)
            self.assertLess(sum(height for _, height in strips), 240)
            with fitz.open("svg", strips[0][0].encode()) as upper, fitz.open("svg", strips[1][0].encode()) as lower:
                self.assertIn("Chapter content", upper[0].get_text())
                self.assertIn("Footer and page number", lower[0].get_text())

    def test_compaction_refuses_nonwhite_content(self):
        with fitz.open() as doc:
            page = doc.new_page(width=595, height=842)
            page.insert_text((50, 400), "Do not remove")
            svg = page.get_svg_image(text_as_path=False)
            self.assertIsNone(compact_svg(svg, (200, 600)))

    def test_blank_text_lines_compacted_without_changing_tokens(self):
        original = "Title\n\n\n\n\n    void verify() {\n        return;\n    }\n\n\nConclusion"
        compacted = compact_text(original)
        self.assertNotIn("\n\n\n", compacted)
        self.assertEqual(original.split(), compacted.split())
        self.assertIn("        return;", compacted)
