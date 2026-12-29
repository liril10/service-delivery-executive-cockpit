"""Operational governance and risk register views."""
import pandas as pd
import plotly.express as px
import streamlit as st


def render_governance(snapshot):
    st.markdown('<div class="eyebrow">Run operations / Workload control</div>', unsafe_allow_html=True)
    st.title("Operational governance")
    st.caption("A management view of incident demand, backlog health, priority exposure and team workload. Demonstration figures only.")
    a,b,c,d = st.columns(4)
    a.metric("Open incidents", snapshot["open_incidents"])
    b.metric("P1 / P2 incidents", snapshot["p1_p2"], delta="Requires active review", delta_color="inverse")
    c.metric("Open backlog", snapshot["backlog"])
    d.metric("Backlog over 7 days", snapshot["aged_over_7"], delta=f'{snapshot["aged_over_7"]/snapshot["backlog"]:.0%} of backlog', delta_color="inverse")
    st.markdown("### Workload and priority exposure")
    left,right = st.columns(2)
    priorities = pd.DataFrame(snapshot["priorities"])
    aging = pd.DataFrame(snapshot["aging"])
    with left:
        fig = px.bar(priorities, x="Priority", y="Count", text="Count", color="Priority",
                     color_discrete_map={"P1":"#B83B42","P2":"#D88737","P3":"#527DA8","P4":"#7C91A8"})
        fig.update_layout(template="plotly_white", height=320, showlegend=False, margin=dict(l=10,r=10,t=20,b=10), yaxis_title="Incident count")
        st.plotly_chart(fig, use_container_width=True)
    with right:
        fig = px.bar(aging, x="Age bucket", y="Items", text="Items", color="Age bucket",
                     color_discrete_sequence=["#2B8C72","#6A9DB8","#D4A044","#B85A5A"])
        fig.update_layout(template="plotly_white", height=320, showlegend=False, margin=dict(l=10,r=10,t=20,b=10), yaxis_title="Backlog items")
        st.plotly_chart(fig, use_container_width=True)
    st.markdown("### Team-level operational view")
    teams = pd.DataFrame(snapshot["teams"])
    st.dataframe(teams, hide_index=True, use_container_width=True)
    st.markdown("### Management interpretation")
    x,y = st.columns(2)
    with x:
        st.warning("Ageing backlog needs named ownership and a time-bound burn-down plan. Prioritise the 15+ day queue and validate blockers.")
    with y:
        st.info("P1/P2 demand should be reviewed alongside team capacity, shift coverage and escalation readiness. Avoid optimising volume at the expense of resolution quality.")
    st.caption("Team, incident and backlog figures are synthetic. They are not sourced from ServiceNow or any production platform.")


def render_risk_register(risks):
    st.markdown('<div class="eyebrow">Governance / Accountability</div>', unsafe_allow_html=True)
    st.title("Risk & action register")
    st.caption("A lightweight leadership control for tracking delivery risks, owners, due dates and follow-through.")
    a,b,c = st.columns(3)
    a.metric("Tracked actions", len(risks))
    b.metric("Critical / high", int(risks["Priority"].isin(["Critical","High"]).sum()))
    c.metric("In progress", int(risks["Status"].eq("In progress").sum()))
    st.markdown("### Leadership action log")
    priority = st.multiselect("Priority", ["Critical","High","Medium"], default=["Critical","High","Medium"])
    status = st.multiselect("Status", sorted(risks["Status"].unique()), default=sorted(risks["Status"].unique()))
    filtered = risks[risks["Priority"].isin(priority) & risks["Status"].isin(status)]
    st.dataframe(filtered, hide_index=True, use_container_width=True)
    st.markdown("### Governance expectations")
    st.markdown("- Every action has one accountable owner and a due date.\n- Critical and high-priority items are reviewed in the service governance forum.\n- Closure requires evidence, not only a status update.")
    st.caption("Illustrative register only. Dates and owners are fictional and should be replaced with approved inputs in a real deployment.")
