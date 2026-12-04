import unittest
from normalize import normalize, process

BASE = {'eventID': 'demo-001', 'eventTime': '2026-12-04T12:00:00Z',
        'eventSource': 'signin.amazonaws.com', 'eventName': 'ConsoleLogin',
        'responseElements': {'ConsoleLogin': 'Success'}}


class NormalizationTests(unittest.TestCase):
    def test_success(self):
        self.assertEqual(normalize(BASE)['outcome'], 'success')

    def test_failure(self):
        self.assertEqual(normalize(dict(BASE, responseElements={'ConsoleLogin': 'Failure'}))['outcome'], 'failure')

    def test_error(self):
        self.assertEqual(normalize(dict(BASE, errorCode='AccessDenied'))['outcome'], 'failure')

    def test_unknown(self):
        self.assertEqual(normalize(dict(BASE, eventName='ListBuckets'))['outcome'], 'unknown')

    def test_timezone(self):
        self.assertEqual(normalize(dict(BASE, eventTime='2026-12-04T07:00:00-05:00'))['timestamp'], BASE['eventTime'])

    def test_malformed(self):
        result = process([{}, dict(BASE, eventTime='bad'), None])
        self.assertEqual(len(result['quarantine']), 3)

    def test_duplicates(self):
        self.assertEqual(process([BASE, BASE])['duplicates'], 1)

    def test_conflict(self):
        self.assertEqual(process([BASE, dict(BASE, errorCode='AccessDenied')])['quarantine'][0]['reason'], 'event_id_conflict')

    def test_allowlist(self):
        row = normalize(dict(BASE, requestParameters={'demo': 'not-exported'}))
        self.assertNotIn('requestParameters', row)
        self.assertEqual(len(row), 6)


if __name__ == '__main__':
    unittest.main()
