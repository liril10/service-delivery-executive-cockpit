"""Operational governance and risk register views."""
import pandas as pd
import plotly.express as px
import streamlit as st

CHART_LAYOUT={"template":"plotly_white","paper_bgcolor":"rgba(0,0,0,0)","plot_bgcolor":"rgba(0,0,0,0)","font":{"family":"Inter, Arial","color":"#52647A","size":12},"margin":{"l":12,"r":12,"t":28,"b":12},"xaxis":{"showgrid":False,"linecolor":"#DCE4ED"},"yaxis":{"gridcolor":"#EDF1F5","zeroline":False},"hoverlabel":{"bgcolor":"#10243D","font_color":"white"}}

def render_governance(snapshot):
    st.markdown('<div class="eyebrow">RUN OPERATIONS / WORKLOAD CONTROL</div>',unsafe_allow_html=True)
    st.title("Operational governance")
    st.caption("Understand demand, priority exposure and backlog health before they become service risks. All values are illustrative.")
    a,b,c,d=st.columns(4)
    a.metric("Open incidents",snapshot["open_incidents"])
    b.metric("P1 / P2 incidents",snapshot["p1_p2"],delta="Leadership attention",delta_color="inverse")
    c.metric("Open backlog",snapshot["backlog"])
    d.metric("Backlog over 7 days",snapshot["aged_over_7"],delta=f'{snapshot["aged_over_7"]/snapshot["backlog"]:.0%} of queue',delta_color="inverse")
    st.markdown("### Operational exposure")
    left,right=st.columns(2,gap="large")
    priorities=pd.DataFrame(snapshot["priorities"]); aging=pd.DataFrame(snapshot["aging"])
    with left:
        st.markdown("#### Incident priority mix")
        fig=px.pie(priorities,names="Priority",values="Count",hole=.62,color="Priority",color_discrete_map={"P1":"#B8404B","P2":"#E39A43","P3":"#397DA5","P4":"#91A6B9"})
        fig.update_layout(**CHART_LAYOUT,height=320,showlegend=True,legend_title_text="")
        fig.update_traces(textposition="inside",textinfo="percent+label",hole=.62)
        st.plotly_chart(fig,use_container_width=True,config={"displayModeBar":False})
    with right:
        st.markdown("#### Backlog ageing profile")
        fig=px.bar(aging,x="Age bucket",y="Items",text="Items",color="Age bucket",color_discrete_sequence=["#168A83","#5D9BB4","#D7A34C","#B94E53"])
        fig.update_layout(**CHART_LAYOUT,height=320,showlegend=False,yaxis_title="Open items")
        fig.update_traces(textposition="outside",cliponaxis=False)
        st.plotly_chart(fig,use_container_width=True,config={"displayModeBar":False})
    st.markdown("### Team workload and control")
    teams=pd.DataFrame(snapshot["teams"])
    st.dataframe(teams,hide_index=True,use_container_width=True)
    st.markdown("### Management read-out")
    x,y=st.columns(2,gap="large")
    with x: st.warning("**Ageing backlog** — establish a named-owner burn-down plan, starting with the 15+ day queue. Record blockers and target dates.")
    with y: st.info("**Priority demand** — review P1/P2 exposure alongside capacity, shift coverage and escalation readiness. Protect resolution quality as well as throughput.")
    st.caption("Team, incident and backlog figures are synthetic; they are not sourced from ServiceNow or any production platform.")

def render_risk_register(risks):
    st.markdown('<div class="eyebrow">GOVERNANCE / ACCOUNTABILITY</div>',unsafe_allow_html=True)
    st.title("Risk & action register")
    st.caption("A single control point for delivery risks, accountable owners, due dates and progress.")
    a,b,c,d=st.columns(4)
    a.metric("Tracked actions",len(risks))
    b.metric("Critical / high",int(risks["Priority"].isin(["Critical","High"]).sum()))
    c.metric("In progress",int(risks["Status"].eq("In progress").sum()))
    d.metric("Open",int(risks["Status"].eq("Open").sum()))
    st.markdown("### Action log")
    f1,f2,f3=st.columns([1,1,1.4])
    with f1: priority=st.multiselect("Priority",["Critical","High","Medium"],default=["Critical","High","Medium"])
    with f2: status=st.multiselect("Status",sorted(risks["Status"].unique()),default=sorted(risks["Status"].unique()))
    with f3: search=st.text_input("Find an action or owner",placeholder="Search keywords…")
    filtered=risks[risks["Priority"].isin(priority)&risks["Status"].isin(status)].copy()
    if search.strip():
        mask=filtered.astype(str).apply(lambda col:col.str.contains(search.strip(),case=False,na=False)).any(axis=1)
        filtered=filtered[mask]
    st.caption(f"Showing {len(filtered)} of {len(risks)} actions")
    st.dataframe(filtered,hide_index=True,use_container_width=True)
    st.markdown("### Governance standards")
    x,y,z=st.columns(3)
    x.markdown("**01 · Ownership**\n\nEvery action has one accountable owner.")
    y.markdown("**02 · Time-bound**\n\nDue dates and priority drive review cadence.")
    z.markdown("**03 · Evidence**\n\nClosure requires evidence, not only a status update.")
    st.caption("Illustrative register only. Dates and owners are fictional.")
