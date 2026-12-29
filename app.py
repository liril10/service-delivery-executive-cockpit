"""Service Delivery Executive Cockpit — synthetic portfolio demonstration."""
import streamlit as st

from data.demo_data import monthly_performance
from data.governance_data import operational_snapshot, risk_register
from services.scorecard import scorecard
from screens.trends import render_trends
from screens.governance import render_governance, render_risk_register

st.set_page_config(
    page_title="Service Delivery | Executive Cockpit",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
.stApp { background: #F4F6FA; color: #17243A; }
.block-container { max-width: 1440px; padding-top: 1.5rem; padding-bottom: 3rem; }
h1,h2,h3 { color: #14243B !important; letter-spacing: -.02em; }
[data-testid="stMetric"] { background:#fff; border:1px solid #DFE5ED; border-radius:13px; padding:16px 18px; box-shadow:0 2px 8px rgba(20,36,59,.035); }
[data-testid="stMetricLabel"] { color:#617087 !important; }
[data-testid="stMetricValue"] { color:#14243B !important; font-weight:750; }
[data-testid="stSidebar"] { background:#101D32; }
[data-testid="stSidebar"] * { color:#E9EFF8; }
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color:#B9C6D8; }
.eyebrow { color:#52708F; font-size:.76rem; font-weight:750; letter-spacing:.12em; text-transform:uppercase; margin-bottom:.35rem; }
.subtle { color:#68778C; font-size:.92rem; }
.hero { background:linear-gradient(115deg,#142A48,#1D4567); color:#fff; padding:25px 28px; border-radius:16px; margin:0 0 22px; }
.hero h1 { color:#fff !important; margin:0 0 6px; font-size:2rem; }
.hero p { color:#D5E3F2; margin:0; }
.section-card { background:#fff; border:1px solid #E1E7EF; border-radius:13px; padding:16px 18px; }
div[data-testid="stDataFrame"] { border:1px solid #E1E7EF; border-radius:10px; overflow:hidden; }
hr { border-color:#DFE5ED; }
@media(max-width:640px){ .block-container{padding-left:.8rem;padding-right:.8rem;} .hero{padding:20px;} }
</style>
""", unsafe_allow_html=True)

performance = monthly_performance()
months = list(performance["Month"].drop_duplicates())
ops = operational_snapshot()
risks = risk_register()

with st.sidebar:
    st.markdown("## ◈ SERVICE GOVERNANCE")
    st.caption("EXECUTIVE COCKPIT")
    st.divider()
    page = st.radio(
        "WORKSPACE",
        ["Executive overview", "Operational governance", "SLA & service trends", "Risk & action register"],
        label_visibility="visible",
    )
    st.divider()
    st.caption("DEMO ENVIRONMENT")
    st.caption("Synthetic data · No live enterprise connections")
    st.caption("Portfolio prototype")

if page == "Executive overview":
    month = months[-1]
    board = scorecard(performance, month)
    counts = board["Rating"].value_counts()
    green, amber, red = (int(counts.get(x, 0)) for x in ["Green", "Amber", "Red"])
    st.markdown('<div class="eyebrow">Leadership workspace / Monthly service review</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="hero"><h1>Service Delivery Executive Cockpit</h1><p>One view of service health, operational control and leadership priorities · Reporting period: {month}</p></div>', unsafe_allow_html=True)
    a,b,c,d = st.columns(4)
    a.metric("Services monitored", len(board))
    b.metric("Green services", green)
    c.metric("Amber services", amber)
    d.metric("Red services", red)
    st.markdown("### Enterprise service health")
    st.caption("RAG status reflects the worst of availability, SLA achievement and major-incident thresholds.")
    left,right = st.columns([1.25,1])
    with left:
        for _, r in board.iterrows():
            status = str(r["Rating"])
            color = {"Green":"#1D925B","Amber":"#C58A17","Red":"#C34444"}[status]
            st.markdown(f"""
            <div style="background:white;border:1px solid #E1E7EF;border-left:5px solid {color};border-radius:12px;padding:13px 16px;margin:0 0 10px">
            <div style="display:flex;justify-content:space-between;gap:10px"><b style="color:#17243A">{r['Service']}</b><b style="color:{color}">{status.upper()}</b></div>
            <div style="color:#718096;font-size:.82rem;margin:4px 0 9px">Accountable owner: {r['Owner']}</div>
            <div style="color:#344258;font-size:.88rem">Availability <b>{r['Availability (%)']:.2f}%</b> &nbsp;·&nbsp; SLA <b>{r['SLA Met (%)']:.1f}%</b> &nbsp;·&nbsp; Major incidents <b>{int(r['Major Incidents'])}</b></div>
            </div>""", unsafe_allow_html=True)
    with right:
        st.markdown("#### Operational pulse")
        x,y = st.columns(2)
        x.metric("Open incidents", ops["open_incidents"])
        y.metric("Open backlog", ops["backlog"])
        x.metric("P1 / P2 incidents", ops["p1_p2"])
        y.metric("Items over 7 days", ops["aged_over_7"])
        st.markdown("#### Leadership focus")
        st.warning("Payments: SLA and availability are below target. Review recovery plan, repeat-incident drivers and accountable actions.")
        st.info("Reporting: sustained improvement is visible. Validate that the improvement is stable and controls are embedded.")
    st.markdown("### Decisions and follow-through")
    st.dataframe(risks[["ID","Risk / action","Owner","Priority","Due","Status"]], hide_index=True, use_container_width=True)
    st.caption("All values shown are fictional and generated for demonstration. RAG thresholds are defined in services/scorecard.py.")

elif page == "Operational governance":
    render_governance(ops)

elif page == "SLA & service trends":
    render_trends(performance)

elif page == "Risk & action register":
    render_risk_register(risks)
