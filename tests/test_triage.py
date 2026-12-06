import unittest
from opensoc.__main__ import analyze


class TriageTests(unittest.TestCase):
    def test_threshold(self):
        line = '{"event":"authentication_failure","source_ip":"192.0.2.10"}'
        self.assertEqual(analyze([line]*5)['alerts'][0]['count'], 5)
        self.assertEqual(analyze([line]*4)['alerts'], [])

    def test_invalid(self):
        self.assertEqual(analyze(['bad', '[]', '{"event":"authentication_failure","source_ip":"bad"}'])['skipped_records'], 3)

    def test_success_ignored(self):
        self.assertEqual(analyze(['{"event":"authentication_success"}'])['failed_authentications'], 0)

    def test_threshold_validation(self):
        with self.assertRaises(ValueError):
            analyze([], 0)

    def test_ipv6_normalization(self):
        a = '{"event":"authentication_failure","source_ip":"2001:db8::1"}'
        b = '{"event":"authentication_failure","source_ip":"2001:0db8:0:0:0:0:0:1"}'
        self.assertEqual(analyze([a,b], 2)['alerts'][0]['count'], 2)
