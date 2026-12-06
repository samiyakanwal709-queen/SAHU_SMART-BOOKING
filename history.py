"""Booking History & Cancellation System for SAHU – Smart Services."""

from __future__ import annotations

import html as html_lib
import pandas as pd
import streamlit as st

from backend import cancel_booking, load_bookings
from components.mascot import render_sahu_mascot


def _clear_pending_cancel() -> None:
    st.session_state.pop("pending_cancel", None)


@st.dialog("Confirm booking cancellation", on_dismiss=_clear_pending_cancel)
def _confirm_cancel_dialog(booking_number: int, record: dict) -> None:
    """Modal confirmation dialog before removing a booking from bookings.csv."""
    st.warning(
        f"You are about to cancel **Booking #{booking_number}** for **{record['customer_name']}**.",
        title="Cancel this booking?",
        icon=":material/warning:",
    )
    st.markdown(
        f"- **Area:** {record['customer_area']}\n"
        f"- **Service:** {record['service']}\n"
        f"- **Total Price:** Rs. {record['total_price']}"
    )

    col_yes, col_no = st.columns(2)
    with col_yes:
        if st.button(
            "Yes, cancel booking",
            key="dialog_confirm_cancel_yes",
            type="primary",
            width="stretch",
            icon=":material/delete:",
        ):
            ok, result = cancel_booking(booking_number)
            _clear_pending_cancel()
            if ok and isinstance(result, dict):
                st.session_state["cancel_flash"] = (
                    "success",
                    f"Booking #{booking_number} for {result['customer_name']} ({result['service']}) was cancelled.",
                )
            else:
                st.session_state["cancel_flash"] = ("error", str(result))
            st.rerun()
    with col_no:
        if st.button(
            "Keep booking",
            key="dialog_confirm_cancel_no",
            type="secondary",
            width="stretch",
        ):
            _clear_pending_cancel()
            st.rerun()


def render_history_page(on_navigate) -> None:
    """Render saved CSV bookings and the confirmation-guarded cancellation UI."""
    flash = st.session_state.pop("cancel_flash", None)
    if flash:
        kind, msg = flash
        if kind == "success":
            st.success(msg, icon=":material/check_circle:")
        else:
            st.error(msg, icon=":material/error:")

    records = load_bookings()

    st.subheader("Booking history & cancellations", anchor=False)
    st.caption("Live records read directly from `bookings.csv`.")

    if not records:
        _clear_pending_cancel()
        with st.container(border=True):
            render_sahu_mascot(
                mood="think",
                speech="No bookings saved yet! Ready to create your first SAHU booking?",
                width=185,
            )
            st.space("small")
            with st.container(horizontal=True, horizontal_alignment="center"):
                if st.button(
                    "Book your first service",
                    key="history_empty_book_btn",
                    type="primary",
                    icon=":material/add_circle:",
                ):
                    on_navigate("booking")
        return

    # Search + Download CSV bar
    top_col1, top_col2 = st.columns([2.2, 1.0], vertical_alignment="bottom")
    with top_col1:
        search_text = st.text_input(
            "Filter bookings",
            placeholder="Filter by customer name, area, or service...",
            key="history_filter_input",
            icon=":material/search:",
        )
    with top_col2:
        csv_bytes = pd.DataFrame(records).to_csv(index=False).encode("utf-8")
        st.download_button(
            "Export CSV",
            data=csv_bytes,
            file_name="sahu_bookings.csv",
            mime="text/csv",
            width="stretch",
            icon=":material/download:",
        )

    needle = (search_text or "").strip().lower()
    indexed_records = [
        (idx, rec)
        for idx, rec in enumerate(records, start=1)
        if not needle
        or needle in rec["customer_name"].lower()
        or needle in rec["customer_area"].lower()
        or needle in rec["service"].lower()
    ]

    if not indexed_records:
        st.info("No saved bookings match your search filter.", icon=":material/filter_alt_off:")
    else:
        st.space("small")
        for booking_number, rec in indexed_records:
            c_name = html_lib.escape(str(rec["customer_name"]))
            c_area = html_lib.escape(str(rec["customer_area"]))
            svc = html_lib.escape(str(rec["service"]))
            base_p = int(rec["base_price"])
            add_fee = int(rec["additional_fee"])
            total_p = int(rec["total_price"])

            card_col, btn_col = st.columns([3.4, 1.0], vertical_alignment="center")
            with card_col:
                st.html(
                    f"""
                    <div class="sahu-history-card">
                      <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:0.5rem;">
                        <div style="font-family:'Fredoka',sans-serif;font-size:1.12rem;color:#4C1D95;">
                          Booking #{booking_number} &bull; {c_name}
                        </div>
                        <span class="sahu-price-pill">Rs. {total_p}</span>
                      </div>
                      <div style="margin-top:0.45rem;font-size:0.92rem;color:#312E81;display:flex;flex-wrap:wrap;gap:1rem;">
                        <span><strong>Area:</strong> {c_area}</span>
                        <span><strong>Service:</strong> {svc}</span>
                        <span><strong>Breakdown:</strong> Rs. {base_p} + Rs. {add_fee} fee</span>
                      </div>
                    </div>
                    """
                )
            with btn_col:
                if st.button(
                    "Cancel booking",
                    key=f"cancel_booking_btn_{booking_number}",
                    type="secondary",
                    width="stretch",
                    icon=":material/cancel:",
                ):
                    st.session_state["pending_cancel"] = (booking_number, rec)

    pending = st.session_state.get("pending_cancel")
    if pending:
        _confirm_cancel_dialog(*pending)
