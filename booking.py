"""Service booking form, interactive Smart Price Calculator, and confirmation screen."""

from __future__ import annotations

import html as html_lib
import streamlit as st

from backend import (
    SERVICE_METADATA,
    build_booking_record,
    calculate_price,
    save_booking,
    services,
    validate_customer_details,
)
from components.mascot import render_sahu_mascot

_CALC_HTML = """
<div class="calc-shell">
  <div class="calc-badge">SMART PRICE CALCULATOR</div>
  <div id="calc-svc" class="calc-svc">Home Cleaning</div>
  <div class="calc-row">
    <span>Base Service Price</span>
    <span id="calc-base" class="calc-num">Rs. 2000</span>
  </div>
  <div class="calc-row">
    <span>Additional Smart Fee</span>
    <span id="calc-fee" class="calc-num">Rs. 200</span>
  </div>
  <div class="calc-total">
    <span>Total Payable</span>
    <span id="calc-total" class="calc-total-num">Rs. 2200</span>
  </div>
</div>
"""

_CALC_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@600;700&family=Nunito:wght@600;700;800&display=swap');
.calc-shell {
  font-family: 'Nunito', sans-serif;
  background: linear-gradient(145deg, #312e81 0%, #5b21b6 52%, #0891b2 100%);
  color: #ffffff;
  border-radius: 26px;
  padding: 1.35rem 1.45rem;
  border: 2px solid rgba(255, 255, 255, 0.34);
  box-shadow: 0 18px 34px rgba(49, 46, 129, 0.28), 0 7px 0 rgba(49, 46, 129, 0.4);
}
.calc-badge {
  display: inline-block;
  font-size: 0.74rem;
  font-weight: 800;
  letter-spacing: 0.08em;
  background: rgba(255, 255, 255, 0.18);
  border: 1px solid rgba(255, 255, 255, 0.4);
  padding: 0.22rem 0.7rem;
  border-radius: 999px;
  margin-bottom: 0.55rem;
}
.calc-svc {
  font-family: 'Fredoka', sans-serif;
  font-size: 1.48rem;
  font-weight: 700;
  color: #fef08a;
  margin-bottom: 0.7rem;
}
.calc-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.52rem 0;
  border-bottom: 1px dashed rgba(255, 255, 255, 0.26);
  font-size: 0.96rem;
  font-weight: 700;
}
.calc-num {
  font-family: 'Fredoka', sans-serif;
  font-size: 1.08rem;
  color: #a5f3fc;
}
.calc-total {
  margin-top: 0.85rem;
  background: rgba(255, 255, 255, 0.16);
  border: 1.5px solid rgba(255, 255, 255, 0.34);
  border-radius: 18px;
  padding: 0.78rem 1rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-family: 'Fredoka', sans-serif;
  font-size: 1.15rem;
}
.calc-total-num {
  font-size: 1.48rem;
  color: #fde047;
  text-shadow: 0 2px 10px rgba(253, 224, 71, 0.45);
}
"""

_CALC_JS = """
export default function (component) {
  const { data, parentElement } = component;
  if (!data) return;

  const svcEl = parentElement.querySelector("#calc-svc");
  const baseEl = parentElement.querySelector("#calc-base");
  const feeEl = parentElement.querySelector("#calc-fee");
  const totalEl = parentElement.querySelector("#calc-total");

  if (svcEl) svcEl.textContent = data.service || "";

  function animateValue(el, target) {
    if (!el) return;
    const end = Number(target) || 0;
    const start = Math.max(0, Math.round(end * 0.65));
    const duration = 320;
    const startTime = performance.now();
    function frame(now) {
      const t = Math.min(1, (now - startTime) / duration);
      const eased = 1 - Math.pow(1 - t, 3);
      const val = Math.round(start + (end - start) * eased);
      el.textContent = "Rs. " + val;
      if (t < 1) requestAnimationFrame(frame);
    }
    requestAnimationFrame(frame);
  }

  animateValue(baseEl, data.base_price);
  animateValue(feeEl, data.additional_fee);
  animateValue(totalEl, data.total_price);
}
"""

_PRICE_CALC_COMPONENT = st.components.v2.component(
    "sahu_smart_price_calculator",
    html=_CALC_HTML,
    css=_CALC_CSS,
    js=_CALC_JS,
)


def _render_confirmation_screen(booking: dict, on_navigate) -> None:
    """Render the animated celebration screen after a verified CSV save."""
    st.balloons()
    c_name = html_lib.escape(str(booking["customer_name"]))
    c_area = html_lib.escape(str(booking["customer_area"]))
    svc = html_lib.escape(str(booking["service"]))
    base_p = int(booking["base_price"])
    add_fee = int(booking["additional_fee"])
    total_p = int(booking["total_price"])

    with st.container(border=True):
        col_msg, col_bot = st.columns([1.4, 1.0], vertical_alignment="center")
        with col_msg:
            st.badge("Booking Confirmed & Saved", icon=":material/check_circle:", color="green")
            st.header("Woohoo! Your SAHU service is booked!")
            st.html(
                f"""
                <div class="sahu-card" style="background:linear-gradient(135deg,#ECFDF5,#EEF2FF);border-color:#6EE7B7;">
                  <div style="font-family:'Fredoka',sans-serif;font-size:1.15rem;color:#065F46;margin-bottom:0.5rem;">
                    Booking Receipt
                  </div>
                  <div style="display:grid;grid-template-columns:1fr 1fr;gap:0.5rem;font-size:0.95rem;color:#1E1B4B;">
                    <div><strong>Customer:</strong> {c_name}</div>
                    <div><strong>Area:</strong> {c_area}</div>
                    <div><strong>Service:</strong> {svc}</div>
                    <div><strong>Base Price:</strong> Rs. {base_p}</div>
                    <div><strong>Additional Fee:</strong> Rs. {add_fee}</div>
                    <div><strong>Total Price:</strong> <span style="color:#6D28D9;font-weight:800;">Rs. {total_p}</span></div>
                  </div>
                </div>
                """
            )
            with st.container(horizontal=True):
                if st.button(
                    "View booking history",
                    key="confirm_go_history",
                    type="primary",
                    icon=":material/receipt_long:",
                ):
                    st.session_state["last_confirmed_booking"] = None
                    on_navigate("history")
                if st.button(
                    "Book another service",
                    key="confirm_book_another",
                    type="secondary",
                    icon=":material/add_circle:",
                ):
                    st.session_state["last_confirmed_booking"] = None
                    st.rerun()
        with col_bot:
            render_sahu_mascot(
                mood="celebrate",
                speech=f"Awesome, {booking['customer_name']}! Saved to SAHU records!",
                width=190,
            )


def render_booking_page(on_navigate) -> None:
    """Render the interactive Booking & Smart Price Calculator page."""
    confirmed = st.session_state.get("last_confirmed_booking")
    if confirmed:
        _render_confirmation_screen(confirmed, on_navigate)
        return

    default_id = st.session_state.get("selected_service_id", 1)
    if default_id not in services:
        default_id = 1

    st.subheader("Book a smart service", anchor=False)
    st.caption(
        "Enter your details, pick a service, and review your live Smart Price Calculator before confirming."
    )

    left_col, right_col = st.columns([1.25, 1.0], gap="large")

    with left_col:
        with st.container(border=True):
            service_ids = list(services.keys())
            selected_id = st.selectbox(
                "Choose your service",
                options=service_ids,
                index=service_ids.index(default_id),
                format_func=lambda sid: f"{sid}. {services[sid]['name']} — Rs. {services[sid]['price']}",
                key="booking_service_select",
            )
            st.session_state["selected_service_id"] = selected_id

            meta = SERVICE_METADATA[selected_id]
            st.caption(f"{meta['category']} • {meta['tagline']} (Est. {meta['duration']})")

            with st.form("sahu_booking_form", clear_on_submit=False):
                customer_name = st.text_input(
                    "Customer name",
                    placeholder="e.g., Samiya",
                    key="booking_customer_name",
                    icon=":material/person:",
                )
                customer_area = st.text_input(
                    "Service area / neighborhood",
                    placeholder="e.g., Karachi",
                    key="booking_customer_area",
                    icon=":material/location_on:",
                )
                submitted = st.form_submit_button(
                    "Confirm booking",
                    type="primary",
                    width="stretch",
                    icon=":material/check_circle:",
                )

            if submitted:
                is_valid, clean_name, clean_area, err_msg = validate_customer_details(
                    customer_name, customer_area
                )
                if not is_valid:
                    st.error(err_msg, icon=":material/error:")
                else:
                    record = build_booking_record(clean_name, clean_area, selected_id)
                    if save_booking(record):
                        st.session_state["last_confirmed_booking"] = record
                        st.rerun()
                    else:
                        st.error(
                            "Could not save your booking to CSV storage. Please check file permissions and try again.",
                            icon=":material/error:",
                        )

    with right_col:
        price_info = calculate_price(selected_id)
        _PRICE_CALC_COMPONENT(
            key="sahu_calc_widget",
            data=price_info,
        )
        st.space("small")
        render_sahu_mascot(
            mood="think",
            speech=f"{price_info['service']} is Rs. {price_info['base_price']} + Rs. {price_info['additional_fee']} = Rs. {price_info['total_price']}!",
            width=155,
        )
