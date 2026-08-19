import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

import sortwords


class ReadWordsTest(unittest.TestCase):
    def test_skips_blank_lines(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'words.txt'
            path.write_text('alpha\n\n beta \n', encoding='utf-8')
            self.assertEqual(sortwords.read_words(path), ['alpha', 'beta'])


class SortWordsTest(unittest.TestCase):
    def test_orders_by_length_then_text(self):
        words = ['delta', 'c', 'alpha', 'bb']
        self.assertEqual(sortwords.sort_words(words), ['c', 'bb', 'alpha', 'delta'])

    def test_keeps_input_order_for_equal_keys(self):
        words = ['Aa', 'aa', 'b']
        self.assertEqual(sortwords.sort_words(words), ['b', 'Aa', 'aa'])

    def test_reverse_order(self):
        words = ['delta', 'c', 'alpha', 'bb']
        self.assertEqual(sortwords.sort_words(words, reverse=True), ['delta', 'alpha', 'bb', 'c'])

    def test_length_bounds(self):
        words = ['a', 'bb', 'ccc', 'dddd']
        self.assertEqual(sortwords.sort_words(words, min_length=2, max_length=3), ['bb', 'ccc'])


class CliTest(unittest.TestCase):
    def test_json_envelope(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'words.txt'
            path.write_text('delta\nalpha\nbb\nc\n', encoding='utf-8')
            out = StringIO()
            with redirect_stdout(out):
                code = sortwords.main(['--json', str(path)])
        self.assertEqual(code, 0)
        payload = json.loads(out.getvalue())
        self.assertEqual(payload['count'], 4)
        self.assertEqual(payload['words'], ['c', 'bb', 'alpha', 'delta'])

    def test_plain_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'words.txt'
            path.write_text('beta\na\n', encoding='utf-8')
            out = StringIO()
            with redirect_stdout(out):
                code = sortwords.main([str(path)])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue().splitlines(), ['a', 'beta'])


if __name__ == '__main__':
    unittest.main()
