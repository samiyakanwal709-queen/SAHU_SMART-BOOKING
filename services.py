"""Home and Services discovery page for SAHU – Smart Services."""

from __future__ import annotations

import base64
import html as html_lib
from pathlib import Path
import streamlit as st

from backend import ADDITIONAL_FEE, SERVICE_METADATA, services
from components.mascot import render_sahu_mascot

ASSETS_IMAGES_DIR = Path(__file__).resolve().parent.parent / "assets" / "images"


@st.cache_data(show_spinner=False)
def _load_service_data_uri(asset_name: str) -> str:
    svg_path = ASSETS_IMAGES_DIR / asset_name
    if not svg_path.exists():
        return ""
    encoded = base64.b64encode(svg_path.read_bytes()).decode("ascii")
    return f"data:image/svg+xml;base64,{encoded}"


def render_home_and_services(on_book_service) -> None:
    """Render the animated SAHU Home & Services catalog page."""
    # Hero Welcome Greeting + Mascot
    with st.container(border=True):
        col_intro, col_bot = st.columns([1.65, 1.0], vertical_alignment="center")
        with col_intro:
            st.badge("Smart Everyday Home Care", icon=":material/auto_awesome:", color="violet")
            st.header("Welcome to SAHU Smart City!")
            st.markdown(
                "Pick from **5 trusted home services** with transparent upfront pricing "
                f"(base price + flat **Rs. {ADDITIONAL_FEE}** smart dispatch fee) and instant CSV booking tracking."
            )
            with st.container(horizontal=True):
                if st.button(
                    "Jump to Smart Calculator",
                    key="home_quick_book_btn",
                    type="primary",
                    icon=":material/calculate:",
                ):
                    on_book_service(1)
        with col_bot:
            render_sahu_mascot(
                mood="wave",
                speech="Pick any service below and I'll calculate your exact price!",
                width=165,
                key="home_mascot",
            )

    st.space("small")

    # Search & Category Filter Bar
    st.subheader("Find your service", anchor=False)
    categories = ["All", "Home Care", "Repairs", "Electrical", "Cooling", "Makeover"]

    query = st.text_input(
        "Search services",
        placeholder="Search e.g. Plumbing, AC, Cleaning...",
        key="home_service_search",
        icon=":material/search:",
    )
    selected_cat = st.pills(
        "Category",
        options=categories,
        default="All",
        key="home_category_filter",
    )

    active_cat = selected_cat or "All"
    clean_query = (query or "").strip().lower()

    matching_ids: list[int] = []
    for svc_id, svc_data in services.items():
        meta = SERVICE_METADATA[svc_id]
        name_match = clean_query in svc_data["name"].lower() or clean_query in meta["description"].lower()
        cat_match = active_cat == "All" or meta["category"] == active_cat
        if name_match and cat_match:
            matching_ids.append(svc_id)

    st.space("small")
    st.subheader("Popular services", anchor=False)

    if not matching_ids:
        st.info(
            "No services matched your filter. Clear your search or choose 'All' to view all 5 SAHU services.",
            icon=":material/search_off:",
        )
    else:
        grid = st.grid(3, gap="medium")
        for svc_id in matching_ids:
            svc_data = services[svc_id]
            meta = SERVICE_METADATA[svc_id]
            img_uri = _load_service_data_uri(meta["asset"])
            svc_name = html_lib.escape(str(svc_data["name"]))
            svc_desc = html_lib.escape(meta["description"])
            svc_badge = html_lib.escape(meta["badge"])
            svc_cat = html_lib.escape(meta["category"])
            svc_dur = html_lib.escape(meta["duration"])
            base_price = int(svc_data["price"])
            img_tag = (
                f'<img src="{img_uri}" alt="{svc_name} illustration" '
                'width="84" height="74" style="border-radius:16px;display:block;" />'
                if img_uri
                else ""
            )

            with grid.cell():
                st.html(
                    f"""
                    <div class="sahu-card">
                      <div class="sahu-service-hero" style="background:{meta['gradient']};">
                        <div>
                          <span class="sahu-service-badge">{svc_badge} &bull; {svc_cat}</span>
                          <div style="font-family:'Fredoka',sans-serif;font-size:1.28rem;font-weight:700;margin-top:0.35rem;">
                            {svc_name}
                          </div>
                          <div style="font-size:0.82rem;opacity:0.92;font-weight:700;">
                            Est. {svc_dur}
                          </div>
                        </div>
                        <div style="flex-shrink:0;">{img_tag}</div>
                      </div>
                      <p style="font-size:0.93rem;color:#312E81;margin:0 0 0.85rem 0;min-height:3.6rem;">
                        {svc_desc}
                      </p>
                      <div style="display:flex;align-items:center;justify-content:space-between;gap:0.5rem;">
                        <span class="sahu-price-pill">From Rs. {base_price}</span>
                        <span style="font-size:0.8rem;font-weight:700;color:#6D28D9;">+ Rs. {ADDITIONAL_FEE} fee</span>
                      </div>
                    </div>
                    """
                )
                if st.button(
                    f"Book {svc_data['name']}",
                    key=f"book_card_btn_{svc_id}",
                    type="primary",
                    width="stretch",
                    icon=f":material/{meta['icon']}:",
                ):
                    on_book_service(svc_id)

    st.space("medium")

    # Service Guarantees & Transparent Offers
    st.subheader("SAHU smart promises", anchor=False)
    offer_col1, offer_col2, offer_col3 = st.columns(3, gap="medium")
    with offer_col1:
        st.html(
            f"""
            <div class="sahu-offer-card" style="background:linear-gradient(135deg,#7C3AED,#EC4899);">
              <div style="font-family:'Fredoka',sans-serif;font-size:1.1rem;font-weight:700;">
                Flat Rs. {ADDITIONAL_FEE} Smart Fee
              </div>
              <div style="font-size:0.88rem;opacity:0.94;margin-top:0.25rem;">
                One fixed service fee across every area — zero surprise charges at checkout.
              </div>
            </div>
            """
        )
    with offer_col2:
        st.html(
            """
            <div class="sahu-offer-card" style="background:linear-gradient(135deg,#06B6D4,#3B82F6);">
              <div style="font-family:'Fredoka',sans-serif;font-size:1.1rem;font-weight:700;">
                Instant Smart Calculator
              </div>
              <div style="font-size:0.88rem;opacity:0.94;margin-top:0.25rem;">
                Preview your exact base price, additional fee, and total before confirming.
              </div>
            </div>
            """
        )
    with offer_col3:
        st.html(
            """
            <div class="sahu-offer-card" style="background:linear-gradient(135deg,#F97316,#EAB308);">
              <div style="font-family:'Fredoka',sans-serif;font-size:1.1rem;font-weight:700;">
                Hassle-Free Cancellation
              </div>
              <div style="font-size:0.88rem;opacity:0.94;margin-top:0.25rem;">
                Plans changed? Review your booking history and cancel safely with one click.
              </div>
            </div>
            """
        )

    st.space("medium")

    # How SAHU Works
    st.subheader("How SAHU works", anchor=False)
    s1, s2, s3 = st.columns(3, gap="medium")
    steps_info = [
        ("1", "Pick a service", "Browse Home Cleaning, Plumbing, Electrician, AC Repair, or Painting."),
        ("2", "Check your smart price", "See exact base price + Rs. 200 fee in the live Smart Price Calculator."),
        ("3", "Confirm & track", "Save directly to your CSV booking ledger and inspect analytics anytime."),
    ]
    for col, (num, title, desc) in zip((s1, s2, s3), steps_info):
        with col:
            st.html(
                f"""
                <div class="sahu-step-card">
                  <div class="sahu-step-num">{num}</div>
                  <div style="font-family:'Fredoka',sans-serif;font-size:1.08rem;font-weight:700;color:#1E1B4B;">
                    {title}
                  </div>
                  <div style="font-size:0.88rem;color:#4C1D95;margin-top:0.3rem;">
                    {desc}
                  </div>
                </div>
                """
            )
