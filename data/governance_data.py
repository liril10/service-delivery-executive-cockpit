"""Synthetic operational workload, incident and risk data for the portfolio demo."""
import pandas as pd


def operational_snapshot():
    return {
        "open_incidents": 18, "p1_p2": 5, "backlog": 64, "aged_over_7": 14,
        "teams": [
            {"Team":"L2 Application Support","Open":21,"Assigned":9,"Over 7 days":5,"P1/P2":2},
            {"Team":"Incident Management","Open":12,"Assigned":6,"Over 7 days":2,"P1/P2":2},
            {"Team":"Data Control","Open":17,"Assigned":7,"Over 7 days":4,"P1/P2":1},
            {"Team":"Platform Operations","Open":14,"Assigned":5,"Over 7 days":3,"P1/P2":0},
        ],
        "priorities":[{"Priority":"P1","Count":2},{"Priority":"P2","Count":3},{"Priority":"P3","Count":8},{"Priority":"P4","Count":5}],
        "aging":[{"Age bucket":"0–2 days","Items":29},{"Age bucket":"3–7 days","Items":21},{"Age bucket":"8–14 days","Items":9},{"Age bucket":"15+ days","Items":5}],
    }


def incident_register():
    """Fictional incident records for demonstrating operational drill-down."""
    return pd.DataFrame([
        {"Incident":"INC-2401","Service":"Payments","Priority":"P1","Summary":"Payment authorisation latency elevated","Owner":"Payments L2","Age (days)":1,"Status":"In progress"},
        {"Incident":"INC-2402","Service":"Payments","Priority":"P2","Summary":"Settlement file delayed","Owner":"Payments L2","Age (days)":4,"Status":"Investigating"},
        {"Incident":"INC-2403","Service":"Core Banking","Priority":"P3","Summary":"Batch reconciliation warning","Owner":"Core Platforms","Age (days)":2,"Status":"Monitoring"},
        {"Incident":"INC-2404","Service":"Customer Data","Priority":"P2","Summary":"Customer feed validation failures","Owner":"Data Control","Age (days)":9,"Status":"In progress"},
        {"Incident":"INC-2405","Service":"Reporting","Priority":"P3","Summary":"Scheduled report delivery retry","Owner":"Reporting Support","Age (days)":3,"Status":"Resolved"},
        {"Incident":"INC-2406","Service":"Payments","Priority":"P1","Summary":"Gateway timeout investigation","Owner":"Incident Management","Age (days)":8,"Status":"Investigating"},
        {"Incident":"INC-2407","Service":"Customer Data","Priority":"P4","Summary":"Reference data query","Owner":"Data Control","Age (days)":16,"Status":"Pending"},
        {"Incident":"INC-2408","Service":"Core Banking","Priority":"P3","Summary":"Overnight job alert review","Owner":"Core Platforms","Age (days)":5,"Status":"Monitoring"},
        {"Incident":"INC-2409","Service":"Reporting","Priority":"P2","Summary":"Data mart refresh missed window","Owner":"Reporting Support","Age (days)":11,"Status":"In progress"},
        {"Incident":"INC-2410","Service":"Payments","Priority":"P3","Summary":"Reconciliation queue growth","Owner":"Payments L2","Age (days)":6,"Status":"Pending"},
    ])


def risk_register():
    return pd.DataFrame([
        {"ID":"RA-01","Risk / action":"Payments SLA recovery and repeat-incident review","Owner":"Payments Support Lead","Priority":"Critical","Due":"05 Jan 2027","Status":"In progress"},
        {"ID":"RA-02","Risk / action":"Validate backlog aging and assign remediation owners","Owner":"L2 Support Manager","Priority":"High","Due":"06 Jan 2027","Status":"Open"},
        {"ID":"RA-03","Risk / action":"Review P1/P2 incident trend and escalation quality","Owner":"Incident Manager","Priority":"High","Due":"07 Jan 2027","Status":"In progress"},
        {"ID":"RA-04","Risk / action":"Document Reporting service recovery controls","Owner":"Reporting Lead","Priority":"Medium","Due":"12 Jan 2027","Status":"On track"},
        {"ID":"RA-05","Risk / action":"Confirm weekly capacity and cross-team coverage","Owner":"Service Delivery Manager","Priority":"Medium","Due":"14 Jan 2027","Status":"Open"},
    ])
