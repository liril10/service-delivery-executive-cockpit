"""Synthetic monthly service data. Nothing here comes from a real system."""
import pandas as pd

MONTHS = ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# service: (owner, availability %, SLA met %, major incidents) for Jul to Dec
HISTORY = {
    "Payments": ("Head of Payments Support",
                 [99.97, 99.96, 99.95, 99.93, 99.91, 99.82],
                 [97, 96, 96, 94, 92, 88], [0, 0, 0, 1, 1, 2]),
    "Core Banking": ("Core Platforms Manager",
                     [99.98, 99.99, 99.98, 99.97, 99.98, 99.98],
                     [98, 98, 97, 98, 97, 98], [0, 0, 0, 0, 0, 0]),
    "Customer Data": ("Data Services Manager",
                      [99.92, 99.93, 99.91, 99.90, 99.92, 99.91],
                      [95, 96, 95, 94, 95, 93], [0, 0, 1, 0, 0, 0]),
    "Reporting": ("Reporting Lead",
                  [99.60, 99.70, 99.80, 99.85, 99.91, 99.93],
                  [89, 91, 93, 94, 96, 97], [1, 1, 0, 0, 0, 0]),
}


def monthly_performance():
    """One row per service per month."""
    rows = []
    for service, (owner, availability, sla, major) in HISTORY.items():
        for month, a, s, m in zip(MONTHS, availability, sla, major):
            rows.append([month, service, owner, a, s, m])
    return pd.DataFrame(rows, columns=[
        "Month", "Service", "Owner", "Availability (%)",
        "SLA Met (%)", "Major Incidents"])
