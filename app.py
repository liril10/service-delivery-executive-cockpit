"""Service Delivery Executive Cockpit — enterprise-style synthetic portfolio demo."""
import streamlit as st

from data.demo_data import monthly_performance
from data.governance_data import operational_snapshot, risk_register
from services.scorecard import scorecard
from screens.trends import render_trends
from screens.governance import render_governance, render_risk_register

st.set_page_config(page_title="Service Delivery | Executive Cockpit", page_icon="◈", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
<style>
:root{--navy:#10243D;--navy2:#183B5B;--teal:#0E9384;--ink:#172B43;--muted:#66778D;--line:#E1E8F0;--canvas:#F3F6FA}
.stApp{background:var(--canvas);color:var(--ink)}
.block-container{max-width:1480px;padding:1.2rem 2rem 3rem}
h1,h2,h3{color:var(--ink)!important;letter-spacing:-.025em}
h1{font-weight:760}
[data-testid="stMetric"]{background:linear-gradient(145deg,#fff,#FBFCFE);border:1px solid var(--line);border-radius:15px;padding:17px 18px;box-shadow:0 5px 18px rgba(16,36,61,.045);min-height:112px}
[data-testid="stMetricLabel"]{color:var(--muted)!important;font-weight:600}
[data-testid="stMetricValue"]{color:var(--navy)!important;font-weight:780}
[data-testid="stMetricDelta"]{font-size:.78rem}
div[data-testid="stRadio"]>label{display:none}
div[data-testid="stRadio"] div[role="radiogroup"]{gap:7px;background:#E8EDF4;border:1px solid #DCE4ED;border-radius:13px;padding:5px;flex-wrap:wrap}
div[data-testid="stRadio"] div[role="radiogroup"] label{background:transparent;border-radius:9px;padding:8px 14px;margin:0;color:#52647A;font-weight:650}
div[data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked){background:#fff;color:#123451;box-shadow:0 2px 7px rgba(16,36,61,.10)}
div[data-testid="stRadio"] div[role="radiogroup"] label p{font-size:.88rem}
.hero{background:linear-gradient(112deg,#10243D 0%,#174665 68%,#087E80 130%);border-radius:19px;padding:25px 29px;color:#fff;box-shadow:0 10px 28px rgba(16,36,61,.12);margin:8px 0 21px}
.hero h1{color:#fff!important;font-size:clamp(1.55rem,3vw,2.15rem);margin:0 0 5px}
.hero p{color:#D8E7F1;margin:0;font-size:.96rem}
.eyebrow{font-size:.7rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#4D7893;margin-bottom:5px}
.topline{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:5px}
.brand{font-weight:850;color:#10243D;letter-spacing:.04em;font-size:.9rem}
.demo-tag{display:inline-block;background:#E4F3F1;color:#126D67;border:1px solid #C9E7E2;border-radius:99px;padding:5px 10px;font-size:.72rem;font-weight:750}
.panel{background:#fff;border:1px solid var(--line);border-radius:15px;padding:17px 18px;box-shadow:0 3px 14px rgba(16,36,61,.035)}
.service-card{background:#fff;border:1px solid var(--line);border-radius:14px;padding:15px 17px;margin:0 0 10px;box-shadow:0 3px 12px rgba(16,36,61,.035)}
.service-title{font-weight:750;color:#17324E}
.muted{color:var(--muted);font-size:.82rem}
.status{font-size:.7rem;font-weight:850;letter-spacing:.07em;padding:5px 9px;border-radius:99px}
.status-green{background:#E0F4E9;color:#187348}.status-amber{background:#FFF2D7;color:#95620A}.status-red{background:#FCE6E5;color:#A63C3B}
div[data-testid="stDataFrame"]{border:1px solid var(--line);border-radius:12px;overflow:hidden;background:#fff}
.stPlotlyChart{background:#fff;border:1px solid var(--line);border-radius:14px;padding:5px}
[data-testid="stAlert"]{border-radius:12px}
hr{border-color:var(--line)}
@media(max-width:720px){.block-container{padding:.8rem .8rem 2rem}.hero{padding:20px}.topline{align-items:flex-start;flex-direction:column}div[data-testid="stRadio"] div[role="radiogroup"]{gap:4px}div[data-testid="stRadio"] div[role="radiogroup"] label{padding:7px 9px}}
</style>
""", unsafe_allow_html=True)

performance=monthly_performance()
months=list(performance["Month"].drop_duplicates())
ops=operational_snapshot()
risks=risk_register()

st.markdown('<div class="topline"><div class="brand">◈  SERVICE DELIVERY INTELLIGENCE</div><span class="demo-tag">DEMONSTRATION WORKSPACE · SYNTHETIC DATA</span></div>',unsafe_allow_html=True)
page=st.radio("Workspace",["Executive overview","Operational governance","SLA & service trends","Risk & action register"],horizontal=True,label_visibility="collapsed")

if page=="Executive overview":
    month=months[-1]
    board=scorecard(performance,month)
    counts=board["Rating"].value_counts()
    green,amber,red=(int(counts.get(x,0)) for x in ["Green","Amber","Red"])
    st.markdown(f'<div class="eyebrow">LEADERSHIP / MONTHLY SERVICE REVIEW</div><div class="hero"><h1>Service delivery at a glance</h1><p>Service health, operational control and leadership priorities · Reporting period: {month}</p></div>',unsafe_allow_html=True)
    a,b,c,d=st.columns(4)
    a.metric("Services monitored",len(board),help="Number of services represented in the latest reporting month.")
    b.metric("Healthy services",green,delta="Green status",delta_color="normal")
    c.metric("Watch list",amber,delta="Amber status",delta_color="off")
    d.metric("Critical services",red,delta="Red status",delta_color="inverse")
    st.markdown("### Service portfolio health")
    st.caption("Each service inherits its worst rating across availability, SLA achievement and major incidents.")
    left,right=st.columns([1.18,1],gap="large")
    with left:
        for _,r in board.iterrows():
            status=str(r["Rating"]); key=status.lower()
            st.markdown(f'<div class="service-card"><div style="display:flex;justify-content:space-between;align-items:center;gap:8px"><span class="service-title">{r["Service"]}</span><span class="status status-{key}">{status.upper()}</span></div><div class="muted" style="margin:4px 0 12px">Accountable owner · {r["Owner"]}</div><div style="display:flex;gap:22px;flex-wrap:wrap;font-size:.86rem;color:#43566D"><span>Availability <b>{r["Availability (%)"]:.2f}%</b></span><span>SLA <b>{r["SLA Met (%)"]:.1f}%</b></span><span>Major incidents <b>{int(r["Major Incidents"])}</b></span></div></div>',unsafe_allow_html=True)
    with right:
        st.markdown("#### Operational pulse")
        x,y=st.columns(2)
        x.metric("Open incidents",ops["open_incidents"])
        y.metric("Open backlog",ops["backlog"])
        x.metric("P1 / P2",ops["p1_p2"],delta="Priority exposure",delta_color="inverse")
        y.metric("Backlog > 7 days",ops["aged_over_7"],delta=f'{ops["aged_over_7"]/ops["backlog"]:.0%} of backlog',delta_color="inverse")
        st.markdown("#### Leadership priorities")
        st.warning("**Payments** — SLA and availability are below target. Review the recovery plan, repeat-incident drivers and accountable actions.")
        st.info("**Reporting** — performance has improved across the period. Validate that recovery controls are sustained.")
    st.markdown("### Governance actions")
    st.dataframe(risks[["ID","Risk / action","Owner","Priority","Due","Status"]],hide_index=True,use_container_width=True)
    st.caption("Fictional demonstration values. No production or employer data is used.")
elif page=="Operational governance":
    render_governance(ops)
elif page=="SLA & service trends":
    render_trends(performance)
else:
    render_risk_register(risks)
