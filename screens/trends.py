"""Monthly SLA and KPI trends with consistent enterprise visual styling."""
import pandas as pd
import plotly.express as px
import streamlit as st

LAYOUT={"template":"plotly_white","paper_bgcolor":"rgba(0,0,0,0)","plot_bgcolor":"rgba(0,0,0,0)","font":{"family":"Inter, Arial","color":"#52647A","size":12},"margin":{"l":12,"r":15,"t":28,"b":12},"xaxis":{"showgrid":False,"linecolor":"#DCE4ED"},"yaxis":{"gridcolor":"#EDF1F5","zeroline":False},"hovermode":"x unified","hoverlabel":{"bgcolor":"#10243D","font_color":"white"}}

def render_trends(performance):
    st.markdown('<div class="eyebrow">PERFORMANCE / SIX-MONTH VIEW</div>',unsafe_allow_html=True)
    st.title("SLA & service trends")
    st.caption("Track service-level delivery, availability and major-incident movement over time.")
    month_order=list(performance["Month"].drop_duplicates())
    data=performance.copy()
    data["Month"]=pd.Categorical(data["Month"],categories=month_order,ordered=True)
    data=data.sort_values(["Month","Service"])
    latest_month=month_order[-1]
    previous_month=month_order[-2] if len(month_order)>1 else None
    latest=data[data["Month"]==latest_month]
    previous=data[data["Month"]==previous_month] if previous_month else pd.DataFrame()
    avg_sla=latest["SLA Met (%)"].mean()
    avg_avail=latest["Availability (%)"].mean()
    incidents=int(latest["Major Incidents"].sum())
    sla_delta=avg_sla-previous["SLA Met (%)"].mean() if not previous.empty else None
    avail_delta=avg_avail-previous["Availability (%)"].mean() if not previous.empty else None
    a,b,c=st.columns(3)
    a.metric(f"Average SLA · {latest_month}",f"{avg_sla:.1f}%",f"{sla_delta:+.1f} pp vs prior month" if sla_delta is not None else None,delta_color="normal")
    b.metric(f"Average availability · {latest_month}",f"{avg_avail:.2f}%",f"{avail_delta:+.2f} pp vs prior month" if avail_delta is not None else None,delta_color="normal")
    c.metric("Major incidents",incidents,help=f"Total major incidents recorded in {latest_month}.")
    st.markdown("### Service-level performance")
    selected=st.selectbox("Focus service",["All services"]+sorted(data["Service"].unique().tolist()),label_visibility="collapsed")
    chart=data if selected=="All services" else data[data["Service"]==selected]
    left,right=st.columns(2,gap="large")
    with left:
        st.markdown("#### SLA achievement")
        fig=px.line(chart,x="Month",y="SLA Met (%)",color="Service",markers=True,category_orders={"Month":month_order},color_discrete_sequence=["#087E80","#397DA5","#D49A3D","#6B78A8"])
        fig.add_hline(y=95,line_dash="dot",line_color="#16936F",annotation_text="95% target")
        fig.update_layout(**LAYOUT,height=340,yaxis_title="SLA achievement (%)",legend_title_text="")
        fig.update_traces(line_width=3,marker_size=7)
        st.plotly_chart(fig,use_container_width=True,config={"displayModeBar":False})
    with right:
        st.markdown("#### Availability")
        fig=px.line(chart,x="Month",y="Availability (%)",color="Service",markers=True,category_orders={"Month":month_order},color_discrete_sequence=["#087E80","#397DA5","#D49A3D","#6B78A8"])
        fig.add_hline(y=99.90,line_dash="dot",line_color="#16936F",annotation_text="99.90% target")
        fig.update_layout(**LAYOUT,height=340,yaxis_title="Availability (%)",legend_title_text="")
        fig.update_traces(line_width=3,marker_size=7)
        st.plotly_chart(fig,use_container_width=True,config={"displayModeBar":False})
    st.markdown("### Major-incident movement")
    monthly=data.groupby("Month",observed=True,as_index=False)["Major Incidents"].sum()
    fig=px.bar(monthly,x="Month",y="Major Incidents",text="Major Incidents",category_orders={"Month":month_order},color_discrete_sequence=["#397DA5"])
    fig.update_layout(**LAYOUT,height=280,showlegend=False,yaxis_title="Incident count")
    fig.update_traces(textposition="outside",cliponaxis=False)
    st.plotly_chart(fig,use_container_width=True,config={"displayModeBar":False})
    st.markdown("### Latest reporting period")
    comparison=latest[["Service","Owner","Availability (%)","SLA Met (%)","Major Incidents"]].copy()
    st.dataframe(comparison,hide_index=True,use_container_width=True)
    st.markdown("### Service movement commentary")
    for service in sorted(data["Service"].unique()):
        rows=data[data["Service"]==service]
        if not previous_month: continue
        now=rows[rows["Month"]==latest_month]["SLA Met (%)"]
        prior=rows[rows["Month"]==previous_month]["SLA Met (%)"]
        if now.empty or prior.empty: continue
        movement=float(now.iloc[0]-prior.iloc[0])
        if movement<0: st.warning(f"**{service}** · SLA declined by {abs(movement):.1f} percentage points.")
        elif movement>0: st.success(f"**{service}** · SLA improved by {movement:.1f} percentage points.")
        else: st.info(f"**{service}** · SLA was unchanged.")
    st.caption("Figures are calculated from synthetic monthly data. Trends are descriptive, not predictive.")
