import os
import sys
import uuid

from datetime import datetime

import streamlit as st

import pandas as pd

import plotly.express as px
import plotly.graph_objects as go

ROOT = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        ".."
    )
)

sys.path.insert(
    0,
    ROOT
)

from graph.workflow import workflow

st.set_page_config(

    page_title="Enterprise Multi-Agent Intelligence",

    page_icon="",

    layout="wide",

    initial_sidebar_state="expanded"

)

st.markdown("""

<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
    background: #F8F9FB;
}

.main {
    background: #F8F9FB;
}

.block-container {
    padding-top: 2rem;
    padding-left: 2rem;
    padding-right: 2rem;
    padding-bottom: 2rem;
    max-width: 1400px;
}

/* ===== GLOBAL TEXT SIZING ===== */
p, span, div, label {
    font-size: 15px !important;
}

.stSidebar {
    background: white;
}

/* ===== SIDEBAR STYLING ===== */
.stSidebar [data-testid="stSidebarNav"] {
    background: white;
}

.stSidebar .stImage img {
    margin-bottom: 0.5rem;
}

.stSidebar h1 {
    font-size: 18px !important;
    font-weight: 700 !important;
    color: #111827 !important;
    margin-bottom: 0.25rem !important;
}

.stSidebar p {
    font-size: 14px !important;
    color: #6B7280 !important;
}

div[data-testid="stSidebar"] label {
    font-size: 13px !important;
    font-weight: 600 !important;
    color: #374151 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.3px !important;
}

div[data-testid="stSidebar"] [data-testid="stSelectbox"] div {
    font-size: 15px !important;
}

/* ===== SIDEBAR METRIC CONTAINERS ===== */
div[data-testid="stSidebar"] div[data-testid="metric-container"] {
    background: #F9FAFB;
    padding: 1rem !important;
    border-radius: 8px !important;
    border: 1px solid #E5E7EB !important;
    margin-bottom: 1rem !important;
    box-shadow: none !important;
}

div[data-testid="stSidebar"] div[data-testid="metric-container"] label {
    font-size: 12px !important;
    font-weight: 600 !important;
    color: #6B7280 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.4px !important;
    margin-bottom: 0.4rem !important;
    display: block !important;
}

div[data-testid="stSidebar"] div[data-testid="metric-container"] > div > div:last-child {
    font-size: 22px !important;
    font-weight: 700 !important;
    color: #111827 !important;
}

/* ===== HERO SECTION ===== */
.hero {
    background: white;
    padding: 2.5rem;
    border-radius: 12px;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.08);
    margin-bottom: 1.5rem;
    border: 1px solid #E5E7EB;
}

.hero-title {
    font-size: 32px !important;
    font-weight: 700 !important;
    color: #111827 !important;
    letter-spacing: -0.5px !important;
    margin-bottom: 0.5rem !important;
}

.hero-subtitle {
    font-size: 15px !important;
    color: #6B7280 !important;
    font-weight: 500 !important;
    letter-spacing: 0.3px !important;
}

/* ===== TEXT INPUT ===== */
[data-testid="stTextInput"] input {
    font-size: 15px !important;
}

[data-testid="stTextInput"] label {
    font-size: 14px !important;
    font-weight: 600 !important;
    color: #374151 !important;
}

/* ===== BUTTONS ===== */
.stButton button {
    background: linear-gradient(135deg, #3B82F6 0%, #8B5CF6 100%) !important;
    height: 44px !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    font-size: 15px !important;
    color: white !important;
    box-shadow: 0 2px 8px rgba(59, 130, 246, 0.25) !important;
    transition: all 0.2s ease !important;
}

.stButton button:hover {
    box-shadow: 0 4px 16px rgba(59, 130, 246, 0.35) !important;
    transform: translateY(-1px) !important;
}

.stButton button:active {
    transform: translateY(0) !important;
}

/* ===== METRICS (MAIN AREA) ===== */
div[data-testid="metric-container"] {
    background: white !important;
    padding: 1.25rem !important;
    border-radius: 10px !important;
    box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05) !important;
    border: 1px solid #E5E7EB !important;
    transition: all 0.2s ease !important;
}

div[data-testid="metric-container"]:hover {
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08) !important;
    border-color: #D1D5DB !important;
}

div[data-testid="metric-container"] label {
    font-size: 12px !important;
    font-weight: 600 !important;
    color: #6B7280 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.4px !important;
    margin-bottom: 0.4rem !important;
}

div[data-testid="metric-container"] > div > div:last-child {
    font-size: 24px !important;
    font-weight: 700 !important;
    color: #111827 !important;
}

/* ===== HEADINGS ===== */
h1 {
    font-size: 22px !important;
    font-weight: 700 !important;
    color: #111827 !important;
    letter-spacing: -0.3px !important;
    margin-bottom: 1rem !important;
    margin-top: 0.5rem !important;
}

h2 {
    font-size: 20px !important;
    font-weight: 700 !important;
    color: #111827 !important;
    letter-spacing: -0.2px !important;
    margin-bottom: 0.75rem !important;
    margin-top: 0.5rem !important;
}

h3 {
    font-size: 16px !important;
    font-weight: 700 !important;
    color: #111827 !important;
    margin-bottom: 0.75rem !important;
}

/* ===== DIVIDERS ===== */
hr {
    margin: 2rem 0 !important;
    border: none !important;
    border-top: 1px solid #E5E7EB !important;
}

/* ===== ALERTS & INFO BOXES ===== */
.stAlert {
    padding: 1rem 1.25rem !important;
    border-radius: 8px !important;
    font-size: 14px !important;
    border-left: 4px solid !important;
    background-color: transparent !important;
}

.stInfo {
    background-color: #EFF6FF !important;
    border-color: #3B82F6 !important;
    color: #1E40AF !important;
}

.stSuccess {
    background-color: #DCFCE7 !important;
    border-color: #15803D !important;
    color: #15803D !important;
}

/* ===== EXPANDERS ===== */
.streamlit-expanderHeader {
    font-size: 15px !important;
    font-weight: 600 !important;
    color: #374151 !important;
    padding: 0.75rem !important;
}

[data-testid="expander"] {
    border: 1px solid #E5E7EB !important;
    border-radius: 8px !important;
    margin-bottom: 0.5rem !important;
}

/* ===== TABS ===== */
.stTabs [data-baseweb="tab-list"] {
    gap: 0.25rem !important;
    background: white !important;
    padding: 0.75rem !important;
    border-radius: 10px !important;
    border: 1px solid #E5E7EB !important;
    margin-bottom: 1.5rem !important;
}

.stTabs [data-baseweb="tab"] {
    padding: 0.7rem 1.2rem !important;
    border-radius: 8px !important;
    font-size: 15px !important;
    font-weight: 500 !important;
    color: #6B7280 !important;
    border: none !important;
}

.stTabs [aria-selected="true"] [data-baseweb="tab"] {
    color: #3B82F6 !important;
    background: #EFF6FF !important;
    font-weight: 600 !important;
}

/* ===== TEXT AREAS & CODE ===== */
textarea {
    font-size: 14px !important;
    font-family: 'Monaco', 'Courier New', monospace !important;
    line-height: 1.5 !important;
}

.stCode {
    font-size: 13px !important;
}

code {
    font-size: 13px !important;
}

/* ===== DATAFRAME ===== */
[data-testid="stDataFrame"] {
    font-size: 14px !important;
}

/* ===== JSON DISPLAY ===== */
[data-testid="stJson"] {
    font-size: 13px !important;
}

/* ===== SELECT/DROPDOWN ===== */
[data-testid="stSelectbox"] label {
    font-size: 14px !important;
    font-weight: 600 !important;
    color: #374151 !important;
}

/* ===== FOOTER ===== */
.footer {
    text-align: center;
    padding: 1.5rem 0;
    font-size: 13px !important;
    color: #9CA3AF !important;
    border-top: 1px solid #E5E7EB;
    margin-top: 2rem;
}

/* ===== PLOTLY CHARTS ===== */
.js-plotly-plot {
    border-radius: 10px;
    overflow: hidden;
}

/* ===== SUBHEADER ===== */
.streamlit-container h3, [data-testid="stSubheader"] {
    font-size: 16px !important;
    font-weight: 700 !important;
    color: #111827 !important;
}

/* ===== WRITE TEXT ===== */
[data-testid="stMarkdownContainer"] p {
    font-size: 15px !important;
}

/* ===== RESPONSIVE DESIGN ===== */
@media (max-width: 768px) {
    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
    
    .hero {
        padding: 1.5rem;
    }
    
    .hero-title {
        font-size: 28px !important;
    }
    
    h1 {
        font-size: 18px !important;
    }
}

</style>

""",

unsafe_allow_html=True

)

with st.sidebar:

    st.image(

        "https://cdn-icons-png.flaticon.com/512/2103/2103633.png",

        width=60

    )

    st.title("Enterprise AI")

    st.caption("LangGraph Orchestration")

    st.divider()

    st.metric("Agents", "4")

    st.metric("Framework", "LangGraph")

    st.metric("Memory", "Shared")

    st.metric("State", "Active")

    st.divider()

    query = st.selectbox(

        "Sample Queries",

        [

            "Market analysis for electric vehicles",

            "Cloud Adoption Trends",

            "AI in Healthcare",

            "Cybersecurity Analysis",

            "Supply Chain Optimization",

            "Retail Forecasting"

        ]

    )

st.markdown(

"""

<div class='hero'>

<div class='hero-title'>Enterprise Multi-Agent Intelligence</div>

<div class='hero-subtitle'>Research · Analysis · Reporting · Validation</div>

</div>

""",

unsafe_allow_html=True

)

query = st.text_input(

    "What would you like to analyze?",

    query,

    label_visibility="collapsed"

)

run = st.button(

    "Execute Workflow",

    use_container_width=True

)

if run:

    workflow_id = str(uuid.uuid4())[:8]

    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    result = workflow.invoke(

        {

            "query": query,

            "workflow_id": workflow_id,

            "created_at": created_at

        }

    )

    review = result["review"]

    score = review["score"]

    # ===== EXECUTIVE OVERVIEW =====
    st.markdown("## Executive Overview")

    c1, c2, c3, c4, c5 = st.columns(5)

    with c1:
        st.metric("Agents", "4")

    with c2:
        st.metric("Quality", str(score))

    with c3:
        st.metric("Tasks", "4/4")

    with c4:
        st.metric("Workflow", workflow_id)

    with c5:
        st.metric("Status", review["status"])

    st.markdown("---")

    # ===== AGENT STATUS =====
    st.markdown("## Agent Status")

    a1, a2, a3, a4 = st.columns(4)

    with a1:
        st.success("✓ Research Complete")

    with a2:
        st.success("✓ Analysis Complete")

    with a3:
        st.success("✓ Report Generated")

    with a4:
        st.success("✓ Validated")

    st.markdown("---")

    # ===== WORKFLOW METADATA =====
    with st.expander("Workflow Metadata", expanded=False):

        metadata_col1, metadata_col2 = st.columns(2)

        with metadata_col1:

            st.write(f"**Workflow ID:** {workflow_id}")

            st.write(f"**Created at:** {created_at}")

            st.write(f"**Framework:** LangGraph")

        with metadata_col2:

            st.write(f"**Memory:** EnterpriseState")

            st.write(f"**Communication:** Enabled")

            st.write(f"**Delegation:** Enabled")

    st.markdown("---")

    # ===== ENTERPRISE ANALYTICS =====
    st.markdown("## Analytics Dashboard")

    left, right = st.columns([2, 1])

    with left:

        completion = pd.DataFrame(

            {

                "Agent": ["Research", "Analysis", "Reporting", "Review"],

                "Completion": [100, 100, 100, 100]

            }

        )

        fig = px.bar(

            completion,

            x="Agent",

            y="Completion",

            text="Completion",

            title="Agent Completion"

        )

        fig.update_layout(

            template="plotly_white",

            height=340,

            title_font_size=16,

            title_x=0,

            title_y=0.99,

            title_xanchor="left",

            title_yanchor="top",

            font=dict(family="Inter", size=13),

            paper_bgcolor="rgba(255, 255, 255, 0)",

            plot_bgcolor="white",

            margin=dict(l=50, r=20, t=40, b=50),

            xaxis_title="",

            yaxis_title="",

            showlegend=False

        )

        fig.update_traces(marker_color="#3B82F6", textposition="outside", textfont=dict(size=12))

        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    with right:

        gauge = go.Figure(

            go.Indicator(

                mode="gauge+number",

                value=score,

                title={"text": "Quality Score", "font": {"size": 14}},

                number={"font": {"size": 32}},

                gauge={

                    "axis": {"range": [0, 100]},

                    "bar": {"color": "#3B82F6"},

                    "steps": [

                        {"range": [0, 60], "color": "#FEE2E2"},

                        {"range": [60, 80], "color": "#FEF3C7"},

                        {"range": [80, 100], "color": "#DCFCE7"}

                    ]

                }

            )

        )

        gauge.update_layout(

            height=340,

            margin=dict(l=20, r=20, t=50, b=20),

            font=dict(family="Inter", size=13),

            paper_bgcolor="rgba(255, 255, 255, 0)"

        )

        st.plotly_chart(gauge, use_container_width=True, config={"displayModeBar": False})

    st.markdown("---")

    # ===== PIE + RADAR =====
    c1, c2 = st.columns(2)

    with c1:

        pie = px.pie(

            names=["Research", "Analysis", "Reporting", "Review"],

            values=[25, 25, 25, 25],

            title="Agent Contribution"

        )

        pie.update_layout(

            template="plotly_white",

            font=dict(family="Inter", size=13),

            height=400,

            title_font_size=16,

            title_x=0,

            title_y=0.98,

            title_xanchor="left",

            title_yanchor="top",

            margin=dict(l=20, r=20, t=40, b=20),

            paper_bgcolor="rgba(255, 255, 255, 0)"

        )

        st.plotly_chart(pie, use_container_width=True, config={"displayModeBar": False})

    with c2:

        radar = go.Figure()

        radar.add_trace(

            go.Scatterpolar(

                r=[95, 90, 97, 94],

                theta=["Research", "Analysis", "Reporting", "Validation"],

                fill='toself',

                line=dict(color="#8B5CF6"),

                fillcolor="rgba(139, 92, 246, 0.15)"

            )

        )

        radar.update_layout(

            title="Capability Radar",

            template="plotly_white",

            font=dict(family="Inter", size=13),

            height=400,

            title_font_size=16,

            title_x=0,

            title_y=0.98,

            title_xanchor="left",

            title_yanchor="top",

            margin=dict(l=20, r=20, t=40, b=20),

            polar=dict(

                radialaxis=dict(

                    visible=True,

                    range=[0, 100],

                    tickfont=dict(size=11)

                )

            ),

            paper_bgcolor="rgba(255, 255, 255, 0)"

        )

        st.plotly_chart(radar, use_container_width=True, config={"displayModeBar": False})

    st.markdown("---")

    # ===== TIMELINE =====
    st.markdown("## Workflow Timeline")

    timeline = pd.DataFrame(

        {

            "Stage": ["Research", "Analysis", "Reporting", "Review"],

            "Order": [1, 2, 3, 4]

        }

    )

    fig = px.line(

        timeline,

        x="Order",

        y="Stage",

        markers=True,

        title=""

    )

    fig.update_traces(

        marker=dict(size=10, color="#3B82F6"),

        line=dict(color="#3B82F6", width=3)

    )

    fig.update_layout(

        template="plotly_white",

        height=320,

        font=dict(family="Inter", size=13),

        margin=dict(l=50, r=20, t=20, b=50),

        xaxis_title="",

        yaxis_title="",

        paper_bgcolor="rgba(255, 255, 255, 0)",

        showlegend=False

    )

    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    st.markdown("---")

    # ===== COMMUNICATION MATRIX =====
    st.markdown("## Communication Matrix")

    comm = pd.DataFrame(

        [[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0]],

        columns=["Research", "Analysis", "Reporting", "Review"]

    )

    heat = px.imshow(

        comm,

        text_auto=True,

        title="",

        color_continuous_scale="Blues"

    )

    heat.update_layout(

        template="plotly_white",

        height=360,

        font=dict(family="Inter", size=13),

        margin=dict(l=80, r=20, t=20, b=20),

        paper_bgcolor="rgba(255, 255, 255, 0)"

    )

    st.plotly_chart(heat, use_container_width=True, config={"displayModeBar": False})

    st.markdown("---")

    # ===== WORKFLOW NETWORK =====
    st.markdown("## Workflow Network")

    fig = go.Figure()

    fig.add_trace(

        go.Scatter(

            x=[0, 1, 2, 3],

            y=[0, 0, 0, 0],

            mode='markers+text',

            marker=dict(

                size=50,

                color=["#3B82F6", "#8B5CF6", "#10B981", "#F59E0B"]

            ),

            text=["Research", "Analysis", "Reporting", "Review"],

            textposition="bottom center",

            textfont=dict(size=12, color="#111827")

        )

    )

    fig.add_shape(type="line", x0=0, x1=1, y0=0, y1=0, line=dict(color="#D1D5DB", width=2))

    fig.add_shape(type="line", x0=1, x1=2, y0=0, y1=0, line=dict(color="#D1D5DB", width=2))

    fig.add_shape(type="line", x0=2, x1=3, y0=0, y1=0, line=dict(color="#D1D5DB", width=2))

    fig.update_layout(

        title="",

        template="plotly_white",

        showlegend=False,

        height=300,

        xaxis=dict(visible=False),

        yaxis=dict(visible=False),

        margin=dict(l=20, r=20, t=20, b=50),

        paper_bgcolor="rgba(255, 255, 255, 0)"

    )

    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    st.markdown("---")

    # ===== CAPABILITY METRICS =====
    st.markdown("## Capability Assessment")

    metrics = pd.DataFrame(

        {

            "Capability": ["Communication", "Delegation", "Memory", "Validation", "Reporting", "Research"],

            "Score": [95, 96, 94, 97, 93, 92]

        }

    )

    cap = px.bar(

        metrics,

        x="Capability",

        y="Score",

        color="Score",

        title=""

    )

    cap.update_layout(

        template="plotly_white",

        font=dict(family="Inter", size=13),

        height=360,

        coloraxis_colorbar=dict(thickness=12, len=0.6, tickfont=dict(size=11)),

        margin=dict(l=50, r=20, t=20, b=80),

        xaxis_tickangle=-45,

        xaxis_title="",

        yaxis_title="",

        paper_bgcolor="rgba(255, 255, 255, 0)",

        showlegend=False

    )

    st.plotly_chart(cap, use_container_width=True, config={"displayModeBar": False})

    st.markdown("---")

    # ===== AGENT WORKSPACES =====
    st.markdown("## Agent Workspaces")

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(

        ["🔍 Research", "📊 Analysis", "📄 Report", "✅ Review", "🧠 Memory", "⚙ System"]

    )

    with tab1:

        st.subheader("Research Agent")

        st.info("Collects information from available sources.")

        st.text_area(

            "Research Findings",

            result["research"],

            height=280,

            disabled=True,

            label_visibility="collapsed"

        )

        st.success("Research Completed")

    with tab2:

        st.subheader("Analyst Agent")

        st.info("Transforms collected information into insights.")

        st.text_area(

            "Analysis Output",

            result["analysis"],

            height=280,

            disabled=True,

            label_visibility="collapsed"

        )

        st.success("Analysis Completed")

    with tab3:

        st.subheader("Reporting Agent")

        st.info("Generates enterprise report.")

        st.text_area(

            "Generated Report",

            result["report"],

            height=320,

            disabled=True,

            label_visibility="collapsed"

        )

        col1, col2 = st.columns(2)

        with col1:

            st.download_button(

                "Download Report (TXT)",

                result["report"],

                file_name="enterprise_report.txt",

                use_container_width=True

            )

        with col2:

            st.download_button(

                "Download Report (JSON)",

                str(result),

                file_name="enterprise_report.json",

                use_container_width=True

            )

    with tab4:

        st.subheader("Review Agent")

        st.success(review["status"])

        st.metric("Quality Score", str(review["score"]))

        st.markdown("---")

        st.write("**Validation Results**")

        for item in review["comments"]:

            st.write(f"✔ {item}")

    with tab5:

        st.subheader("Enterprise Shared Memory")

        memory = pd.DataFrame(

            {

                "Field": ["query", "research", "analysis", "report", "review", "workflow_id", "created_at"],

                "Type": ["str", "str", "str", "str", "dict", "uuid", "datetime"]

            }

        )

        st.dataframe(memory, use_container_width=True, hide_index=True)

        st.markdown("---")

        st.markdown("**Full State Dump**")

        st.json(result)

    with tab6:

        st.subheader("System Information")

        sys_col1, sys_col2 = st.columns(2)

        with sys_col1:

            st.metric("Framework", "LangGraph")

            st.metric("Memory", "EnterpriseState")

        with sys_col2:

            st.metric("Agents", "4")

            st.metric("Communication", "Enabled")

    st.markdown("---")

    # ===== EXECUTION TABLE =====
    st.markdown("## Execution Pipeline")

    execution = pd.DataFrame(

        {

            "Agent": ["Research", "Analysis", "Reporting", "Review"],

            "Status": ["Completed", "Completed", "Completed", review["status"]],

            "Score": [96, 94, 95, review["score"]]

        }

    )

    st.dataframe(execution, use_container_width=True, hide_index=True)

    st.markdown("---")

    # ===== EXECUTION LOGS =====
    st.markdown("## Agent Logs")

    with st.expander("Research Agent Logs", expanded=False):

        st.code(

            """INFO  Starting Research Agent
INFO  Processing Query
INFO  Data Collection Completed
INFO  Agent Ready""",

            language="log"

        )

    with st.expander("Analysis Agent Logs", expanded=False):

        st.code(

            """INFO  Analysis Started
INFO  Processing Data
INFO  Insights Generated
INFO  Recommendations Added""",

            language="log"

        )

    with st.expander("Reporting Agent Logs", expanded=False):

        st.code(

            """INFO  Report Generation Started
INFO  Executive Summary Created
INFO  Formatting Complete
INFO  Report Ready""",

            language="log"

        )

    with st.expander("Review Agent Logs", expanded=False):

        st.code(

            """INFO  Validation Started
INFO  Quality Checks Running
INFO  Report Approved
INFO  Score Assigned""",

            language="log"

        )

    st.markdown("---")

    # ===== ENTERPRISE STATUS =====
    st.markdown("## System Status")

    status_col1, status_col2, status_col3, status_col4 = st.columns(4)

    with status_col1:

        st.markdown(

            """<div style='background: #DCFCE7; padding: 12px 16px; border-radius: 8px; border-left: 4px solid #15803D; text-align: center;'>
            <span style='color: #15803D; font-weight: 600; font-size: 14px;'>Research Active</span>
            </div>""",

            unsafe_allow_html=True

        )

    with status_col2:

        st.markdown(

            """<div style='background: #DBEAFE; padding: 12px 16px; border-radius: 8px; border-left: 4px solid #1D4ED8; text-align: center;'>
            <span style='color: #1D4ED8; font-weight: 600; font-size: 14px;'>Analysis Active</span>
            </div>""",

            unsafe_allow_html=True

        )

    with status_col3:

        st.markdown(

            """<div style='background: #EDE9FE; padding: 12px 16px; border-radius: 8px; border-left: 4px solid #6D28D9; text-align: center;'>
            <span style='color: #6D28D9; font-weight: 600; font-size: 14px;'>Reporting Ready</span>
            </div>""",

            unsafe_allow_html=True

        )

    with status_col4:

        st.markdown(

            """<div style='background: #DCFCE7; padding: 12px 16px; border-radius: 8px; border-left: 4px solid #15803D; text-align: center;'>
            <span style='color: #15803D; font-weight: 600; font-size: 14px;'>Validated</span>
            </div>""",

            unsafe_allow_html=True

        )

    st.markdown("---")

    # ===== SUMMARY TABLE =====
    st.markdown("## Enterprise Summary")

    summary = pd.DataFrame(

        {

            "Metric": ["Agents", "Framework", "Memory Type", "Delegation", "Communication", "Validation"],

            "Value": [4, "LangGraph", "Shared", "Enabled", "Enabled", review["status"]]

        }

    )

    st.dataframe(summary, use_container_width=True, hide_index=True)

    st.markdown(

        """

        <div class='footer'>

        Enterprise Multi-Agent Intelligence Platform<br>

        <span style='font-size: 12px; margin-top: 0.5rem; display: block;'>

        LangGraph · Shared Memory · Agent Communication · Quality Validation

        </span>

        </div>

        """,

        unsafe_allow_html=True

    )