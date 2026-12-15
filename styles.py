import streamlit as st

def apply_earth_green_theme():
    st.markdown("""
        <style>
        /* Khoảng cách tổng thể gọn gàng */
        .block-container {
            padding-top: 2.2rem;
            padding-bottom: 2.5rem;
            max-width: 1450px;
        }

        /* Header tiêu đề chính */
        .main-header {
            background: linear-gradient(135deg, #2E5A44 0%, #4A7C59 100%);
            padding: 1.5rem 2rem;
            border-radius: 14px;
            color: #FAF8F5;
            margin-bottom: 1.5rem;
            box-shadow: 0 4px 14px rgba(46, 90, 68, 0.12);
        }
        .main-header h1 {
            margin: 0;
            font-size: 1.85rem;
            font-weight: 700;
            color: #FAF8F5;
        }
        .main-header p {
            margin: 0.35rem 0 0 0;
            font-size: 0.95rem;
            color: #E3ECE5;
        }

        /* Thẻ Metric (KPI) */
        div[data-testid="stMetric"] {
            font-size: 1.45rem !important;
            background-color: #FFFFFF;
            border: 1px solid #E2DDD2;
            border-left: 4px solid #2E5A44;
            padding: 0.75rem 0.85rem;
            border-radius: 10px;
            box-shadow: 0 2px 6px rgba(43, 38, 35, 0.04);
        }
        div[data-testid="stMetric"] label {
            color: #6E655F !important;
            font-weight: 600;
        }

        /* Nút bấm chính (Primary Button) */
        .stButton > button[kind="primary"] {
            background-color: #2E5A44;
            border: none;
            color: #FAF8F5;
            border-radius: 8px;
            font-weight: 600;
            transition: all 0.2s ease;
        }
        .stButton > button[kind="primary"]:hover {
            background-color: #224433;
            box-shadow: 0 4px 10px rgba(46, 90, 68, 0.2);
        }

        /* Nút bấm phụ */
        .stButton > button[kind="secondary"], .stDownloadButton > button {
            border: 1px solid #C8BFA8;
            background-color: #FFFFFF;
            color: #3E362E;
            border-radius: 8px;
            font-weight: 500;
        }
        .stButton > button[kind="secondary"]:hover, .stDownloadButton > button:hover {
            border-color: #2E5A44;
            color: #2E5A44;
            background-color: #F4F7F4;
        }

        /* Khung kết quả AI Coach */
        .coach-box {
            background-color: #FFFFFF;
            border: 1px solid #DCD5C7;
            border-top: 4px solid #A47551;
            border-radius: 12px;
            padding: 1.4rem 1.6rem;
            margin-top: 1rem;
            box-shadow: 0 3px 10px rgba(43, 38, 35, 0.05);
        }

        /* Sidebar tinh tế */
        section[data-testid="stSidebar"] {
            border-right: 1px solid #E2DDD2;
        }
        </style>
    """, unsafe_allow_html=True)

def render_header():
    st.markdown("""
        <div class="main-header">
            <h1>🌿 GoalSaver AI — Personal Finance & Goal Coach (JPY ¥)</h1>
            <p>Disposable Cash-Flow Analytics • Vision Receipt OCR • Dynamic Knowledge Base Grounding</p>
        </div>
    """, unsafe_allow_html=True)