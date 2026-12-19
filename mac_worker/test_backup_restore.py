import importlib.util
import sqlite3
import tempfile
import unittest
from pathlib import Path

MODULE = Path(__file__).with_name("backup_restore.py")
spec = importlib.util.spec_from_file_location("backup_restore", MODULE)
backup_restore = importlib.util.module_from_spec(spec)
spec.loader.exec_module(backup_restore)


class BackupRestoreTests(unittest.TestCase):
    def test_backup_verify_and_restore_dry_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "live.sqlite3"
            con = sqlite3.connect(str(source))
            con.execute("CREATE TABLE notes(value TEXT)")
            con.execute("INSERT INTO notes VALUES('preserve-me')")
            con.commit()
            con.close()

            backup, manifest = backup_restore.backup(source, root / "backups")
            self.assertTrue(manifest.exists())
            verified = backup_restore.verify(backup)
            self.assertEqual(verified["integrity_check"], "ok")

            # Dry-run must not mutate the target.
            target = root / "target.sqlite3"
            con = sqlite3.connect(str(target))
            con.execute("CREATE TABLE sentinel(value TEXT)")
            con.execute("INSERT INTO sentinel VALUES('untouched')")
            con.commit()
            con.close()
            result = backup_restore.restore(backup, apply=False, destination=target)
            self.assertTrue(result["verified"])
            self.assertFalse(result["applied"])
            con = sqlite3.connect(str(target))
            self.assertEqual(con.execute("SELECT value FROM sentinel").fetchone()[0], "untouched")
            con.close()

            result = backup_restore.restore(backup, apply=True, destination=target)
            self.assertTrue(result["applied"])
            con = sqlite3.connect(str(target))
            self.assertEqual(con.execute("SELECT value FROM notes").fetchone()[0], "preserve-me")
            con.close()

    def test_detects_tampering(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "source.sqlite3"
            con = sqlite3.connect(str(source))
            con.execute("CREATE TABLE t(v)")
            con.commit()
            con.close()
            backup, _ = backup_restore.backup(source, root / "backups")
            with open(backup, "ab") as stream:
                stream.write(b"tamper")
            with self.assertRaises(RuntimeError):
                backup_restore.verify(backup)


if __name__ == "__main__":
    unittest.main()
