"""Stage 8 machine-placement and wire-length planning contract."""
import unittest

import integracad.engineering as engineering


class MachinePlacementTests(unittest.TestCase):
    def test_optional_machine_drawing_uses_explicit_estimate_basis(self):
        self.assertTrue(hasattr(engineering, 'machine_placement_defaults'))
        self.assertTrue(hasattr(engineering, 'wire_length_plan'))
        placement = engineering.machine_placement_defaults()
        self.assertEqual(placement['machine_drawing'], '')
        plan = engineering.wire_length_plan(placement, field_devices=2, managed_loads=1)
        self.assertEqual(plan['method'], 'estimated')
        self.assertEqual(plan['field_run_ft'], 25)
        self.assertEqual(plan['load_run_ft'], 30)
        self.assertTrue(plan['review_required'])


if __name__ == '__main__':
    unittest.main()
