import unittest
from vision_processing import Target, find_best_target

class TestVisionProcessing(unittest.TestCase):
    def test_no_targets(self):
        self.assertEqual(find_best_target([]), 0.0)
        self.assertEqual(find_best_target(None), 0.0)

    def test_single_valid_target(self):
        targets = [Target(yaw=5.0, pitch=0.0, area=10.0, confidence=0.9)]
        self.assertEqual(find_best_target(targets), 5.0)

    def test_low_confidence_ignored(self):
        targets = [Target(yaw=10.0, pitch=0.0, area=50.0, confidence=0.5)]
        self.assertEqual(find_best_target(targets), 0.0)

    def test_selects_largest_area(self):
        targets = [
            Target(yaw=2.0, pitch=0.0, area=5.0, confidence=0.9),   # Smallest
            Target(yaw=-8.0, pitch=0.0, area=20.0, confidence=0.9), # Largest
            Target(yaw=5.0, pitch=0.0, area=12.0, confidence=0.9),  # Middle
        ]
        self.assertEqual(find_best_target(targets), -8.0)

    def test_mixed_confidence_and_area(self):
        targets = [
            Target(yaw=15.0, pitch=0.0, area=100.0, confidence=0.4), # Large but low confidence (ignore)
            Target(yaw=-3.0, pitch=0.0, area=10.0, confidence=0.85),  # Best valid target
            Target(yaw=1.0, pitch=0.0, area=5.0, confidence=0.9),     # Valid but smaller
        ]
        self.assertEqual(find_best_target(targets), -3.0)

if __name__ == "__main__":
    unittest.main()
