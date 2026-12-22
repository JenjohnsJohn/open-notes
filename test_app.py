import json
from pathlib import Path
import tempfile
import unittest
import app


class Tests(unittest.TestCase):
    def test_journey_and_recovery(self):
        with tempfile.TemporaryDirectory() as root:
            folder = Path(root)
            self.assertTrue(run(folder, 'write list "red"') == "red")
            self.assertTrue(run(folder, 'write list "blue"') == "blue")
            self.assertTrue(run(folder, "previous list") == "red")
            self.assertTrue(run(folder, "read list") == "red")
            original = app.run(folder, "show")
            app.run(folder, "backup")
            (folder / app.STATE).write_text("{")
            with self.assertRaises(ValueError):
                app.run(folder, "show")
            self.assertEqual(app.run(folder, "restore"), original)
            with self.assertRaises((ValueError, KeyError, TypeError, IndexError)):
                app.run(folder, "unknown-command")
            self.assertEqual(app.run(folder, "show"), original)


if __name__ == "__main__":
    unittest.main()
