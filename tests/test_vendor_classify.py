"""Fixtures for scripts/vendor_classify.py: real vendor names match, look-alikes do not."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))

from vendor_classify import classify  # noqa: E402


class VendorClassifyTests(unittest.TestCase):
    def test_real_vendor_names_match(self):
        self.assertEqual(classify('nVent Hoffman/11_DataSheets/Perforated Panels - Specification 00310.pdf'), ['nvent_hoffman'])
        self.assertEqual(classify('Hammond - EP3036 - Dimensional Drawing.pdf'), ['hammond'])
        self.assertIn('siemens', classify('6ES7214-1AH50-0XB0_datasheet_en.pdf'))
        self.assertIn('siemens', classify('G_ST70_XX_10176V.stp'))

    def test_look_alikes_do_not_match(self):
        self.assertEqual(classify('software-inventory.csv'), [])
        self.assertEqual(classify('AutomationML - Konventionen fuer die Bibliotheksentwicklung.pdf'), [])
        self.assertEqual(classify('ASME Y14.2 - Line Conventions and Lettering - 2014.pdf'), [])
        self.assertEqual(classify('405200857-INCOSE-IS2016-RDS-a-Common-Naming-Convention.pdf'), [])


if __name__ == '__main__':
    unittest.main()
