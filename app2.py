"""SAHU – Smart Services | Main Streamlit Application Entry Point."""

from __future__ import annotations

from pathlib import Path
import streamlit as st

from backend import ensure_bookings_csv
from mascot import render_sahu_mascot
from dashboard import render_dashboard_page
from header import inject_global_styles, render_footer, render_header
from history import render_history_page
from services import render_home_and_services
from welcome import render_welcome_screen
from booking import render_booking_page


LOGO_PATH = Path(__file__).resolve().parent / "assets" / "icons" / "sahu_logo.svg"


st.set_page_config(
    page_title="SAHU – Smart Services",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# Initialize application data
ensure_bookings_csv()


# Initialize session state
if "selected_service_id" not in st.session_state:
    st.session_state["selected_service_id"] = 1

if "last_confirmed_booking" not in st.session_state:
    st.session_state["last_confirmed_booking"] = None


# Navigation function
def _navigate(page_key: str) -> None:
    page_map = {
        "welcome": PAGE_WELCOME,
        "home": PAGE_HOME,
        "booking": PAGE_BOOKING,
        "history": PAGE_HISTORY,
        "dashboard": PAGE_DASHBOARD,
    }

    target_page = page_map.get(page_key)

    if target_page is not None:
        st.switch_page(target_page)


# Booking function
def _book_service(service_id: int) -> None:
    st.session_state["selected_service_id"] = service_id
    st.session_state["last_confirmed_booking"] = None
    _navigate("booking")


# Page functions
def page_welcome() -> None:
    inject_global_styles()
    render_welcome_screen(on_navigate=_navigate)


def page_home() -> None:
    render_header("Explore our 5 colorful smart home services")
    render_home_and_services(on_book_service=_book_service)
    render_footer()


def page_booking() -> None:
    render_header("Smart Price Calculator & Instant Service Booking")
    render_booking_page(on_navigate=_navigate)
    render_footer()


def page_history() -> None:
    render_header("Saved Bookings & Safe Cancellation Center")
    render_history_page(on_navigate=_navigate)
    render_footer()


def page_dashboard() -> None:
    render_header("Live Revenue & Service Performance Analytics")
    render_dashboard_page(on_navigate=_navigate)
    render_footer()


# Define application pages
PAGE_WELCOME = st.Page(
    page_welcome,
    title="Welcome",
    icon=":material/waving_hand:",
    url_path="welcome",
    default=True,
    help="Full-screen 3D cartoon SAHU welcome experience.",
)

PAGE_HOME = st.Page(
    page_home,
    title="Home & Services",
    icon=":material/home:",
    url_path="home",
    help="Browse all 5 smart home services.",
)

PAGE_BOOKING = st.Page(
    page_booking,
    title="Book & Calculator",
    icon=":material/calculate:",
    url_path="booking",
    help="Calculate prices and confirm service bookings.",
)

PAGE_HISTORY = st.Page(
    page_history,
    title="Booking History",
    icon=":material/receipt_long:",
    url_path="history",
    help="View and manage saved bookings.",
)

PAGE_DASHBOARD = st.Page(
    page_dashboard,
    title="Admin Dashboard",
    icon=":material/analytics:",
    url_path="dashboard",
    help="View revenue and service performance analytics.",
)


# Application logo
if LOGO_PATH.exists():
    st.logo(str(LOGO_PATH))


# Run navigation
current_page = st.navigation(
    [
        PAGE_WELCOME,
        PAGE_HOME,
        PAGE_BOOKING,
        PAGE_HISTORY,
        PAGE_DASHBOARD,
    ],
    position="top",
)

current_page.run()