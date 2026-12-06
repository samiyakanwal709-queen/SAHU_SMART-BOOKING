"""Admin Analytics Dashboard for SAHU – Smart Services."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from backend import booking_statistics, load_bookings
from mascot import render_sahu_mascot

CARTOON_PALETTE = ["#7C3AED", "#06B6D4", "#EC4899", "#F97316", "#EAB308"]
from mascot import render_sahu_mascot

def render_dashboard_page(on_navigate) -> None:
    """Render live KPI metrics and Plotly charts from real bookings.csv data."""
    stats = booking_statistics()
    records = load_bookings()

    st.subheader("Admin analytics dashboard", anchor=False)
    st.caption("Real-time metrics and service analytics computed from `bookings.csv`.")

    with st.grid(4):
        st.metric(
            "Total bookings",
            f"{stats['total_bookings']}",
            border=True,
        )
        st.metric(
            "Total revenue",
            f"Rs. {stats['total_revenue']:,}",
            border=True,
        )
        st.metric(
            "Most popular service",
            stats["popular_service"] or "No bookings yet",
            border=True,
        )
        st.metric(
            "Avg. booking value",
            f"Rs. {stats['average_price']:,}",
            border=True,
        )

    st.space("small")

    if not records:
        with st.container(border=True):
            render_sahu_mascot(
                mood="think",
                speech="No booking records in bookings.csv yet — add a booking to light up these charts!",
                width=180,
            )
            st.space("small")
            with st.container(horizontal=True, horizontal_alignment="center"):
                if st.button(
                    "Create first booking",
                    key="dash_empty_book_btn",
                    type="primary",
                    icon=":material/add_circle:",
                ):
                    on_navigate("booking")
        return

    df_records = pd.DataFrame(records)
    summary_df = (
        df_records.groupby("service", as_index=False)
        .agg(
            bookings=("service", "count"),
            revenue=("total_price", "sum"),
            avg_price=("total_price", "mean"),
        )
        .sort_values("bookings", ascending=False)
    )

    chart_col1, chart_col2 = st.columns(2, gap="medium")

    with chart_col1:
        with st.container(border=True):
            st.markdown("**Service-wise bookings**")
            bar_fig = px.bar(
                summary_df,
                x="service",
                y="bookings",
                color="service",
                text="bookings",
                color_discrete_sequence=CARTOON_PALETTE,
                labels={"service": "Service", "bookings": "Bookings"},
            )
            bar_fig.update_traces(
                textposition="outside",
                marker_line_width=0,
            )
            bar_fig.update_layout(
                showlegend=False,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(255,255,255,0.45)",
                margin=dict(l=16, r=16, t=24, b=16),
                height=340,
                yaxis=dict(dtick=1, gridcolor="rgba(124,58,237,0.12)"),
            )
            st.plotly_chart(
                bar_fig,
                width="stretch",
                alt="Bar chart showing number of bookings per SAHU service",
            )

    with chart_col2:
        with st.container(border=True):
            st.markdown("**Revenue share by service**")
            pie_fig = px.pie(
                summary_df,
                names="service",
                values="revenue",
                hole=0.52,
                color="service",
                color_discrete_sequence=CARTOON_PALETTE,
            )
            pie_fig.update_traces(
                textinfo="label+percent",
                hovertemplate="%{label}<br>Revenue: Rs. %{value}<br>Share: %{percent}<extra></extra>",
            )
            pie_fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=16, r=16, t=24, b=16),
                height=340,
                legend=dict(orientation="h", yanchor="bottom", y=-0.18),
            )
            st.plotly_chart(
                pie_fig,
                width="stretch",
                alt="Donut chart showing revenue share across SAHU services",
            )

    st.space("small")

    with st.container(border=True):
        st.markdown("**Service performance breakdown**")
        display_summary = summary_df.rename(
            columns={
                "service": "Service",
                "bookings": "Bookings",
                "revenue": "Total Revenue (Rs.)",
                "avg_price": "Avg. Price (Rs.)",
            }
        )
        display_summary["Avg. Price (Rs.)"] = display_summary["Avg. Price (Rs.)"].round(0).astype(int)
        st.dataframe(
            display_summary,
            hide_index=True,
            width="stretch",
            alt="Summary table of bookings and revenue per SAHU service",
        )
