import unittest

from PIL import Image

from utils.photo_utils import hex_to_rgb, replace_background, resize_to_preset


class PhotoUtilsTest(unittest.TestCase):
    def test_hex_to_rgb_accepts_common_six_digit_formats(self):
        self.assertEqual(hex_to_rgb("#438EDB"), (67, 142, 219))
        self.assertEqual(hex_to_rgb(" d32f2f "), (211, 47, 47))

    def test_hex_to_rgb_rejects_invalid_values(self):
        invalid_values = ["#FFF", "#12345G", "", None]

        for value in invalid_values:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    hex_to_rgb(value)

    def test_replace_background_composites_transparent_pixels(self):
        fg = Image.new("RGBA", (2, 1), (0, 0, 0, 0))
        fg.putpixel((0, 0), (255, 0, 0, 255))

        result = replace_background(fg, "#00FF00", feather_radius=0)

        self.assertEqual(result.mode, "RGB")
        self.assertEqual(result.getpixel((0, 0)), (255, 0, 0))
        self.assertEqual(result.getpixel((1, 0)), (0, 255, 0))

    def test_resize_to_preset_keeps_original_when_size_is_none(self):
        image = Image.new("RGB", (4, 3), "white")

        self.assertIs(resize_to_preset(image, None), image)

    def test_resize_to_preset_fills_target_size(self):
        image = Image.new("RGB", (4, 2), "white")

        resized = resize_to_preset(image, (3, 3))

        self.assertEqual(resized.size, (3, 3))


if __name__ == "__main__":
    unittest.main()
