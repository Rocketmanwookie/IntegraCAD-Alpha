"""Protect line coverage, reference accuracy, and reproducible guide output."""
import ast
import html
from pathlib import Path
import re
import unittest

from scripts import explain_repository as guide


def source(text):
    return {'text': text, 'data': text.encode(), 'tree': ast.parse(text),
            'sha256': 'fixture-source-hash'}


class RepositoryGuideTests(unittest.TestCase):
    def test_every_physical_line_has_exact_source_and_a_unique_anchor(self):
        text = ('def check(value):\n'
                '    """Keep the supplied value."""\n'
                '    # a | b < c\n'
                '\n'
                '    if value:\n'
                '        return {"value": value,\n'
                '                "other": None}\n'
                '    return None\n')
        page = guide.page_for(Path('sample.py'), source(text), {}, {}, set())
        rows = re.findall(r'^\| <a id="L(\d+)"></a>\d+ \| <code>(.*?)</code> \| (.+) \|$', page, re.M)
        self.assertEqual([int(row[0]) for row in rows], list(range(1, 9)))
        decoded = [html.unescape(row[1]).replace('\u00a0', ' ') for row in rows]
        self.assertEqual(decoded, text.splitlines())
        self.assertTrue(all(row[2] for row in rows))
        self.assertIn('dictionary entry', html.unescape(rows[6][2]))

    def test_nested_conditions_retain_grouping(self):
        expression = ast.parse('a and (b or c)', mode='eval').body
        self.assertEqual(guide.expr(expression), '(a) and ((b) or (c))')

    def test_loop_else_and_try_else_describe_different_triggers(self):
        text = ('for item in values:\n    consume(item)\nelse:\n    complete()\n'
                'try:\n    operation()\nexcept ValueError:\n    recover()\n'
                'else:\n    success()\nfinally:\n    cleanup()\n')
        notes = guide.python_notes(text, ast.parse(text))
        self.assertIn('without break', notes[2])
        self.assertIn('protected block succeeds', notes[8])
        self.assertIn('whether', notes[10])

    def test_relative_and_lazy_imports_connect_to_real_sources(self):
        sources = {
            Path('pkg/__init__.py'): source(''),
            Path('pkg/editor.py'): source('def open_editor():\n    from .model import Record\n'),
            Path('pkg/model.py'): source('class Record:\n    pass\n'),
            Path('pkg/model_helpers.py'): source(''),
        }
        outgoing, incoming, _ = guide.connections(sources)
        self.assertIn(Path('pkg/model.py'), outgoing[Path('pkg/editor.py')])
        self.assertIn(Path('pkg/editor.py'), incoming[Path('pkg/model.py')])
        self.assertNotIn(Path('pkg/model_helpers.py'), outgoing[Path('pkg/editor.py')])

    def test_source_references_do_not_match_companion_filename_prefixes(self):
        sources = {Path('model.py'): source(''),
                   Path('reader.py'): source('page = "model.py.md"\n')}
        outgoing, _, _ = guide.connections(sources)
        self.assertNotIn(Path('model.py'), outgoing[Path('reader.py')])

    def test_same_basename_in_different_packages_has_a_distinct_companion(self):
        left = guide.companion(Path('integracad/__init__.py'))
        right = guide.companion(Path('integracad_server/__init__.py'))
        self.assertNotEqual(left, right)
        self.assertEqual(left.name, '__init__.py.md')

    def test_binary_image_gets_dimensions_without_fake_line_rows(self):
        import struct
        data = b'\x89PNG\r\n\x1a\n' + b'\0' * 8 + struct.pack('>II', 120, 80)
        entry = {'data': data, 'text': None, 'tree': None, 'sha256': 'fixture'}
        page = guide.page_for(Path('image.png'), entry, {}, {}, set())
        self.assertIn('120 × 80', page)
        self.assertNotIn('id="L1"', page)


if __name__ == '__main__':
    unittest.main()
