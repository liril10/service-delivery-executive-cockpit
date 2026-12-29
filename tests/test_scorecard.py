from data.demo_data import monthly_performance
from services.scorecard import rate, rate_major_incidents, scorecard


def test_thresholds():
    assert rate(95, 95, 90) == "Green"
    assert rate(90, 95, 90) == "Amber"
    assert rate(89.9, 95, 90) == "Red"


def test_major_incidents():
    assert [rate_major_incidents(n) for n in (0, 1, 2, 5)] == [
        "Green", "Amber", "Red", "Red"]


def test_december_ratings():
    result = scorecard(monthly_performance(), "Dec")
    ratings = dict(zip(result["Service"], result["Rating"]))
    assert ratings == {"Payments": "Red", "Customer Data": "Amber",
                       "Core Banking": "Green", "Reporting": "Green"}


def test_worst_service_first():
    assert scorecard(monthly_performance(), "Dec").iloc[0]["Service"] == "Payments"


def test_every_service_has_six_months():
    counts = monthly_performance().groupby("Service")["Month"].count()
    assert (counts == 6).all()
