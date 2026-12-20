import streamlit as st

st.set_page_config(
    page_title="Small Business Profit Calculator",
    page_icon="💎",
    layout="wide"
)

# REGISTER APPLICATION PAGES

calculator_page = st.Page(
    "calculator.py",
    title="Calculator",
    icon="🧮"
)

what_if_page = st.Page(
    "what_if.py",
    title="What-if Analysis",
    icon="📊"
)

target_page = st.Page(
    "target.py",
    title="Target Planner",
    icon="🎯"
)

summary_page = st.Page(
    "summary.py",
    title="Summary",
    icon="📈"
)

# NAVIGATION

page = st.navigation(
    [
        calculator_page,
        what_if_page,
        target_page,
        summary_page
    ],
    position="hidden"
)

# TOP NAVIGATION BAR

st.markdown("""
<style>
    .stApp {
        background: white;
    }

    [data-testid="stPageLink"] {
        background: #F5F5F5;
        border-radius: 20px;
        padding: 8px 12px;
    }

    [data-testid="stPageLink"]:hover {
        background: #DCEAFF;
    }
</style>
""", unsafe_allow_html=True)

nav1, nav2, nav3, nav4 = st.columns(4)

with nav1:
    st.page_link(calculator_page, label="Calculator")

with nav2:
    st.page_link(what_if_page, label="What-if Analysis")

with nav3:
    st.page_link(target_page, label="Target Planner")

with nav4:
    st.page_link(summary_page, label="Summary")

st.divider()

# DISPLAY CURRENT PAGE

page.run()
