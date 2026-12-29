
import pytest

from data.demo_data import monthly_performance
from services.trend_metrics import (
    latest_metrics,
    monthly_incidents,
    sla_movement,
)


def test_latest_metrics():
    performance = monthly_performance()

    result = latest_metrics(performance)

    assert result["Month"] == "Dec"
    assert result["Average SLA"] == 94.0
    assert result["Average Availability"] == 99.91
    assert result["Major Incidents"] == 2


def test_monthly_incidents():
    performance = monthly_performance()

    result = monthly_incidents(performance)

    assert len(result) == 6
    assert result.iloc[-1]["Month"] == "Dec"
    assert result.iloc[-1]["Major Incidents"] == 2


def test_sla_movement():
    performance = monthly_performance()

    result = sla_movement(performance, "Payments")

    months = list(performance["Month"].drop_duplicates())

    current = performance[
        (performance["Service"] == "Payments")
        & (performance["Month"] == months[-1])
    ]["SLA Met (%)"].iloc[0]

    previous = performance[
        (performance["Service"] == "Payments")
        & (performance["Month"] == months[-2])
    ]["SLA Met (%)"].iloc[0]

    assert result == round(current - previous, 2)


def test_empty_dataset_raises_error():
    import pandas as pd

    empty = pd.DataFrame(
        columns=[
            "Month",
            "Service",
            "Owner",
            "Availability (%)",
            "SLA Met (%)",
            "Major Incidents",
        ]
    )

    with pytest.raises(ValueError):
        latest_metrics(empty)
