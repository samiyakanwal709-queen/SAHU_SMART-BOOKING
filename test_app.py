"""Streamlit AppTest integration tests for SAHU – Smart Services."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path
from streamlit.testing.v1 import AppTest

SAHU_DIR = Path(__file__).resolve().parent.parent
APP_PATH = SAHU_DIR / "app.py"
CSV_PATH = SAHU_DIR / "bookings.csv"


class TestSahuStreamlitApp(unittest.TestCase):
    def setUp(self) -> None:
        self._original_csv = CSV_PATH.read_text(encoding="utf-8") if CSV_PATH.exists() else ""
        if str(SAHU_DIR) not in sys.path:
            sys.path.insert(0, str(SAHU_DIR))

    def tearDown(self) -> None:
        CSV_PATH.write_text(self._original_csv, encoding="utf-8")

    def test_welcome_page_renders_without_exception(self) -> None:
        at = AppTest.from_file(str(APP_PATH), default_timeout=15).run()
        self.assertFalse(at.exception)
        self.assertTrue(len(at.button) >= 2)

    def test_booking_validation_and_creation_flow(self) -> None:
        at = AppTest.from_file(str(APP_PATH), default_timeout=15).run()
        # Navigate from Welcome via fallback "Get started — book a service" button
        at.button(key="welcome_fallback_book").click().run()
        self.assertFalse(at.exception)

        # Submit empty form -> expect validation error
        at.button(key="FormSubmitter:sahu_booking_form-Confirm booking").click().run()
        self.assertFalse(at.exception)
        self.assertTrue(len(at.error) >= 1)

        # Fill valid inputs (stage inside form before clicking submit) and submit
        at.selectbox(key="booking_service_select").select(2).run()
        at.text_input(key="booking_customer_name").input("Test User")
        at.text_input(key="booking_customer_area").input("Gulshan")
        at.form_submit_button[0].click().run()
        self.assertFalse(at.exception)
        self.assertIsNotNone(at.session_state["last_confirmed_booking"])
        self.assertEqual(at.session_state["last_confirmed_booking"]["total_price"], 1700)

        # Navigate to History from confirmation screen
        at.button(key="confirm_go_history").click().run()
        self.assertFalse(at.exception)
        self.assertTrue(any(b.key == "cancel_booking_btn_1" for b in at.button))

        # Open cancellation confirmation dialog and confirm cancel
        at.button(key="cancel_booking_btn_1").click().run()
        self.assertFalse(at.exception)
        at.button(key="dialog_confirm_cancel_yes").click().run()
        self.assertFalse(at.exception)
        self.assertTrue(any(b.key == "history_empty_book_btn" for b in at.button))

        # Test Explore Services -> Home & Services filtering -> Book button
        at_home = AppTest.from_file(str(APP_PATH), default_timeout=15).run()
        at_home.button(key="welcome_fallback_explore").click().run()
        self.assertFalse(at_home.exception)
        at_home.text_input(key="home_service_search").input("AC Repair").run()
        self.assertFalse(at_home.exception)
        self.assertTrue(any(b.key == "book_card_btn_4" for b in at_home.button))
        at_home.button(key="book_card_btn_4").click().run()
        self.assertFalse(at_home.exception)
        self.assertEqual(at_home.session_state["selected_service_id"], 4)


if __name__ == "__main__":
    unittest.main()
