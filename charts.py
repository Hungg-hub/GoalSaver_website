import plotly.graph_objects as go
import plotly.express as px

def build_trajectory_chart(days_axis, current_pace_line, simulated_pace_line, target_line, wants_cut_pct):
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=days_axis,
        y=current_pace_line,
        mode="lines",
        name="Current Pace",
        line=dict(dash="dash", color="#C98A4B", width=2.5)  # Vàng đất (Ochre)
    ))

    fig.add_trace(go.Scatter(
        x=days_axis,
        y=simulated_pace_line,
        mode="lines+markers",
        name=f"With {wants_cut_pct}% Wants Cut",
        line=dict(color="#2E5A44", width=3),               # Xanh lá đậm (Forest Green)
        marker=dict(size=6, color="#2E5A44")
    ))

    fig.add_trace(go.Scatter(
        x=days_axis,
        y=target_line,
        mode="lines",
        name="Target Goal",
        line=dict(color="#B85042", width=2, dash="dot")    # Đỏ đất (Terracotta)
    ))

    fig.update_layout(
        title=dict(
            text="Projected Savings Trajectory to Deadline (JPY)",
            font=dict(size=15, color="#2B2623")
        ),
        xaxis_title="Days From Today",
        yaxis_title="Cumulative Savings (¥)",
        height=390,
        margin=dict(l=20, r=20, t=45, b=20),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#2B2623"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        xaxis=dict(gridcolor="#EFECE6", zerolinecolor="#DCD5C7"),
        yaxis=dict(gridcolor="#EFECE6", zerolinecolor="#DCD5C7")
    )
    return fig

def build_category_bar_chart(df):
    cat_df = df.groupby(["Category", "Type"], as_index=False)["Amount (JPY)"].sum()
    fig = px.bar(
        cat_df,
        x="Category",
        y="Amount (JPY)",
        color="Type",
        color_discrete_map={
            "Needs": "#4A7C59",   # Xanh lá xô thơm (Sage Green)
            "Wants": "#C98A4B"    # Nâu đất ấm (Warm Ochre)
        },
        barmode="group"
    )
    fig.update_layout(
        title=dict(text="Spending by Category", font=dict(size=14, color="#2B2623")),
        xaxis_title="",
        yaxis_title="Amount (¥)",
        height=260,
        margin=dict(l=10, r=10, t=35, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#2B2623"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        xaxis=dict(gridcolor="#EFECE6"),
        yaxis=dict(gridcolor="#EFECE6")
    )
    return fig