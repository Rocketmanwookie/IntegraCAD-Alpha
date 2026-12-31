"""Checks for the example terminal maps built from Siemens EPLAN connection points."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAPS = ROOT / 'docs/cad/terminal-maps'
EXPECTED = {
    '6ES7214-1AH50-0XB0': 33,
    '6ES7221-1BH50-0XB0': 20,
    '6ES7222-5BH50-0XB0': 20,
    '6ES7231-4HF50-0XB0': 20,
    '6ES7232-4HF50-0XB0': 20,
}


class ExampleTerminalMapTests(unittest.TestCase):
    def load(self, article):
        text = (MAPS / f'{article}.json').read_text(encoding='utf-8')
        if text.startswith('version https://git-lfs.github.com/spec/v1'):
            self.fail(f"{article}.json is an unpulled Git LFS pointer; install git-lfs and run 'git lfs pull'")
        return json.loads(text)

    def test_every_example_article_has_a_map_with_the_expected_terminal_count(self):
        for article, count in EXPECTED.items():
            with self.subTest(article=article):
                doc = self.load(article)
                self.assertEqual(doc['article_number'], article)
                self.assertEqual(len(doc['terminals']), count)

    def test_positions_are_millimetre_triples_and_directions_are_present(self):
        for article in EXPECTED:
            doc = self.load(article)
            self.assertEqual(doc['units'], 'mm')
            for t in doc['terminals']:
                with self.subTest(article=article, label=t['label']):
                    self.assertEqual(len(t['position']), 3)
                    self.assertEqual(len(t['direction']), 3)

    def test_labels_are_unique_per_article(self):
        for article in EXPECTED:
            labels = [t['label'] for t in self.load(article)['terminals']]
            self.assertEqual(len(labels), len(set(labels)), article)

    def test_unwired_terminals_default_to_terminating_cap_and_each_map_cites_its_file(self):
        for article in EXPECTED:
            doc = self.load(article)
            self.assertEqual(doc['review_status'], 'needs_review')
            self.assertTrue(doc['source']['cad_file'].startswith('docs/cad/'))
            for t in doc['terminals']:
                with self.subTest(article=article, label=t['label']):
                    self.assertIsNone(t['wire'])
                    self.assertTrue(t['terminating_cap'])


if __name__ == '__main__':
    unittest.main()
