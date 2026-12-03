import unittest
import json
from pathlib import Path
from src.detect import detect

DATA = json.loads((Path(__file__).parents[1]/'examples/cloudtrail.json').read_text())['Records']
class TestDetection(unittest.TestCase):
    def test_three_findings(self):
        self.assertEqual(len(detect(DATA)), 3)
    def test_order_independent(self):
        self.assertEqual(detect(DATA), detect(list(reversed(DATA))))
    def test_duplicate_ignored(self):
        self.assertEqual(detect(DATA), detect(DATA + DATA))
    def test_two_failures(self):
        self.assertEqual(detect(DATA[:2]), [])
    def test_failed_stop_logging(self):
        self.assertEqual(detect([dict(DATA[4], errorCode='AccessDenied')]), [])
    def test_root_with_mfa(self):
        self.assertEqual(detect([dict(DATA[5], additionalEventData={'MFAUsed':'Yes'})]), [])
    def test_empty(self):
        self.assertEqual(detect([]), [])
    def test_window(self):
        self.assertEqual(detect([DATA[0], DATA[1], dict(DATA[2],eventTime='2026-11-30T10:20:00Z')]), [])
