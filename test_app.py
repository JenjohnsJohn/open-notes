import json
from pathlib import Path
import tempfile
import unittest
import app


class Tests(unittest.TestCase):
    def test_journey_and_recovery(self):
        with tempfile.TemporaryDirectory() as root:
            folder = Path(root)
            self.assertTrue(app.run(folder, 'write list "red"') == "red")
            self.assertTrue(app.run(folder, 'write list "blue"') == "blue")
            self.assertTrue(app.run(folder, "previous list") == "red")
            self.assertTrue(app.run(folder, "read list") == "red")
            original = app.app.run(folder, "show")
            app.app.run(folder, "backup")
            (folder / app.STATE).write_text("{")
            with self.assertRaises(ValueError):
                app.app.run(folder, "show")
            self.assertEqual(app.app.run(folder, "restore"), original)
            with self.assertRaises((ValueError, KeyError, TypeError, IndexError)):
                app.app.run(folder, "unknown-command")
            self.assertEqual(app.app.run(folder, "show"), original)


if __name__ == "__main__":
    unittest.main()
