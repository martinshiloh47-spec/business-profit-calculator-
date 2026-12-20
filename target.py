import math
import streamlit as st

st.set_page_config(page_title="Target Profit Planner", page_icon="💡", layout="wide")

# Temporary values from the group's mockup; connect to Calculator module later.

calculator = st.session_state.get("calculator_data", {})

SELLING_PRICE = calculator.get("selling_price", 100.00)

UNIT_COST = calculator.get("variable_cost", 50.00)

FIXED_EXPENSES = calculator.get("fixed_expenses", 10000.00)

CURRENT_EXPECTED_UNITS = calculator.get("expected_sales", 500)

st.markdown("""
<style>
.stApp { background:#fff; color:#171717; }
[data-testid="stHeader"] { background:transparent; }
.block-container {
    max-width:1650px; padding:3rem 4rem;
}
.page-title {
    color:#111; font-size:58px; line-height:1.15; font-weight:750;
    letter-spacing:-1.5px; margin:0 0 14px 0;
}
.page-subtitle { color:#777; font-size:22px; margin:0 0 58px 0; }

.st-key-input_card, .st-key-results_card {
    background:#f5f5f5; border-radius:30px; padding:40px 42px 36px;
    min-height:500px; box-sizing:border-box;
}
.st-key-input_card h3, .st-key-results_card h3 {
    color:#111; font-size:34px; font-weight:750; margin:0 0 20px; padding:0;
}
div[data-testid="stNumberInput"] label {
    color:#666 !important; font-size:22px !important;
}
div[data-testid="stNumberInput"] input {
    background:#fff !important; color:#222 !important;
    border:1px solid #eee !important; border-radius:28px !important;
    min-height:66px; font-size:22px !important;
}
div[data-testid="stNumberInput"] button { color:#555 !important; }

.section-caption { color:#777; font-size:21px; margin:38px 0 20px; }
.business-line, .result-line {
    display:flex; align-items:center; justify-content:space-between;
    gap:20px; padding:12px 0; color:#666; font-size:21px;
}
.business-line strong, .result-line strong {
    color:#222; font-weight:650; white-space:nowrap;
}
.results-heading { color:#111; font-size:34px; font-weight:750; margin:0 0 5px; }
.result-caption { color:#777; font-size:21px; margin-top:2px; }
.required-units {
    color:#315f91; font-size:54px; line-height:1.2;
    font-weight:500; margin:8px 0 18px;
}
.target-summary {
    background:#484848; color:#fff; border-radius:0 0 30px 30px;
    padding:27px 34px 30px; margin-top:-1px;
}
.target-summary-title { color:#fff; font-size:26px; font-weight:750; margin-bottom:12px; }
.target-summary-text { color:#eee; font-size:21px; line-height:1.5; margin:0; }
.note { color:#888; font-size:18px; margin-top:28px; }

@media (max-width:900px) {
    .block-container { padding:1.5rem; }
    .page-title { font-size:40px; }
    .page-subtitle { font-size:17px; margin-bottom:30px; }
    .st-key-input_card, .st-key-results_card { min-height:auto; padding:25px; }
    .st-key-input_card h3, .st-key-results_card h3, .results-heading { font-size:25px; }
    div[data-testid="stNumberInput"] label, .section-caption,
    .business-line, .result-line, .result-caption, .target-summary-text { font-size:16px; }
    .required-units { font-size:40px; }
    .target-summary-title { font-size:20px; }
}
</style>
""", unsafe_allow_html=True)

# This file contains the Target Profit Planner module only; navigation is omitted.
st.markdown("""
<div class="page-title">Target Profit Planner</div>
<div class="page-subtitle">
    Find out how much you need to sell to reach your desired goal.
</div>
""", unsafe_allow_html=True)

# Enlarged cards stay side by side and centered, in the same relative position.
_, left_column, right_column, _ = st.columns([0.45, 1.35, 1.35, 0.45], gap="large")

with left_column:
    with st.container(key="input_card"):
        st.markdown("<h3>Set your profit goal</h3>", unsafe_allow_html=True)
        target_profit = st.number_input(
            "Desired net profit (₱)", min_value=0.0,
            value=30000.0, step=1000.0, key="target_profit"
        )
        st.markdown(
            '<div class="section-caption">Based on your current calculator inputs</div>',
            unsafe_allow_html=True
        )
        st.markdown(f"""
        <div class="business-line"><span>Selling price</span><strong>₱{SELLING_PRICE:,.0f}</strong></div>
        <div class="business-line"><span>Unit cost</span><strong>₱{UNIT_COST:,.0f}</strong></div>
        <div class="business-line"><span>Fixed Expenses</span><strong>₱{FIXED_EXPENSES:,.0f}</strong></div>
        """, unsafe_allow_html=True)

contribution_margin = SELLING_PRICE - UNIT_COST

if contribution_margin <= 0:
    required_units = required_revenue = additional_units = None
    summary = (
        "The selling price must be greater than the unit cost to generate "
        "a positive contribution margin. Please review the business inputs."
    )
else:
    required_units = math.ceil((FIXED_EXPENSES + target_profit) / contribution_margin)
    required_revenue = required_units * SELLING_PRICE
    additional_units = max(0, required_units - CURRENT_EXPECTED_UNITS)
    if additional_units > 0:
        summary = (
            f"To reach your ₱{target_profit:,.0f} target profit, you need to "
            f"sell {required_units:,} units. This is {additional_units:,} "
            "units more than your current sales estimate."
        )
    else:
        summary = (
            f"Your current expected sales of {CURRENT_EXPECTED_UNITS:,} units "
            f"are enough to meet your ₱{target_profit:,.0f} target profit. "
            f"You need {required_units:,} units to reach the target."
        )

with right_column:
    with st.container(key="results_card"):
        st.markdown('<div class="results-heading">Your target results</div>', unsafe_allow_html=True)
        st.markdown('<div class="result-caption">Required sales quantity</div>', unsafe_allow_html=True)

        if required_units is None:
            units_display = revenue_display = additional_display = "N/A"
        else:
            units_display = f"{required_units:,} units"
            revenue_display = f"₱{required_revenue:,.0f}"
            additional_display = f"{additional_units:,} units"

        st.markdown(f'<div class="required-units">{units_display}</div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="result-line"><span>Required revenue</span><strong>{revenue_display}</strong></div>
        <div class="result-line"><span>Current expected units</span><strong>{CURRENT_EXPECTED_UNITS:,} units</strong></div>
        <div class="result-line"><span>Additional units needed</span><strong>{additional_display}</strong></div>
        """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="target-summary">
        <div class="target-summary-title">💡 Target Summary</div>
        <p class="target-summary-text">{summary}</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown(
    '<div class="note">Note: Results are estimates based on the business inputs shown. '
    'Actual profit may vary depending on actual costs and sales.</div>',
    unsafe_allow_html=True
