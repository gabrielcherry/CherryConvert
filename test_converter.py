import os
import shutil
import tempfile
import unittest
from PIL import Image
from converter import convert_images

class TestConverter(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.mkdtemp()
        self.image_path = os.path.join(self.test_dir, 'test_jpg.jpg')
        img = Image.new('RGB', (100, 100), color='red')
        img.save(self.image_path)
        
        # transform to webp
        self.webp_path = os.path.join(self.test_dir, 'test_webp.webp')
        img.save(self.webp_path, 'WEBP')

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def test_convert_images(self):
        convert_images(self.test_dir)
        jpg_png_path = os.path.join(self.test_dir, 'test_jpg.png')
        webp_png_path = os.path.join(self.test_dir, 'test_webp.png')
        
        self.assertTrue(os.path.exists(jpg_png_path), "JPG to PNG conversion failed")
        self.assertTrue(os.path.exists(webp_png_path), "WEBP to PNG conversion failed")
        
        # Verify it's valid png
        try:
            with Image.open(png_path) as img:
                self.assertEqual(img.format, 'PNG')
        except Exception as e:
            self.fail(f"converted image is not valid PNG: {e}")

if __name__ == '__main__':
    unittest.main()
