
"""Pure calculation functions for monthly service trends."""

import pandas as pd


def latest_metrics(performance):
    """Calculate latest-month executive metrics."""

    months = list(performance["Month"].drop_duplicates())

    if not months:
        raise ValueError("Performance dataset is empty.")

    latest_month = months[-1]

    current = performance[
        performance["Month"] == latest_month
    ]

    return {
        "Month": latest_month,
        "Average SLA": round(
            current["SLA Met (%)"].mean(), 2
        ),
        "Average Availability": round(
            current["Availability (%)"].mean(), 2
        ),
        "Major Incidents": int(
            current["Major Incidents"].sum()
        ),
    }


def monthly_incidents(performance):
    """Return total major incidents for each month."""

    return (
        performance.groupby("Month", sort=False)[
            "Major Incidents"
        ]
        .sum()
        .reset_index()
    )


def sla_movement(performance, service):
    """Compare the latest SLA with the preceding month."""

    months = list(performance["Month"].drop_duplicates())

    if len(months) < 2:
        raise ValueError("At least two months are required.")

    service_data = performance[
        performance["Service"] == service
    ]

    latest_month = months[-1]
    previous_month = months[-2]

    latest = service_data[
        service_data["Month"] == latest_month
    ]

    previous = service_data[
        service_data["Month"] == previous_month
    ]

    if latest.empty or previous.empty:
        raise ValueError(
            f"Missing performance data for {service}."
        )

    current_sla = float(latest["SLA Met (%)"].iloc[0])
    previous_sla = float(previous["SLA Met (%)"].iloc[0])

    return round(current_sla - previous_sla, 2)
