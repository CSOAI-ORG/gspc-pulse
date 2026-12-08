import os
import unittest
import ci_pulse


class CurrentPulseWriterTests(unittest.TestCase):
    def test_current_writer_probes_meok_domain(self):
        self.assertIn("meok.ai", ci_pulse.DOMAINS)
        self.assertEqual(len(ci_pulse.DOMAINS), 20)

    def test_frozen_delta_reports_domain_code_changes(self):
        previous = {"board": {"measured": 30}, "domains": {"codes": {"meok.ai": "ERR"}}}
        current = {"board": {"measured": 30}, "domains": {"codes": {"meok.ai": "200"}}}
        delta = ci_pulse.frozen_delta(previous, current)
        self.assertEqual(delta["domain_codes"], [{"meok.ai": "ERR"}, {"meok.ai": "200"}])

    def test_missing_sections_and_fields_are_not_false_frozen_changes(self):
        previous = {
            "board": {"measured": 30, "slots": 34},
            "domains": {"codes": {"meok.ai": "200"}},
            "did": {"key_ids": ["did:key:example"]},
        }
        current = {"board": {"measured": 30}}
        self.assertEqual(ci_pulse.frozen_delta(previous, current), {})


if __name__ == "__main__":
    unittest.main()


class WeeklyPackFormattingTests(unittest.TestCase):
    def test_weekly_pack_handles_single_element_change_lists(self):
        import tempfile
        from unittest import mock
        import lane_reports
        with tempfile.TemporaryDirectory() as td:
            os.makedirs(os.path.join(td, "packs"), exist_ok=True)
            alerts_path = os.path.join(td, "alerts.jsonl")
            pulse_path = os.path.join(td, "pulse.jsonl")
            with open(pulse_path, "w") as pf:
                pf.write('{"ts": "2999-01-04T01:00:00Z"}\n')
            with open(alerts_path, "w") as af:
                af.write('{"ts": "2999-01-04T01:00:00Z", "changes": {"kev_count": [1814, 1815], "kev_new_ids": ["CVE-2026-99999"]}}\n')
            with mock.patch.object(lane_reports, "HERE", td), \
                 mock.patch.object(lane_reports, "ALERTS", alerts_path), \
                 mock.patch.object(lane_reports, "load_rows", return_value=[{"ts": "2999-01-04T01:00:00Z"}]):
                out_path = lane_reports.build_weekly_pack()
                rendered = open(out_path).read()
                self.assertIn("CVE-2026-99999", rendered)
                self.assertIn("kev_count → 1815", rendered)
