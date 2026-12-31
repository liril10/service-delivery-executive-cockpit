"""Monthly SLA and KPI trends with accessible, high-contrast charts."""
import pandas as pd
import plotly.express as px
import streamlit as st

def layout(height=330):
 return dict(template="plotly_white",paper_bgcolor="#FFFFFF",plot_bgcolor="#FFFFFF",font=dict(family="Arial, sans-serif",color="#263B52",size=13),height=height,margin=dict(l=12,r=14,t=30,b=12),xaxis=dict(showgrid=False,linecolor="#C8D4E0",tickfont=dict(color="#344B63",size=12)),yaxis=dict(gridcolor="#E7EDF3",zeroline=False,tickfont=dict(color="#344B63",size=12)),legend=dict(font=dict(color="#263B52",size=12),bgcolor="#FFFFFF"),hovermode="x unified",hoverlabel=dict(bgcolor="#10263F",font_color="#FFFFFF"))

def render_trends(performance):
 st.markdown('<div class="eyebrow">PERFORMANCE / SIX-MONTH VIEW</div>',unsafe_allow_html=True)
 st.title("SLA & service trends")
 st.caption("Track service-level delivery, availability and major-incident movement over time.")
 month_order=list(performance["Month"].drop_duplicates());data=performance.copy();data["Month"]=pd.Categorical(data["Month"],categories=month_order,ordered=True);data=data.sort_values(["Month","Service"])
 latest_month=month_order[-1];previous_month=month_order[-2] if len(month_order)>1 else None;latest=data[data["Month"]==latest_month];previous=data[data["Month"]==previous_month] if previous_month else pd.DataFrame()
 avg_sla=latest["SLA Met (%)"].mean();avg_avail=latest["Availability (%)"].mean();incidents=int(latest["Major Incidents"].sum())
 sd=avg_sla-previous["SLA Met (%)"].mean() if not previous.empty else None;ad=avg_avail-previous["Availability (%)"].mean() if not previous.empty else None
 a,b,c=st.columns(3);a.metric(f"Average SLA · {latest_month}",f"{avg_sla:.1f}%",f"{sd:+.1f} pp vs prior month" if sd is not None else None);b.metric(f"Average availability · {latest_month}",f"{avg_avail:.2f}%",f"{ad:+.2f} pp vs prior month" if ad is not None else None);c.metric("Major incidents",incidents)
 st.markdown("### Service-level performance")
 selected=st.selectbox("Focus service",["All services"]+sorted(data["Service"].unique().tolist()))
 chart=data if selected=="All services" else data[data["Service"]==selected]
 palette={"Payments":"#B52E3A","Core Banking":"#087E78","Customer Data":"#2673A6","Reporting":"#D18A18"}
 left,right=st.columns(2,gap="large")
 with left:
  st.markdown("#### SLA achievement")
  fig=px.line(chart,x="Month",y="SLA Met (%)",color="Service",markers=True,category_orders={"Month":month_order},color_discrete_map=palette)
  fig.add_hline(y=95,line_dash="dash",line_color="#16804A",annotation_text="95% target",annotation_font_color="#12613C")
  fig.update_layout(**layout(),yaxis_title="SLA achievement (%)");fig.update_traces(line_width=3,marker_size=8)
  st.plotly_chart(fig,use_container_width=True,config={"displayModeBar":False,"responsive":True})
 with right:
  st.markdown("#### Availability")
  fig=px.line(chart,x="Month",y="Availability (%)",color="Service",markers=True,category_orders={"Month":month_order},color_discrete_map=palette)
  fig.add_hline(y=99.90,line_dash="dash",line_color="#16804A",annotation_text="99.90% target",annotation_font_color="#12613C")
  fig.update_layout(**layout(),yaxis_title="Availability (%)");fig.update_traces(line_width=3,marker_size=8)
  st.plotly_chart(fig,use_container_width=True,config={"displayModeBar":False,"responsive":True})
 st.markdown("### Major-incident movement")
 monthly=data.groupby("Month",observed=True,as_index=False)["Major Incidents"].sum()
 fig=px.bar(monthly,x="Month",y="Major Incidents",text="Major Incidents",category_orders={"Month":month_order},color_discrete_sequence=["#2673A6"])
 fig.update_layout(**layout(280),showlegend=False,yaxis_title="Incident count");fig.update_traces(textposition="outside",cliponaxis=False,textfont=dict(color="#263B52",size=13))
 st.plotly_chart(fig,use_container_width=True,config={"displayModeBar":False,"responsive":True})
 st.markdown("### Latest reporting period")
 st.dataframe(latest[["Service","Owner","Availability (%)","SLA Met (%)","Major Incidents"]],hide_index=True,use_container_width=True)
 st.markdown("### Service movement commentary")
 for service in sorted(data["Service"].unique()):
  rows=data[data["Service"]==service]
  if not previous_month: continue
  now=rows[rows["Month"]==latest_month]["SLA Met (%)"];prior=rows[rows["Month"]==previous_month]["SLA Met (%)"]
  if now.empty or prior.empty: continue
  move=float(now.iloc[0]-prior.iloc[0])
  if move<0: st.warning(f"**{service}** — SLA declined by {abs(move):.1f} percentage points.")
  elif move>0: st.success(f"**{service}** — SLA improved by {move:.1f} percentage points.")
  else: st.info(f"**{service}** — SLA was unchanged.")
 st.caption("Figures are calculated from synthetic monthly data. Trends are descriptive, not predictive.")
