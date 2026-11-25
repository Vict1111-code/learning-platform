#!/usr/bin/env python3
"""Non-executing Shop large-ZIP inspection tests."""
from __future__ import annotations
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import unittest
import zipfile

from scripts import inspect_shop_archive as shop


class ShopZipInspectorTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "test.zip"

    def write_zip(self, files):
        with zipfile.ZipFile(self.path, "w", zipfile.ZIP_DEFLATED) as z:
            for key, value in files.items():
                z.writestr(key, value)

    def test_valid_rails_metadata_without_execution(self):
        self.write_zip({"shop/Gemfile": "not executed", "shop/config/routes.rb": "",
                        "shop/app/helpers/products_helper.rb": ""})
        result = shop.scan_zip(self.path)
        self.assertTrue(result["zip_central_directory_valid"])
        self.assertTrue(result["zip_crc_valid"])
        self.assertTrue(result["rails_app_files_present"]["gemfile"])
        self.assertEqual(result["unsafe_paths_or_symlinks"], [])

    def test_archive_traversal_is_flagged_and_crc_skipped(self):
        self.write_zip({"../escape.rb": "unsafe"})
        result = shop.scan_zip(self.path)
        self.assertEqual(result["unsafe_paths_or_symlinks"], ["../escape.rb"])
        self.assertTrue(result["crc_skipped"])

    def test_entry_limit_skips_decompression(self):
        self.write_zip({"shop/Gemfile": "contents"})
        result = shop.scan_zip(self.path, max_entries=0)
        self.assertTrue(result["crc_skipped"])
        self.assertIsNone(result["zip_crc_valid"])

    def test_expansion_limit_skips_decompression(self):
        self.write_zip({"shop/Gemfile": "very large for fixture"})
        result = shop.scan_zip(self.path, expanded_limit=1)
        self.assertTrue(result["crc_skipped"])

    def test_wrong_url_disallowed_before_network(self):
        with patch.object(shop, "urlopen", side_effect=AssertionError("must not connect")):
            with self.assertRaises(ValueError):
                shop.inspect_shop("https://example.org/evil.zip")


if __name__ == "__main__":
    unittest.main()
