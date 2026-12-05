"""Hardware workflow behavior with real calculations and isolated GUI interaction."""
from contextlib import ExitStack, contextmanager
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from integracad.project import ProjectStore
from freecad.IntegraCADAlpha import commands


class ConfiguratorWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads((Path(__file__).resolve().parents[1] /
                                   'examples/siemens-g2-catalog.json').read_text())
        self.stack = ExitStack()
        self.addCleanup(self.stack.close)
        directory = self.stack.enter_context(tempfile.TemporaryDirectory())
        self.store = self.stack.enter_context(ProjectStore(Path(directory) / 'project.sqlite'))
        self.project = self.store.create('CI_Project', 'Project', {
            'electrical_profile': 'US NFPA79', 'spare_fraction': 0.3,
            'ul508a_enabled': False})
        self.store.create('CI_Signal', 'Inputs', {
            'signal_class': 'DI', 'interface': 'PNP', 'quantity': 10})
        self.rail = self.store.create('CI_DINRail', 'Rail', {})
        app = SimpleNamespace(ParamGet=lambda _: SimpleNamespace(GetFloat=lambda *a: 0.2))
        self.stack.enter_context(patch.dict(sys.modules, FreeCAD=app))
        self.input = Mock(return_value=('Keep proposal only', True))
        self.warning = Mock()
        self.stack.enter_context(patch.object(commands, 'qt', return_value=(
            SimpleNamespace(QInputDialog=SimpleNamespace(getItem=self.input),
                            QMessageBox=SimpleNamespace(warning=self.warning)), None)))
        self.stack.enter_context(patch.object(commands, 'store', return_value=self.store))
        self.stack.enter_context(patch.object(commands, 'document', return_value=object()))
        self.show = self.stack.enter_context(patch.object(commands, 'show_result'))
        self.choose = self.stack.enter_context(patch.object(commands, 'choose_record', return_value=self.rail))
        self.bind = self.stack.enter_context(patch('freecad.IntegraCADAlpha.objects.bind'))
        self.transactions = []

        @contextmanager
        def transaction(doc, label):
            self.transactions.append(label)
            with self.store.transaction():
                yield self.store
        self.stack.enter_context(patch('freecad.IntegraCADAlpha.lifecycle.transaction', transaction))

    def test_blocked_proposal_can_place_after_specification_warning(self):
        props = dict(self.project['properties'], safety_category_3_requested=True)
        self.store.update(self.project['id'], properties=props)
        self.input.return_value = ('Place selected hardware candidate', True)

        def warn_before_placement(*args):
            self.assertEqual(self.transactions, [])
            self.choose.assert_not_called()
        self.warning.side_effect = warn_before_placement
        commands.configure_hardware_from_io(self.catalog)
        result = self.show.call_args_list[0].args[1]
        self.assertEqual(result['status'], 'blocked_missing_input')
        self.assertIsNotNone(result['plc_station']['selected'])
        self.assertEqual(len(result['panel_subsystems']), 13)
        self.assertIn('power_budgets', result)
        self.warning.assert_called_once()
        warning_text = self.warning.call_args.args[2]
        self.assertIn('does not meet the specifications', warning_text)
        self.assertIn('safety_rated=False', warning_text)
        cpu, = self.store.list('CI_SiemensS71200')
        self.assertEqual(cpu['properties']['review_status'], 'needs_review')
        self.assertEqual(cpu['parent_id'], self.rail['id'])

    def test_blocked_proposal_only_keeps_findings_without_mutation(self):
        self.store.update(self.project['id'], properties=dict(
            self.project['properties'], safety_category_3_requested=True))
        before = self.store.snapshot()
        commands.configure_hardware_from_io(self.catalog)
        self.assertEqual(self.show.call_args.args[1]['status'], 'blocked_missing_input')
        self.warning.assert_not_called()
        self.choose.assert_not_called()
        self.assertEqual(self.store.snapshot(), before)

    def test_proposal_only_displays_full_result_without_mutation(self):
        before = self.store.snapshot()
        commands.configure_hardware_from_io(self.catalog)
        result = self.show.call_args.args[1]
        self.assertEqual(result['io_demand']['required']['DI:PNP'], 13)
        self.assertIn('project_design_constraints', result)
        self.assertEqual(len(result['panel_subsystems']), 13)
        self.choose.assert_not_called()
        self.assertEqual(self.transactions, [])
        self.assertEqual(self.store.snapshot(), before)

    def test_no_selected_station_does_not_offer_placement(self):
        commands.configure_hardware_from_io({'products': []})
        self.assertIsNone(self.show.call_args.args[1]['plc_station']['selected'])
        self.input.assert_not_called()
        self.assertEqual(self.transactions, [])

    def test_cancelled_action_or_rail_does_not_mutate(self):
        before = self.store.snapshot()
        for action, rail in ((('Place selected hardware candidate', False), self.rail),
                             (('Place selected hardware candidate', True), None)):
            with self.subTest(action=action, rail=rail):
                self.input.return_value = action
                self.choose.return_value = rail
                commands.configure_hardware_from_io(self.catalog)
                self.assertEqual(self.transactions, [])
                self.assertEqual(self.store.snapshot(), before)

    def test_places_cpu_and_module_with_sources_review_and_rail_ownership(self):
        self.store.create('CI_Signal', 'Analog inputs', {
            'signal_class': 'AI', 'interface': '4-20mA', 'quantity': 4})
        self.input.return_value = ('Place selected hardware candidate', True)
        commands.configure_hardware_from_io(self.catalog)
        cpu, = self.store.list('CI_SiemensS71200')
        module, = self.store.list('CI_Device')
        self.assertEqual(cpu['properties']['article_number'], '6ES7214-1AH50-0XB0')
        self.assertEqual(module['properties']['article_number'], '6ES7231-4HF50-0XB0')
        self.assertEqual(module['properties']['station_id'], cpu['id'])
        self.assertIsNone(cpu['properties']['station_id'])
        for record in (cpu, module):
            self.assertEqual(record['parent_id'], self.rail['id'])
            self.assertEqual(record['properties']['review_status'], 'needs_review')
            self.assertTrue(record['properties']['source'])
            self.assertIn('fewest modules', record['properties']['selection_basis'])
        self.assertEqual(len(self.transactions), 1)
        self.assertEqual(self.bind.call_count, 2)

    def test_matching_library_asset_uses_existing_geometry_placement(self):
        product = self.catalog['products'][0]
        asset = self.store.create('CI_LibraryPart', 'CPU model', {
            'article_number': product['id'], 'manufacturer': product.get('manufacturer', ''),
            'asset_path': 'fixture.step'})
        self.input.return_value = ('Place selected hardware candidate', True)
        created = {'id': 'placed-cpu'}
        with patch.object(commands, '_place_asset', return_value=created) as place:
            commands.configure_hardware_from_io(self.catalog)
        props, kind, rail = place.call_args.args[1:]
        self.assertEqual(props['library_part_id'], asset['id'])
        self.assertEqual(props['review_status'], 'needs_review')
        self.assertEqual(props['source'], product['source'])
        self.assertEqual(kind, 'CI_SiemensS71200')
        self.assertEqual(rail['id'], self.rail['id'])
        self.bind.assert_not_called()
