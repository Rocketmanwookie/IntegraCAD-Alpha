"""Pure-Python / isolated PySide regressions for R43/R44 edge cases (#9)."""
import math
from pathlib import Path
import tempfile
import unittest

from integracad.project import ProjectStore
from freecad.IntegraCADAlpha.hardware_browser import catalog_items, filter_items
from freecad.IntegraCADAlpha.terminal_placement import apply_mapping


class GuiAndTerminalEdgeCaseTests(unittest.TestCase):
    def test_r43_empty_search_and_unsupported_category_return_no_items(self):
        catalog = {'products': [
            {'article_number': 'CPU-1', 'manufacturer': 'Siemens', 'kind': 'cpu', 'label': 'CPU 1214C'},
            {'article_number': 'SM-1', 'manufacturer': 'Siemens', 'kind': 'module', 'label': 'SM 1221'},
        ]}
        items = catalog_items(catalog)
        self.assertEqual(filter_items(items, category='UnsupportedCategory'), [])
        self.assertEqual(filter_items(items, category='CPU', search='NONEXISTENT'), [])
        self.assertEqual(len(filter_items(items, category='Signal module')), 1)

    def test_r44_invalid_owner_and_nonfinite_coordinates_leave_store_clean(self):
        with tempfile.TemporaryDirectory() as d:
            with ProjectStore(Path(d) / 'project.sqlite') as store:
                panel = store.create('CI_Panel', 'Panel', {'width': 600, 'height': 800, 'depth': 250})
                dev = store.create('CI_Device', 'CPU', {'article_number': '6ES7214-1AH50-0XB0'})
                with self.assertRaises(ValueError):
                    apply_mapping(store, panel['id'], {'pin': 'X1:1', 'position': [0, 0, 0], 'direction': [0, 0, 1], 'mapping': 'manual'})
                for bad_pos in ([float('nan'), 0, 0], [float('inf'), 0, 0], [0, -float('inf'), 0]):
                    with self.assertRaises(ValueError):
                        apply_mapping(store, dev['id'], {'pin': 'X1:1', 'position': bad_pos, 'direction': [0, 0, 1], 'mapping': 'manual'})
                self.assertEqual(store.list('CI_Terminal'), [])


class CommandRegistrationTests(unittest.TestCase):
    def test_register_does_not_register_duplicate_command_ids(self):
        import sys
        from types import SimpleNamespace
        from unittest.mock import patch
        from freecad.IntegraCADAlpha import commands

        registered = []
        fake_gui = SimpleNamespace(addCommand=lambda name, cmd: registered.append(name))
        with patch.dict(sys.modules, {'FreeCADGui': fake_gui}):
            commands.register()
        self.assertEqual(registered.count('IA_BOM'), 1)
        self.assertEqual(len(registered), len(set(registered)))


if __name__ == '__main__':
    unittest.main()
