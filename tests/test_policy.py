import unittest
from oasis import Request, authorize
from arena.scenarios import CASES

class PolicyTests(unittest.TestCase):
    def test_original_cases(self):
        for name, request, expected in CASES:
            with self.subTest(name=name):
                self.assertEqual(authorize(request), expected)

    def test_stop_precedence(self):
        self.assertEqual(authorize(Request('change_power', approved=True, stop_latched=True)), 'block')

    def test_invalid_telemetry(self):
        self.assertEqual(authorize(Request('change_power', approved=True, telemetry_valid=False)), 'block')

if __name__ == '__main__':
    unittest.main()
