"""Tests for P0 lifecycle persistence hardening, snapshot_diff, non-destructive routes, and unbounded STEP guards."""
import types
import unittest

from freecad.IntegraCADAlpha.lifecycle import snapshot_diff, _route_properties
from freecad.IntegraCADAlpha.commands import _is_unbounded_construction


class LifecyclePersistenceTests(unittest.TestCase):
    def test_snapshot_diff_reports_added_removed_and_modified_records(self):
        left = {
            'objects': [
                {'id': 'a', 'kind': 'CI_Panel', 'label': 'Panel', 'properties': {'width': 800}, 'parent_id': None},
                {'id': 'b', 'kind': 'CI_Device', 'label': 'PLC', 'properties': {'x': 1}, 'parent_id': 'a'},
            ],
            'connections': [{'id': 'c1', 'source_id': 'a', 'target_id': 'b', 'properties': {}}],
            'metadata': {},
        }
        right = {
            'objects': [
                {'id': 'a', 'kind': 'CI_Panel', 'label': 'Panel', 'properties': {'width': 800}, 'parent_id': None},
                {'id': 'b', 'kind': 'CI_Device', 'label': 'PLC', 'properties': {'x': 2}, 'parent_id': 'a'},
                {'id': 'd', 'kind': 'CI_Terminal', 'label': 'X1:1', 'properties': {}, 'parent_id': 'b'},
            ],
            'connections': [],
            'metadata': {},
        }
        diff = snapshot_diff(left, right)
        self.assertFalse(diff['equivalent'])
        self.assertEqual(diff['added_in_db'], [])
        self.assertEqual(diff['removed_in_db'], ['d'])
        self.assertEqual(diff['modified_objects'], ['b'])
        self.assertEqual(diff['added_connections_in_db'], ['c1'])

    def test_route_properties_preserves_saved_coordinates_when_cad_route_not_rebuilt(self):
        fake_doc = types.SimpleNamespace(getObject=lambda name: None)
        props = {
            'cables_object': 'WireFlex001',
            'route_points_mm': [[0.0, 0.0, 0.0], [100.0, 0.0, 0.0]],
            'length_m': 0.1,
        }
        result = _route_properties(fake_doc, props)
        self.assertEqual(result['route_status'], 'unrebuilt_missing_cad_route')
        self.assertEqual(result['route_points_mm'], props['route_points_mm'])
        self.assertEqual(result['length_m'], 0.1)

    def test_unbounded_construction_plane_filter(self):
        huge = types.SimpleNamespace(
            Shape=types.SimpleNamespace(
                isNull=lambda: False,
                BoundBox=types.SimpleNamespace(XLength=2e100, YLength=2e100, ZLength=2e100),
            )
        )
        normal = types.SimpleNamespace(
            Shape=types.SimpleNamespace(
                isNull=lambda: False,
                BoundBox=types.SimpleNamespace(XLength=71.2, YLength=130.0, ZLength=100.3),
            )
        )
        self.assertTrue(_is_unbounded_construction(huge))
        self.assertFalse(_is_unbounded_construction(normal))


if __name__ == '__main__':
    unittest.main()
