"""Pure-Python pagination & overflow regressions for TechDraw multi-page schedules (#8 / R34)."""
import unittest
import uuid
from freecad.IntegraCADAlpha.drawings import validate_schedule_pagination


def _rec(rid, kind, label=None, **props):
    return {'id': rid, 'kind': kind, 'label': label or rid, 'properties': props, 'parent_id': None}


class TechDrawOverflowPaginationTests(unittest.TestCase):
    def test_long_ul_audit_heading_wraps_without_losing_review_disclaimer(self):
        records = [
            _rec('p1', 'CI_Project', ul508a_enabled=True),
            _rec('d1', 'CI_Device', part_number='X', ul_status='UL_Listed',
                 ul_ccn='NRAQ', ul_file_number='E116536',
                 source={'document': 'UL', 'locator': 'NRAQ.E116536'}),
        ]
        report = validate_schedule_pagination(records)
        self.assertTrue(report['within_width_bound'])
        text = ''.join(line for chunk in report['chunks'] for line in chunk)
        self.assertIn('UL 508A Component Audit - Acceptance Documentation Package', text)
        self.assertIn('Software output does NOT confer UL Listing or NITW certification.', text)

    def test_55_rows_with_long_part_numbers_and_uuids_paginate_without_loss(self):
        records = [_rec('p1', 'CI_Project', ul508a_enabled=True)]
        expected_tokens = []
        for idx in range(1, 31):
            tok = f'LONG-ARTICLE-NUMBER-{idx:03d}-6ES7214-1AH50-0XB0-ABCDEFGHIJ'
            expected_tokens.append(tok)
            records.append(_rec(
                f'd{idx}', 'CI_Device', f'Device {idx:03d}',
                part_number=tok, ul_status='UL_Listed', ul_ccn='NRAQ', ul_file_number='E116536',
                source={'document': 'UL', 'locator': 'NRAQ.E116536'},
            ))
        for idx in range(1, 26):
            sig_id = f'SIG-UUID-{idx:03d}-c658d03b-d497-41ab-8cc9-75e62c17b421'
            expected_tokens.append(f'I{idx // 8}.{idx % 8}')
            records.append(_rec(
                sig_id, 'CI_Signal', f'Sensor {idx:03d}',
                signal_class='DI', interface='PNP', plc_label=f'I{idx // 8}.{idx % 8}',
            ))

        report = validate_schedule_pagination(records)
        self.assertGreaterEqual(report['sheet_count'], 4)
        self.assertTrue(report['within_width_bound'])
        self.assertTrue(report['within_sheet_bound'])
        combined = ''.join(line for chunk in report['chunks'] for line in chunk)
        for token in expected_tokens:
            self.assertIn(token, combined)


    def test_full_uuids_in_wire_and_form_columns_are_printed_intact_across_sheets(self):
        def ident(n):
            return str(uuid.UUID(int=n))

        records = [_rec('p1', 'CI_Project', ul508a_enabled=True)]
        expected = []
        for idx in range(1, 21):
            start, end = ident(1000 + idx), ident(2000 + idx)
            records.append(_rec(f'part-{idx}', 'CI_Device', f'Endpoint {idx:02d}', part_number=f'PN-{idx:03d}'))
            records.append(_rec(f'wire-{idx}', 'CI_Wire', f'W{idx:03d}', from_id=start, to_id=end,
                                color='BK', size='14', size_unit='AWG', connection_type='power'))
            expected += [start, end]
        for idx in range(1, 16):
            request, record = ident(3000 + idx), ident(4000 + idx)
            records.append(_rec(f'form-{idx}', 'CI_FormSubmission', f'Form {idx:02d}',
                                request_id=request, record_id=record, workflow_status='approved',
                                source_reviewer='Source Reviewer', local_reviewer='Local Reviewer'))
            expected += [request, record]

        report = validate_schedule_pagination(records)
        self.assertGreaterEqual(report['sheet_count'], 5)
        self.assertTrue(report['within_width_bound'])
        self.assertTrue(report['within_sheet_bound'])
        combined = '\n'.join(line for chunk in report['chunks'] for line in chunk)
        missing = [token for token in expected if token not in combined]
        self.assertEqual(missing, [], 'UUIDs missing or split in the paginated schedule')


if __name__ == '__main__':
    unittest.main()
