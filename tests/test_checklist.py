import json
import pathlib
import unittest
from datetime import date, datetime, timezone

import ndpa_checklist as mod


class TestNdpaChecklist(unittest.TestCase):
    def test_datasets_load_and_have_no_em_dashes(self):
        data = mod.load_checklist()
        ref = mod.load_reference()
        self.assertGreaterEqual(len(data["domains"]), 10)
        self.assertEqual(len(ref["lawfulBasesSection25"]), 6)
        self.assertEqual(len(ref["dataSubjectRightsPartIV"]), 8)
        raw = json.dumps(data) + json.dumps(ref)
        self.assertNotIn("\u2014", raw)
        self.assertNotIn("\u2013", raw)

    def test_breach_deadline_72h_wat(self):
        # 2026-12-06 09:30 WAT = 2026-12-06 08:30 UTC; +72h = 2026-12-09 09:30 WAT
        now = datetime(2026, 12, 7, 8, 30, tzinfo=timezone.utc)
        res = mod.calculate_breach_deadline("2026-12-06", "09:30", now_utc=now)
        self.assertEqual(res["deadlineWat"], "Wed, 09 Dec 2026 at 09:30 WAT")
        self.assertEqual(res["hoursRemaining"], 48.0)
        self.assertFalse(res["isElapsed"])

    def test_car_deadline_pre_and_post_ndpa(self):
        pre = mod.evaluate_car_deadline("2020-05-01", "UHL", as_of=date(2026, 12, 6))
        self.assertTrue(pre["requiresCarFiling"])
        self.assertEqual(pre["nextCarDeadline"], "2027-03-31")
        post = mod.evaluate_car_deadline("2026-01-15", "EHL", as_of=date(2026, 12, 6))
        self.assertEqual(post["nextCarDeadline"], "2027-04-15")
        ohl = mod.evaluate_car_deadline("2020-05-01", "OHL", as_of=date(2026, 12, 6))
        self.assertFalse(ohl["requiresCarFiling"])


if __name__ == "__main__":
    unittest.main()
