import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

import sortwords


class EmptyInputTest(unittest.TestCase):
    def test_empty_file_emits_empty_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'words.txt'
            path.write_text('\n\n', encoding='utf-8')
            out = StringIO()
            with redirect_stdout(out):
                code = sortwords.main(['--json', str(path)])
        self.assertEqual(code, 0)
        payload = json.loads(out.getvalue())
        self.assertEqual(payload['count'], 0)
        self.assertEqual(payload['words'], [])


if __name__ == '__main__':
    unittest.main()
