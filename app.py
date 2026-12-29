"""Service Delivery Executive Cockpit — accessible enterprise portfolio demo."""
import streamlit as st
from data.demo_data import monthly_performance
from data.governance_data import operational_snapshot, risk_register
from services.scorecard import scorecard
from screens.trends import render_trends
from screens.governance import render_governance, render_risk_register

st.set_page_config(page_title="Service Delivery Executive Cockpit",page_icon="◈",layout="wide",initial_sidebar_state="collapsed")

st.markdown("""
<style>
:root{--ink:#15263B;--muted:#52647A;--navy:#10263F;--teal:#087E78;--line:#D8E1EA;--bg:#F4F7FA}
html,body,[class*="css"]{font-family:Inter,ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif;color:var(--ink)}
.stApp{background:var(--bg);color:var(--ink)}
.block-container{max-width:1500px;padding:1.15rem 2rem 3rem}
h1,h2,h3,h4,p,li,label{color:var(--ink)}
h1{font-size:2rem!important;font-weight:780!important;letter-spacing:-.035em}
h2{font-size:1.42rem!important;font-weight:750!important}
h3{font-size:1.12rem!important;font-weight:720!important}
[data-testid="stHeader"]{background:rgba(244,247,250,.96)}
[data-testid="stMetric"]{background:#fff!important;border:1px solid var(--line)!important;border-radius:14px!important;padding:17px 18px!important;box-shadow:0 3px 12px rgba(16,38,63,.055)!important;min-height:112px}
[data-testid="stMetricLabel"],[data-testid="stMetricLabel"] p{color:#52647A!important;font-weight:650!important;font-size:.82rem!important}
[data-testid="stMetricValue"],[data-testid="stMetricValue"] div{color:#10263F!important;font-weight:800!important}
[data-testid="stMetricDelta"]{font-weight:650!important}
[data-testid="stCaptionContainer"],[data-testid="stCaptionContainer"] p{color:#52647A!important;font-size:.86rem!important}
.stMarkdown p,.stMarkdown li{color:#263B52}
.eyebrow{font-size:.7rem;font-weight:850;letter-spacing:.15em;text-transform:uppercase;color:#35657E;margin:8px 0 6px}
.topbar{display:flex;align-items:center;justify-content:space-between;gap:14px;background:#fff;border:1px solid var(--line);border-radius:13px;padding:12px 16px;margin:0 0 18px;box-shadow:0 2px 8px rgba(16,38,63,.035)}
.brand{font-size:.84rem;font-weight:850;letter-spacing:.07em;color:#10263F}
.demo-tag{background:#E6F4F1;color:#075E58;border:1px solid #B9E0D9;border-radius:30px;padding:6px 11px;font-size:.69rem;font-weight:850;white-space:nowrap}
.hero{background:linear-gradient(112deg,#10263F 0%,#174C65 70%,#087E78 140%);border-radius:17px;padding:27px 30px;color:white;margin:0 0 20px;box-shadow:0 9px 24px rgba(16,38,63,.13)}
.hero h1{color:#fff!important;margin:0 0 6px!important;font-size:clamp(1.55rem,3vw,2.2rem)!important}
.hero p{color:#E4EEF5!important;margin:0!important;font-size:.96rem}
.service-card,.panel{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px 18px;margin:0 0 11px;box-shadow:0 3px 12px rgba(16,38,63,.045)}
.service-title{color:#152E49;font-weight:780;font-size:1rem}
.muted{color:#52647A!important;font-size:.82rem}
.status{font-size:.68rem;font-weight:900;letter-spacing:.08em;padding:5px 9px;border-radius:30px}
.status-green{background:#DDF3E6;color:#12633D}.status-amber{background:#FFF0CE;color:#805300}.status-red{background:#FBE3E3;color:#9C2929}
div[data-testid="stSelectbox"] label{color:#30465E!important;font-weight:700!important}
div[data-testid="stSelectbox"] div[data-baseweb="select"]>div{background:#fff!important;border:1px solid #C7D3DF!important;border-radius:10px!important;color:#15263B!important}
div[data-testid="stSelectbox"] div[data-baseweb="select"] span{color:#15263B!important}
div[data-testid="stDataFrame"]{border:1px solid var(--line);border-radius:12px;overflow:hidden;background:#fff}
.stPlotlyChart{background:#fff;border:1px solid var(--line);border-radius:14px;padding:7px;box-shadow:0 3px 12px rgba(16,38,63,.035)}
[data-testid="stAlert"]{border-radius:12px}
.stTabs [data-baseweb="tab-list"]{gap:8px}
.stTabs [data-baseweb="tab"]{color:#30465E;font-weight:700}
hr{border-color:var(--line)}
/* Mobile: stack all dashboard columns, keep text and charts full-width. */
@media(max-width:760px){
 .block-container{padding:.65rem .75rem 2.5rem}
 h1{font-size:1.55rem!important} h2{font-size:1.25rem!important}
 .hero{padding:20px 18px;border-radius:14px}
 .topbar{align-items:flex-start;flex-direction:column;padding:11px 13px}
 .demo-tag{white-space:normal}
 [data-testid="stHorizontalBlock"]{flex-wrap:wrap!important;gap:.65rem!important}
 [data-testid="stHorizontalBlock"]>[data-testid="column"]{flex:1 1 100%!important;width:100%!important;min-width:100%!important}
 [data-testid="stMetric"]{min-height:unset;padding:14px!important}
 .stPlotlyChart{padding:2px}
}
</style>
""",unsafe_allow_html=True)

performance=monthly_performance()
months=list(performance["Month"].drop_duplicates())
ops=operational_snapshot()
risks=risk_register()

st.markdown('<div class="topbar"><div class="brand">◈ &nbsp; SERVICE DELIVERY INTELLIGENCE</div><span class="demo-tag">DEMO WORKSPACE &nbsp;·&nbsp; SYNTHETIC DATA</span></div>',unsafe_allow_html=True)
pages=["Executive overview","Operational governance","SLA & service trends","Risk & action register"]
page=st.selectbox("WORKSPACE",pages,index=0,label_visibility="visible")

if page=="Executive overview":
 month=months[-1]; board=scorecard(performance,month); counts=board["Rating"].value_counts()
 green,amber,red=(int(counts.get(x,0)) for x in ["Green","Amber","Red"])
 st.markdown(f'<div class="eyebrow">LEADERSHIP / MONTHLY SERVICE REVIEW</div><div class="hero"><h1>Service delivery at a glance</h1><p>Service health, operational control and leadership priorities &nbsp;·&nbsp; Reporting period: {month}</p></div>',unsafe_allow_html=True)
 a,b,c,d=st.columns(4)
 a.metric("Services monitored",len(board));b.metric("Healthy services",green,delta="Green status");c.metric("Watch list",amber,delta="Amber status",delta_color="off");d.metric("Critical services",red,delta="Red status",delta_color="inverse")
 st.markdown("### Service portfolio health")
 st.caption("Each service inherits its worst rating across availability, SLA achievement and major incidents.")
 left,right=st.columns([1.15,1],gap="large")
 with left:
  for _,r in board.iterrows():
   status=str(r["Rating"]);key=status.lower()
   st.markdown(f'<div class="service-card"><div style="display:flex;justify-content:space-between;align-items:center;gap:8px"><span class="service-title">{r["Service"]}</span><span class="status status-{key}">{status.upper()}</span></div><div class="muted" style="margin:5px 0 12px">Accountable owner · {r["Owner"]}</div><div style="display:flex;gap:20px;flex-wrap:wrap;font-size:.86rem;color:#30465E"><span>Availability <b>{r["Availability (%)"]:.2f}%</b></span><span>SLA <b>{r["SLA Met (%)"]:.1f}%</b></span><span>Major incidents <b>{int(r["Major Incidents"])}</b></span></div></div>',unsafe_allow_html=True)
 with right:
  st.markdown("#### Operational pulse")
  x,y=st.columns(2);x.metric("Open incidents",ops["open_incidents"]);y.metric("Open backlog",ops["backlog"]);x.metric("P1 / P2",ops["p1_p2"],delta="Priority exposure",delta_color="inverse");y.metric("Backlog > 7 days",ops["aged_over_7"],delta=f'{ops["aged_over_7"]/ops["backlog"]:.0%} of queue',delta_color="inverse")
  st.markdown("#### Leadership priorities")
  st.warning("**Payments** — SLA and availability are below target. Review the recovery plan, repeat-incident drivers and accountable actions.")
  st.info("**Reporting** — performance has improved across the period. Validate that recovery controls are sustained.")
 st.markdown("### Governance actions")
 st.dataframe(risks[["ID","Risk / action","Owner","Priority","Due","Status"]],hide_index=True,use_container_width=True)
 st.caption("Fictional demonstration values. No production or employer data is used.")
elif page=="Operational governance": render_governance(ops)
elif page=="SLA & service trends": render_trends(performance)
else: render_risk_register(risks)
