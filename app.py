"""Service Delivery Executive Cockpit — accessible, responsive executive workspace."""
import streamlit as st
from data.demo_data import monthly_performance
from data.governance_data import operational_snapshot, risk_register
from services.scorecard import scorecard
from screens.trends import render_trends
from screens.governance import render_governance, render_risk_register

st.set_page_config(page_title="Service Delivery | Executive Cockpit",page_icon="◈",layout="wide",initial_sidebar_state="collapsed")

st.markdown("""
<style>
:root{--ink:#182B40;--muted:#52677D;--navy:#132B45;--teal:#087F78;--line:#DCE4EC;--canvas:#F5F7FA;--surface:#FFFFFF}
.stApp{background:var(--canvas);color:var(--ink)}
.block-container{max-width:1460px;padding:1.15rem 2rem 3rem}
h1,h2,h3,h4{color:var(--ink)!important;letter-spacing:-.025em}
h1{font-size:1.9rem!important;font-weight:780!important}
h2{font-size:1.35rem!important;font-weight:740!important}
h3{font-size:1.05rem!important;font-weight:720!important}
p,li{color:#2B4056}
[data-testid="stHeader"]{background:rgba(245,247,250,.96)}
[data-testid="stMetric"]{background:#fff!important;border:1px solid var(--line)!important;border-radius:14px!important;padding:16px 17px!important;box-shadow:0 2px 8px rgba(19,43,69,.045)!important;min-height:102px;transition:transform .18s ease,box-shadow .18s ease,border-color .18s ease}
[data-testid="stMetric"]:hover{transform:translateY(-2px);border-color:#8ABCB7!important;box-shadow:0 8px 18px rgba(19,43,69,.10)!important}
[data-testid="stMetricLabel"],[data-testid="stMetricLabel"] p{color:#52677D!important;font-weight:650!important;font-size:.8rem!important}
[data-testid="stMetricValue"],[data-testid="stMetricValue"] div{color:#132B45!important;font-weight:800!important}
[data-testid="stMetricDelta"]{font-weight:650!important}
[data-testid="stCaptionContainer"] p{color:#52677D!important;font-size:.84rem!important}
.eyebrow{font-size:.68rem;font-weight:850;letter-spacing:.15em;text-transform:uppercase;color:#35677A;margin:9px 0 6px}
.topbar{display:flex;align-items:center;justify-content:space-between;gap:12px;background:#fff;border:1px solid var(--line);border-radius:13px;padding:12px 16px;margin-bottom:15px}
.brand{font-size:.82rem;font-weight:850;letter-spacing:.07em;color:#132B45}
.demo{background:#E8F4F1;color:#075F59;border:1px solid #C8E4DE;border-radius:30px;padding:5px 10px;font-size:.68rem;font-weight:800}
.hero{background:linear-gradient(112deg,#132B45 0%,#1B4A64 70%,#087F78 145%);border-radius:16px;padding:25px 28px;color:#fff;margin:0 0 19px;box-shadow:0 8px 22px rgba(19,43,69,.12)}
.hero h1{color:#fff!important;margin:0 0 6px!important;font-size:clamp(1.5rem,3vw,2rem)!important}
.hero p{color:#E6EFF5!important;margin:0!important;font-size:.93rem}
.service-card{background:#fff;border:1px solid var(--line);border-radius:13px;padding:14px 16px;margin-bottom:9px;transition:transform .18s ease,box-shadow .18s ease,border-color .18s ease}
.service-card:hover{transform:translateY(-2px);border-color:#8ABCB7;box-shadow:0 7px 18px rgba(19,43,69,.09)}
.service-title{color:#172F49;font-weight:760}
.muted{color:#52677D!important;font-size:.81rem}
.status{font-size:.67rem;font-weight:850;letter-spacing:.06em;padding:4px 8px;border-radius:30px}
.status-green{background:#E0F3E8;color:#17633E}.status-amber{background:#FFF1D5;color:#805400}.status-red{background:#FBE5E4;color:#9B3030}
[data-testid="stSelectbox"] label,[data-testid="stMultiSelect"] label,[data-testid="stTextInput"] label{color:#30485F!important;font-weight:700!important}
div[data-baseweb="select"]>div{background:#fff!important;border:1px solid #C9D5E0!important;border-radius:9px!important}
div[data-baseweb="select"] span{color:#182B40!important}
[data-testid="stAlert"]{border-radius:11px}
[data-testid="stDataFrame"]{border:1px solid var(--line);border-radius:11px;overflow:hidden;background:#fff}
.stPlotlyChart{background:#fff;border:1px solid var(--line);border-radius:13px;padding:4px;box-shadow:0 2px 8px rgba(19,43,69,.035)}
.stButton>button,.stDownloadButton>button{background:#fff;color:#173B56;border:1px solid #C9D5E0;border-radius:9px;font-weight:700;transition:all .18s ease}
.stButton>button:hover,.stDownloadButton>button:hover{background:#EAF5F3;color:#075F59;border-color:#7DB8B1;transform:translateY(-1px)}
.stTabs [data-baseweb="tab-list"]{gap:6px;background:#E9EEF3;padding:5px;border-radius:10px}
.stTabs [data-baseweb="tab"]{color:#30485F;font-weight:700;border-radius:7px}
.stTabs [aria-selected="true"]{background:#fff!important;color:#087F78!important}
@media(max-width:700px){.block-container{padding:.65rem .75rem 2rem}.topbar{align-items:flex-start;flex-direction:column}.hero{padding:19px 17px}h1{font-size:1.5rem!important}h2{font-size:1.2rem!important}[data-testid="stHorizontalBlock"]{gap:.55rem!important}[data-testid="stMetric"]{padding:12px!important;min-height:90px}[data-testid="stMetricValue"]{font-size:1.45rem!important}.stPlotlyChart{padding:1px}}
</style>
""",unsafe_allow_html=True)

performance=monthly_performance()
months=list(performance["Month"].drop_duplicates())
ops=operational_snapshot()
risks=risk_register()

st.markdown('<div class="topbar"><div class="brand">◈ &nbsp; SERVICE DELIVERY INTELLIGENCE</div><span class="demo">DEMO ENVIRONMENT · SYNTHETIC DATA</span></div>',unsafe_allow_html=True)
pages=["Executive overview","Operational governance","SLA & service trends","Risk & action register"]
page=st.selectbox("WORKSPACE",pages,label_visibility="visible")

if page=="Executive overview":
    month=months[-1]
    board=scorecard(performance,month)
    counts=board["Rating"].value_counts()
    green,amber,red=(int(counts.get(x,0)) for x in ["Green","Amber","Red"])
    st.markdown(f'<div class="eyebrow">LEADERSHIP / MONTHLY SERVICE REVIEW</div><div class="hero"><h1>Service delivery at a glance</h1><p>Service health, operational control and leadership priorities · Reporting period: {month}</p></div>',unsafe_allow_html=True)
    # Deliberate 2x2 KPI grid: compact and readable on phone and desktop.
    a,b=st.columns(2)
    a.metric("Services monitored",len(board),help="Services represented in the latest reporting month.")
    b.metric("Healthy services",green,delta="Green status")
    c,d=st.columns(2)
    c.metric("Watch list",amber,delta="Amber status",delta_color="off")
    d.metric("Critical services",red,delta="Red status",delta_color="inverse")
    st.markdown("### Service portfolio health")
    st.caption("Each service inherits its worst rating across availability, SLA achievement and major incidents.")
    left,right=st.columns([1.15,1],gap="large")
    with left:
        for _,r in board.iterrows():
            status=str(r["Rating"]);key=status.lower()
            st.markdown(f'<div class="service-card"><div style="display:flex;justify-content:space-between;align-items:center;gap:8px"><span class="service-title">{r["Service"]}</span><span class="status status-{key}">{status.upper()}</span></div><div class="muted" style="margin:5px 0 11px">Accountable owner · {r["Owner"]}</div><div style="display:flex;gap:18px;flex-wrap:wrap;font-size:.84rem;color:#30485F"><span>Availability <b>{r["Availability (%)"]:.2f}%</b></span><span>SLA <b>{r["SLA Met (%)"]:.1f}%</b></span><span>Major incidents <b>{int(r["Major Incidents"])}</b></span></div></div>',unsafe_allow_html=True)
            with st.expander(f"View {r['Service']} detail"):
                st.write(f"**Accountable owner:** {r['Owner']}")
                st.write(f"**Current rating:** {status}")
                st.write(f"**Availability:** {r['Availability (%)']:.2f}% · **SLA:** {r['SLA Met (%)']:.1f}% · **Major incidents:** {int(r['Major Incidents'])}")
                history=performance[performance["Service"]==r["Service"]][["Month","Availability (%)","SLA Met (%)","Major Incidents"]]
                st.dataframe(history,hide_index=True,use_container_width=True)
    with right:
        st.markdown("#### Operational pulse")
        a,b=st.columns(2)
        a.metric("Open incidents",ops["open_incidents"])
        b.metric("Open backlog",ops["backlog"])
        c,d=st.columns(2)
        c.metric("P1 / P2",ops["p1_p2"],delta="Priority exposure",delta_color="inverse")
        d.metric("Backlog > 7 days",ops["aged_over_7"],delta=f'{ops["aged_over_7"]/ops["backlog"]:.0%} of queue',delta_color="inverse")
        st.markdown("#### Leadership priorities")
        st.warning("**Payments** — SLA and availability are below target. Review the recovery plan and repeat-incident drivers.")
        st.info("**Reporting** — performance has improved. Validate that recovery controls are sustained.")
    st.markdown("### Governance actions")
    st.dataframe(risks[["ID","Risk / action","Owner","Priority","Due","Status"]],hide_index=True,use_container_width=True)
    st.caption("All figures are fictional demonstration data. No production or employer data is used.")
elif page=="Operational governance":
    render_governance(ops)
elif page=="SLA & service trends":
    render_trends(performance)
else:
    render_risk_register(risks)
