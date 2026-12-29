
import html
import textwrap

import streamlit as st

from data.demo_data import monthly_performance
from services.scorecard import scorecard
from screens.trends import render_trends


st.set_page_config(
    page_title="Service Delivery Executive Cockpit",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


# --------------------------------------------------
# DESIGN
# --------------------------------------------------

st.markdown(
    """
    <style>
    .stApp {
        background-color: #F3F5F8;
        color: #17243A;
    }

    .block-container {
        max-width: 1240px;
        padding-top: 1.7rem;
        padding-bottom: 2.5rem;
    }

    h1, h2, h3 {
        color: #14243B !important;
    }

    div[data-testid="stMetric"] {
        background: #FFFFFF;
        border: 1px solid #DCE3EC;
        border-radius: 12px;
        padding: 16px;
    }

    div[data-testid="stMetricLabel"],
    div[data-testid="stMetricLabel"] p {
        color: #526176 !important;
    }

    div[data-testid="stMetricValue"] {
        color: #14243B !important;
        font-weight: 700;
    }

    .section-note {
        color: #5C6878;
        font-size: 0.92rem;
    }

    .status-pill {
        display: inline-block;
        padding: 4px 10px;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 700;
    }

    .status-green {
        background: #DDF3E6;
        color: #17643A;
    }

    .status-amber {
        background: #FFF0CC;
        color: #805600;
    }

    .status-red {
        background: #FADDDD;
        color: #982B2B;
    }

    .service-card {
        background: white;
        border: 1px solid #E1E6ED;
        border-left: 5px solid #8793A3;
        border-radius: 12px;
        padding: 16px;
        margin-bottom: 12px;
    }

    .service-card.green {
        border-left-color: #27965A;
    }

    .service-card.amber {
        border-left-color: #D69A19;
    }

    .service-card.red {
        border-left-color: #C84747;
    }

    .service-name {
        color: #17243A;
        font-size: 1.05rem;
        font-weight: 700;
    }

    .service-owner {
        color: #657184;
        font-size: 0.85rem;
        margin: 8px 0 12px;
    }

    .service-values {
        color: #344258;
        font-size: 0.88rem;
        line-height: 1.8;
        margin-top: 10px;
    }

    @media (max-width: 640px) {
        .block-container {
            padding-left: 0.8rem;
            padding-right: 0.8rem;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# DATA
# --------------------------------------------------

performance = monthly_performance()
months = list(performance["Month"].drop_duplicates())

if not months:
    st.error("No demonstration data available.")
    st.stop()


# --------------------------------------------------
# NAVIGATION
# --------------------------------------------------

with st.sidebar:
    st.title("Service Governance")
    st.caption("Executive Cockpit")

    screen = st.radio(
        "Select a view",
        [
            "Executive Scorecard",
            "Monthly SLA & KPI Trends",
        ],
    )

    st.divider()
    st.caption("Synthetic demonstration data")
    st.caption("No live enterprise systems connected.")


# --------------------------------------------------
# SCREEN 1: EXECUTIVE SCORECARD
# --------------------------------------------------

if screen == "Executive Scorecard":

    selected_month = months[-1]

    st.title("Service Delivery Executive Cockpit")

    st.markdown(
        f"**Executive scorecard** · Reporting month: "
        f"**{selected_month}**"
    )

    st.markdown(
        '<p class="section-note">'
        'A single view of service health, delivery performance '
        'and areas requiring leadership attention.'
        '</p>',
        unsafe_allow_html=True,
    )

    monthly_scorecard = scorecard(
        performance,
        selected_month,
    )

    rating_counts = monthly_scorecard["Rating"].value_counts()

    green_count = int(rating_counts.get("Green", 0))
    amber_count = int(rating_counts.get("Amber", 0))
    red_count = int(rating_counts.get("Red", 0))

    st.subheader("Executive summary")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Services monitored", len(monthly_scorecard))
    c2.metric("Green services", green_count)
    c3.metric("Amber services", amber_count)
    c4.metric("Red services", red_count)

    st.subheader("Service health")

    st.caption(
        "Services are ordered from highest to lowest concern."
    )

    for _, row in monthly_scorecard.iterrows():

        rating = str(row["Rating"])
        rating_class = rating.lower()

        service_name = html.escape(str(row["Service"]))
        owner = html.escape(str(row["Owner"]))

        service_html = f"""
        <div class="service-card {rating_class}">
            <div class="service-name">{service_name}</div>
            <div class="service-owner">
                Accountable owner: {owner}
            </div>
            <span class="status-pill status-{rating_class}">
                {rating.upper()}
            </span>
            <div class="service-values">
                Availability:
                <strong>{float(row['Availability (%)']):.2f}%</strong>
                &nbsp; · &nbsp;
                SLA met:
                <strong>{float(row['SLA Met (%)']):.1f}%</strong>
                &nbsp; · &nbsp;
                Major incidents:
                <strong>{int(row['Major Incidents'])}</strong>
            </div>
        </div>
        """

        st.markdown(
            textwrap.dedent(service_html).strip(),
            unsafe_allow_html=True,
        )

    st.subheader("Leadership attention")

    attention_rows = monthly_scorecard[
        monthly_scorecard["Rating"].isin(["Red", "Amber"])
    ]

    if attention_rows.empty:

        st.success("No amber or red services.")

    else:

        for _, row in attention_rows.iterrows():

            reasons = []

            availability = float(row["Availability (%)"])
            sla = float(row["SLA Met (%)"])
            incidents = int(row["Major Incidents"])

            if availability < 99.85:
                reasons.append(
                    f"Availability below red threshold: "
                    f"{availability:.2f}%"
                )
            elif availability < 99.90:
                reasons.append(
                    f"Availability below green target: "
                    f"{availability:.2f}%"
                )

            if sla < 90:
                reasons.append(
                    f"SLA below red threshold: {sla:.1f}%"
                )
            elif sla < 95:
                reasons.append(
                    f"SLA below green target: {sla:.1f}%"
                )

            if incidents >= 2:
                reasons.append(
                    f"{incidents} major incidents recorded"
                )
            elif incidents == 1:
                reasons.append("1 major incident recorded")

            message = (
                f"**{row['Service']} — {row['Rating']}**  \n"
                f"Owner: {row['Owner']}  \n"
                f"Leadership review: {'; '.join(reasons)}."
            )

            if row["Rating"] == "Red":
                st.error(message)
            else:
                st.warning(message)

    st.divider()

    st.caption(
        "RAG ratings follow services/scorecard.py. "
        "All figures are synthetic demonstration data."
    )


# --------------------------------------------------
# SCREEN 2: MONTHLY SLA & KPI TRENDS
# --------------------------------------------------

elif screen == "Monthly SLA & KPI Trends":

    render_trends(performance)
