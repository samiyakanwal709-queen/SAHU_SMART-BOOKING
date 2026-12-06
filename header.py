"""Shared brand header and footer for SAHU – Smart Services."""

from __future__ import annotations

import base64
import html as html_lib
from pathlib import Path
import streamlit as st

from backend import load_bookings

SAHU_ROOT = Path(__file__).resolve().parent.parent
STYLE_PATH = SAHU_ROOT / "styles" / "style.css"
LOGO_SVG_PATH = SAHU_ROOT / "assets" / "icons" / "sahu_logo.svg"


@st.cache_data(show_spinner=False)
def _load_logo_data_uri(path_str: str) -> str:
    path = Path(path_str)
    if not path.exists():
        return ""
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/svg+xml;base64,{encoded}"


def inject_global_styles() -> None:
    """Load and inject the SAHU 3D cartoon CSS theme cleanly via st.html(Path)."""
    if STYLE_PATH.exists():
        st.html(STYLE_PATH)


def render_header(page_subtitle: str = "Your Smart World of Everyday Services") -> None:
    """Render the colorful animated SAHU brand header banner."""
    inject_global_styles()
    bookings = load_bookings()
    booking_count = len(bookings)
    logo_uri = _load_logo_data_uri(str(LOGO_SVG_PATH))
    safe_sub = html_lib.escape(page_subtitle)

    logo_img = (
        f'<img src="{logo_uri}" alt="SAHU logo" width="44" height="44" '
        'style="border-radius:12px;display:block;" />'
        if logo_uri
        else "SAHU"
    )

    st.html(
        f"""
        <div class="sahu-header-banner sahu-page-enter">
          <div class="sahu-brand-lockup">
            <div class="sahu-logo-pill">
              {logo_img}
            </div>
            <div>
              <div class="sahu-brand-title">SAHU – Smart Services</div>
              <div class="sahu-brand-sub">{safe_sub}</div>
            </div>
          </div>
          <div class="sahu-header-chips">
            <span class="sahu-chip">5 Smart Services</span>
            <span class="sahu-chip">Saved Bookings: {booking_count}</span>
            <span class="sahu-chip">Flat Service Fee: Rs. 200</span>
          </div>
        </div>
        """
    )


def render_footer() -> None:
    """Render the colorful SAHU cartoon universe footer."""
    st.html(
        """
        <div class="sahu-footer">
          <div style="font-family:'Fredoka',sans-serif;font-size:1.15rem;font-weight:700;margin-bottom:0.25rem;">
            SAHU – Smart Services, Simplified!
          </div>
          <div style="font-size:0.88rem;opacity:0.88;">
            Home Cleaning • Plumbing • Electrician • AC Repair • Painting &nbsp;|&nbsp; Powered by Python &amp; Streamlit
          </div>
        </div>
        """
    )
