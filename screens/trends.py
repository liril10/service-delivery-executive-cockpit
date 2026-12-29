
"""Monthly SLA and KPI Trends.

Uses the existing synthetic monthly performance dataset.
No live integrations or AI-generated figures.
"""

import pandas as pd
import plotly.express as px
import streamlit as st


def render_trends(performance):
    """Render six-month service delivery performance trends."""

    st.title("Monthly SLA & KPI Trends")

    st.caption(
        "Six-month service performance intelligence | "
        "Synthetic demonstration data"
    )

    # Maintain the original month sequence.
    month_order = list(performance["Month"].drop_duplicates())

    data = performance.copy()

    data["Month"] = pd.Categorical(
        data["Month"],
        categories=month_order,
        ordered=True,
    )

    data = data.sort_values(["Month", "Service"])

    latest_month = month_order[-1]
    previous_month = month_order[-2] if len(month_order) > 1 else None

    latest = data[data["Month"] == latest_month]

    previous = (
        data[data["Month"] == previous_month]
        if previous_month
        else pd.DataFrame()
    )

    # --------------------------------------------------
    # EXECUTIVE KPI SUMMARY
    # --------------------------------------------------

    st.subheader("Performance snapshot")

    avg_sla = latest["SLA Met (%)"].mean()
    avg_availability = latest["Availability (%)"].mean()
    incidents = int(latest["Major Incidents"].sum())

    sla_delta = None
    availability_delta = None

    if not previous.empty:
        sla_delta = (
            avg_sla - previous["SLA Met (%)"].mean()
        )

        availability_delta = (
            avg_availability
            - previous["Availability (%)"].mean()
        )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Average SLA achievement",
        f"{avg_sla:.1f}%",
        (
            f"{sla_delta:+.1f} pp"
            if sla_delta is not None else None
        ),
    )

    c2.metric(
        "Average availability",
        f"{avg_availability:.2f}%",
        (
            f"{availability_delta:+.2f} pp"
            if availability_delta is not None else None
        ),
    )

    c3.metric(
        "Major incidents",
        incidents,
        help=f"Total incidents recorded in {latest_month}",
    )

    st.divider()

    # --------------------------------------------------
    # SERVICE FILTER
    # --------------------------------------------------

    st.subheader("Service performance")

    services = ["All services"] + sorted(
        data["Service"].unique().tolist()
    )

    selected_service = st.selectbox(
        "Select service",
        services,
    )

    chart_data = data.copy()

    if selected_service != "All services":
        chart_data = chart_data[
            chart_data["Service"] == selected_service
        ]

    # --------------------------------------------------
    # SLA TREND
    # --------------------------------------------------

    st.markdown("### SLA achievement trend")

    sla_fig = px.line(
        chart_data,
        x="Month",
        y="SLA Met (%)",
        color="Service",
        markers=True,
        category_orders={"Month": month_order},
        labels={
            "Month": "Reporting month",
            "SLA Met (%)": "SLA achievement (%)",
            "Service": "Service",
        },
    )

    sla_fig.add_hline(
        y=95,
        line_dash="dash",
        line_color="#27965A",
        annotation_text="Green target: 95%",
    )

    sla_fig.update_layout(
        template="plotly_white",
        height=370,
        hovermode="x unified",
        margin=dict(l=15, r=15, t=35, b=15),
        legend_title_text="Service",
    )

    st.plotly_chart(
        sla_fig,
        use_container_width=True,
    )

    st.caption(
        "Green target: 95%. Amber threshold: 90%. "
        "Below 90% is Red."
    )

    # --------------------------------------------------
    # AVAILABILITY TREND
    # --------------------------------------------------

    st.markdown("### Service availability trend")

    availability_fig = px.line(
        chart_data,
        x="Month",
        y="Availability (%)",
        color="Service",
        markers=True,
        category_orders={"Month": month_order},
        labels={
            "Month": "Reporting month",
            "Availability (%)": "Availability (%)",
            "Service": "Service",
        },
    )

    availability_fig.add_hline(
        y=99.90,
        line_dash="dash",
        line_color="#27965A",
        annotation_text="Green target: 99.90%",
    )

    availability_fig.update_layout(
        template="plotly_white",
        height=370,
        hovermode="x unified",
        margin=dict(l=15, r=15, t=35, b=15),
        legend_title_text="Service",
    )

    st.plotly_chart(
        availability_fig,
        use_container_width=True,
    )

    # --------------------------------------------------
    # MAJOR INCIDENT TREND
    # --------------------------------------------------

    st.markdown("### Major incident movement")

    incident_data = (
        data.groupby(
            "Month",
            observed=True,
            as_index=False,
        )["Major Incidents"]
        .sum()
    )

    incident_fig = px.bar(
        incident_data,
        x="Month",
        y="Major Incidents",
        text="Major Incidents",
        category_orders={"Month": month_order},
        labels={
            "Month": "Reporting month",
            "Major Incidents": "Incident count",
        },
    )

    incident_fig.update_layout(
        template="plotly_white",
        height=320,
        showlegend=False,
        margin=dict(l=15, r=15, t=30, b=15),
    )

    st.plotly_chart(
        incident_fig,
        use_container_width=True,
    )

    # --------------------------------------------------
    # LATEST SERVICE COMPARISON
    # --------------------------------------------------

    st.markdown("### Latest month service comparison")

    comparison = latest[
        [
            "Service",
            "Owner",
            "Availability (%)",
            "SLA Met (%)",
            "Major Incidents",
        ]
    ].copy()

    st.dataframe(
        comparison,
        use_container_width=True,
        hide_index=True,
    )

    # --------------------------------------------------
    # GOVERNANCE INSIGHT
    # --------------------------------------------------

    st.subheader("Performance observations")

    if previous_month:

        for service in sorted(data["Service"].unique()):

            service_data = data[
                data["Service"] == service
            ]

            current_row = service_data[
                service_data["Month"] == latest_month
            ]

            previous_row = service_data[
                service_data["Month"] == previous_month
            ]

            if current_row.empty or previous_row.empty:
                continue

            current_sla = float(
                current_row["SLA Met (%)"].iloc[0]
            )

            previous_sla = float(
                previous_row["SLA Met (%)"].iloc[0]
            )

            movement = current_sla - previous_sla

            if movement < 0:
                st.warning(
                    f"**{service}:** SLA achievement declined "
                    f"by {abs(movement):.1f} percentage points."
                )

            elif movement > 0:
                st.success(
                    f"**{service}:** SLA achievement improved "
                    f"by {movement:.1f} percentage points."
                )

            else:
                st.info(
                    f"**{service}:** SLA achievement remained unchanged."
                )

    st.caption(
        "All figures are calculated from the existing synthetic "
        "monthly performance dataset. Trends are descriptive, "
        "not predictive."
    )
