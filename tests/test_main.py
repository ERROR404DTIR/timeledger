import sqlite3, unittest
from main import init_db,start_session,stop_session,totals
class TimeLedgerTests(unittest.TestCase):
 def setUp(self):
  self.db=sqlite3.connect(":memory:"); init_db(self.db)
 def test_start_stop_and_total(self):
  start_session(self.db,"docs","2026-01-01T10:00:00+00:00")
  seconds=stop_session(self.db,"2026-01-01T11:30:00+00:00")
  self.assertEqual(seconds,5400)
  self.assertEqual(totals(self.db)["docs"],5400)
 def test_rejects_second_active_session(self):
  start_session(self.db,"one","2026-01-01T10:00:00+00:00")
  with self.assertRaises(ValueError): start_session(self.db,"two","2026-01-01T10:01:00+00:00")
 def test_rejects_stop_without_start(self):
  with self.assertRaises(ValueError): stop_session(self.db)
if __name__=="__main__": unittest.main()
