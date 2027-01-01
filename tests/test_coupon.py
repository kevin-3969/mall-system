import os
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import coupon
from coupon import (
    Coupon,
    apply_coupons,
    apply_discount,
    apply_full_reduction,
    check_api_key,
)


class TestCoupon(unittest.TestCase):
    def test_full_reduction_below_threshold(self):
        c = Coupon("满100减20", "full_reduction", threshold=100, reduction=20)
        self.assertEqual(apply_full_reduction(99.99, c), 99.99)

    def test_full_reduction_at_threshold(self):
        c = Coupon("满100减20", "full_reduction", threshold=100, reduction=20)
        self.assertEqual(apply_full_reduction(100, c), 80.0)

    def test_full_reduction_above_threshold(self):
        c = Coupon("满100减20", "full_reduction", threshold=100, reduction=20)
        self.assertEqual(apply_full_reduction(150, c), 130.0)

    def test_discount(self):
        c = Coupon("8折券", "discount", rate=0.8)
        self.assertEqual(apply_discount(100, c), 80.0)

    def test_discount_minimum_guard(self):
        c = Coupon("1折券", "discount", rate=0.1)
        self.assertEqual(apply_discount(0.0, c), 0.01)

    def test_apply_coupons_full_reduction_then_discount(self):
        full = Coupon("满100减20", "full_reduction", threshold=100, reduction=20)
        discount = Coupon("8折券", "discount", rate=0.8)
        self.assertEqual(apply_coupons(100, [full, discount]), 64.0)

    def test_apply_coupons_rejects_duplicate_kind(self):
        c1 = Coupon("满100减20", "full_reduction", threshold=100, reduction=20)
        c2 = Coupon("满200减50", "full_reduction", threshold=200, reduction=50)
        with self.assertRaises(ValueError):
            apply_coupons(300, [c1, c2])

    def test_apply_coupons_rejects_unknown_kind(self):
        c = Coupon("未知券", "unknown")
        with self.assertRaises(ValueError):
            apply_coupons(100, [c])

    def test_check_api_key_reads_module_key(self):
        with patch.object(coupon, "API_KEY", "test-key"):
            self.assertTrue(check_api_key("test-key"))
            self.assertFalse(check_api_key("wrong-key"))
        with patch.object(coupon, "API_KEY", ""):
            self.assertFalse(check_api_key(""))


if __name__ == "__main__":
    unittest.main()
