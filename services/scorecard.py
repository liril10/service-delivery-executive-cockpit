"""Fixed red / amber / green rules. No AI and no Streamlit code here."""

# measure: (green if at least, amber if at least); anything lower is red
TARGETS = {
    "Availability (%)": (99.90, 99.85),
    "SLA Met (%)": (95, 90),
}
RANK = {"Green": 0, "Amber": 1, "Red": 2}


def rate(value, green, amber):
    if value >= green:
        return "Green"
    if value >= amber:
        return "Amber"
    return "Red"


def rate_major_incidents(count):
    """None is green, one is amber, two or more is red."""
    return ["Green", "Amber", "Red"][min(int(count), 2)]


def scorecard(performance, month):
    """Each service takes the worst of its three ratings."""
    data = performance[performance["Month"] == month].copy()
    ratings = []
    for _, row in data.iterrows():
        results = [rate(row[name], *limits) for name, limits in TARGETS.items()]
        results.append(rate_major_incidents(row["Major Incidents"]))
        ratings.append(max(results, key=RANK.get))
    data["Rating"] = ratings
    return data.sort_values("Rating", key=lambda c: c.map(RANK),
                            ascending=False, kind="stable")
