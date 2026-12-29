"""Operational governance, incident explorer and risk register."""
import pandas as pd
import plotly.express as px
import streamlit as st
from data.governance_data import incident_register

def chart_layout(height=320):
 return dict(template="plotly_white",paper_bgcolor="#FFFFFF",plot_bgcolor="#FFFFFF",font=dict(family="Arial, sans-serif",color="#263B52",size=13),height=height,margin=dict(l=12,r=12,t=28,b=12),xaxis=dict(showgrid=False,linecolor="#C8D4E0",tickfont=dict(color="#344B63",size=12)),yaxis=dict(gridcolor="#E7EDF3",zeroline=False,tickfont=dict(color="#344B63",size=12)),legend=dict(font=dict(color="#263B52",size=12),bgcolor="#FFFFFF"),hoverlabel=dict(bgcolor="#10263F",font_color="#FFFFFF"))

def render_governance(snapshot):
 st.markdown('<div class="eyebrow">RUN OPERATIONS / WORKLOAD CONTROL</div>',unsafe_allow_html=True);st.title("Operational governance")
 st.caption("Understand demand, priority exposure and backlog health before they become service risks. All values are illustrative.")
 a,b,c,d=st.columns(4);a.metric("Open incidents",snapshot["open_incidents"]);b.metric("P1 / P2 incidents",snapshot["p1_p2"],delta="Leadership attention",delta_color="inverse");c.metric("Open backlog",snapshot["backlog"]);d.metric("Backlog over 7 days",snapshot["aged_over_7"],delta=f'{snapshot["aged_over_7"]/snapshot["backlog"]:.0%} of queue',delta_color="inverse")
 overview,explorer=st.tabs(["Workload overview","Incident explorer"])
 with overview:
  st.markdown("### Operational exposure");left,right=st.columns(2,gap="large")
  priorities=pd.DataFrame(snapshot["priorities"]);aging=pd.DataFrame(snapshot["aging"])
  with left:
   st.markdown("#### Incident priority mix")
   fig=px.pie(priorities,names="Priority",values="Count",hole=.60,color="Priority",color_discrete_map={"P1":"#B52E3A","P2":"#D97706","P3":"#2673A6","P4":"#8195A8"})
   fig.update_layout(**chart_layout(310),showlegend=True,legend_title_text="");fig.update_traces(textposition="inside",textinfo="percent+label",textfont=dict(color="#FFFFFF",size=13));st.plotly_chart(fig,use_container_width=True,config={"displayModeBar":False,"responsive":True})
  with right:
   st.markdown("#### Backlog ageing profile")
   fig=px.bar(aging,x="Age bucket",y="Items",text="Items",color="Age bucket",color_discrete_map={"0–2 days":"#087E78","3–7 days":"#397DA5","8–14 days":"#D49A32","15+ days":"#B52E3A"})
   fig.update_layout(**chart_layout(310),showlegend=False,yaxis_title="Open items");fig.update_traces(textposition="outside",cliponaxis=False,textfont=dict(color="#263B52",size=13));st.plotly_chart(fig,use_container_width=True,config={"displayModeBar":False,"responsive":True})
  st.markdown("### Team workload and control");st.dataframe(pd.DataFrame(snapshot["teams"]),hide_index=True,use_container_width=True)
  st.markdown("### Management read-out");st.warning("**Ageing backlog** — establish a named-owner burn-down plan, starting with the 15+ day queue. Record blockers and target dates.");st.info("**Priority demand** — review P1/P2 exposure alongside capacity, shift coverage and escalation readiness.")
 with explorer:
  st.markdown("### Incident workbench");st.caption("Filter the synthetic incident queue to demonstrate operational triage and drill-down.")
  df=incident_register()
  f1,f2,f3=st.columns(3)
  with f1: service=st.multiselect("Service",sorted(df["Service"].unique()),default=sorted(df["Service"].unique()))
  with f2: priority=st.multiselect("Priority",["P1","P2","P3","P4"],default=["P1","P2","P3","P4"])
  with f3: state=st.multiselect("Status",sorted(df["Status"].unique()),default=sorted(df["Status"].unique()))
  search=st.text_input("Search incident, summary or owner",placeholder="e.g. Payments, gateway, Data Control")
  view=df[df["Service"].isin(service)&df["Priority"].isin(priority)&df["Status"].isin(state)].copy()
  if search.strip():
   mask=view.astype(str).apply(lambda col:col.str.contains(search.strip(),case=False,na=False)).any(axis=1);view=view[mask]
  k1,k2,k3=st.columns(3);k1.metric("Matching incidents",len(view));k2.metric("P1 / P2 in view",int(view["Priority"].isin(["P1","P2"]).sum()));k3.metric("Older than 7 days",int(view["Age (days)"].gt(7).sum()))
  st.dataframe(view,hide_index=True,use_container_width=True)
  st.download_button("↓ Export filtered incidents (CSV)",view.to_csv(index=False).encode("utf-8"),"incident_workbench_demo.csv","text/csv")
 st.caption("All incident and workload records are fictional. No live ITSM integration is connected.")

def render_risk_register(risks):
 st.markdown('<div class="eyebrow">GOVERNANCE / ACCOUNTABILITY</div>',unsafe_allow_html=True);st.title("Risk & action register")
 st.caption("A single control point for delivery risks, accountable owners, due dates and progress.")
 a,b,c,d=st.columns(4);a.metric("Tracked actions",len(risks));b.metric("Critical / high",int(risks["Priority"].isin(["Critical","High"]).sum()));c.metric("In progress",int(risks["Status"].eq("In progress").sum()));d.metric("Open",int(risks["Status"].eq("Open").sum()))
 f1,f2=st.columns(2)
 with f1:priority=st.multiselect("Priority",["Critical","High","Medium"],default=["Critical","High","Medium"])
 with f2:status=st.multiselect("Status",sorted(risks["Status"].unique()),default=sorted(risks["Status"].unique()))
 search=st.text_input("Search actions or owners",placeholder="Type a service, action or owner…")
 filtered=risks[risks["Priority"].isin(priority)&risks["Status"].isin(status)].copy()
 if search.strip():
  mask=filtered.astype(str).apply(lambda col:col.str.contains(search.strip(),case=False,na=False)).any(axis=1);filtered=filtered[mask]
 st.caption(f"Showing {len(filtered)} of {len(risks)} actions");st.dataframe(filtered,hide_index=True,use_container_width=True)
 st.download_button("↓ Export action register (CSV)",filtered.to_csv(index=False).encode("utf-8"),"risk_action_register_demo.csv","text/csv")
 st.markdown("### Governance standards");a,b,c=st.columns(3);a.markdown("**01 · Ownership**\n\nEvery action has one accountable owner.");b.markdown("**02 · Time-bound**\n\nDue dates and priority drive review cadence.");c.markdown("**03 · Evidence**\n\nClosure requires evidence, not only a status update.")
 st.caption("Illustrative register only. Dates and owners are fictional.")
