"""Unit tests for the SAHU Smart Services Python backend."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

SAHU_DIR = Path(__file__).resolve().parent.parent
if str(SAHU_DIR) not in sys.path:
    sys.path.insert(0, str(SAHU_DIR))

import backend  # noqa: E402


class TestSahuBackend(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.csv_path = Path(self._tmp.name) / "bookings.csv"

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_services_catalog_preserved(self) -> None:
        self.assertEqual(len(backend.services), 5)
        self.assertEqual(backend.services[1], {"name": "Home Cleaning", "price": 2000})
        self.assertEqual(backend.services[2], {"name": "Plumbing", "price": 1500})
        self.assertEqual(backend.services[3], {"name": "Electrician", "price": 1800})
        self.assertEqual(backend.services[4], {"name": "AC Repair", "price": 2500})
        self.assertEqual(backend.services[5], {"name": "Painting", "price": 3000})

    def test_validate_customer_details(self) -> None:
        ok, name, area, err = backend.validate_customer_details("  Samiya ", " Karachi ")
        self.assertTrue(ok)
        self.assertEqual(name, "Samiya")
        self.assertEqual(area, "Karachi")
        self.assertEqual(err, "")

        ok_empty_name, _, _, err_name = backend.validate_customer_details("   ", "Karachi")
        self.assertFalse(ok_empty_name)
        self.assertIn("Name cannot be empty", err_name)

        ok_empty_area, _, _, err_area = backend.validate_customer_details("Samiya", "")
        self.assertFalse(ok_empty_area)
        self.assertIn("Area cannot be empty", err_area)

    def test_calculate_price_uses_additional_fee_200(self) -> None:
        info = backend.calculate_price(2)
        self.assertEqual(info["service"], "Plumbing")
        self.assertEqual(info["base_price"], 1500)
        self.assertEqual(info["additional_fee"], 200)
        self.assertEqual(info["total_price"], 1700)

        with self.assertRaises(ValueError):
            backend.calculate_price(99)

    def test_save_load_statistics_and_cancel_flow(self) -> None:
        r1 = backend.build_booking_record("Samiya", "Karachi", 2)
        r2 = backend.build_booking_record("Ali", "Lahore", 4)
        r3 = backend.build_booking_record("Zara", "Islamabad", 2)

        self.assertTrue(backend.save_booking(r1, csv_path=self.csv_path))
        self.assertTrue(backend.save_booking(r2, csv_path=self.csv_path))
        self.assertTrue(backend.save_booking(r3, csv_path=self.csv_path))

        loaded = backend.load_bookings(csv_path=self.csv_path)
        self.assertEqual(len(loaded), 3)
        self.assertEqual(loaded[0]["total_price"], 1700)

        stats = backend.booking_statistics(csv_path=self.csv_path)
        self.assertEqual(stats["total_bookings"], 3)
        self.assertEqual(stats["total_revenue"], 1700 + 2700 + 1700)
        self.assertEqual(stats["popular_service"], "Plumbing")
        self.assertEqual(stats["service_counts"]["Plumbing"], 2)

        ok_cancel, cancelled = backend.cancel_booking(2, csv_path=self.csv_path)
        self.assertTrue(ok_cancel)
        self.assertIsInstance(cancelled, dict)
        self.assertEqual(cancelled["customer_name"], "Ali")

        remaining = backend.load_bookings(csv_path=self.csv_path)
        self.assertEqual(len(remaining), 2)

        ok_bad, err_bad = backend.cancel_booking(99, csv_path=self.csv_path)
        self.assertFalse(ok_bad)
        self.assertEqual(err_bad, "Invalid booking number!")


if __name__ == "__main__":
    unittest.main()
