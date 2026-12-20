import math
import streamlit as st

# ---------------------------------------------------------
# SUMMARY PAGE
# This file displays results from the Calculator,
# What-if Analysis, and Target Profit Planner.
#
# IMPORTANT:
# Keep this page in the SAME Streamlit app/session as the
# three input sections. The input sections should save values
# using the session_state keys listed in get_inputs().
# ---------------------------------------------------------

st.set_page_config(
    page_title="Small Business Profit | Summary",
    page_icon="ðŸ“Š",
    layout="wide",
)

# ---------- Page styling ----------
st.markdown(
    """
    <style>
        .stApp {
            background: #f6f8fc;
        }
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2.5rem;
            max-width: 1250px;
        }
        .main-title {
            color: #172b4d;
            font-size: 2rem;
            font-weight: 750;
            margin-bottom: 0.15rem;
        }
        .subtitle {
            color: #68778d;
            font-size: 0.95rem;
            margin-bottom: 1.4rem;
        }
        .section-title {
            color: #172b4d;
            font-size: 1.15rem;
            font-weight: 700;
            margin: 1.1rem 0 0.65rem 0;
        }
        .metric-card {
            background: #ffffff;
            border: 1px solid #e6ebf2;
            border-radius: 13px;
            padding: 18px 19px;
            min-height: 112px;
            box-shadow: 0 2px 8px rgba(31, 50, 81, 0.04);
        }
        .metric-label {
            color: #68778d;
            font-size: 0.83rem;
            margin-bottom: 7px;
        }
        .metric-value {
            color: #172b4d;
            font-size: 1.55rem;
            font-weight: 750;
            line-height: 1.2;
        }
        .metric-note {
            color: #8793a5;
            font-size: 0.78rem;
            margin-top: 6px;
        }
        .info-card {
            background: #ffffff;
            border: 1px solid #e6ebf2;
            border-radius: 13px;
            padding: 17px 19px;
            box-shadow: 0 2px 8px rgba(31, 50, 81, 0.035);
        }
        .positive { color: #13845b; font-weight: 700; }
        .negative { color: #c43d4b; font-weight: 700; }
        div[data-testid="stDataFrame"] {
            border: 1px solid #e6ebf2;
            border-radius: 10px;
            overflow: hidden;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------- Helpers ----------
def money(value):
    return f"â‚±{value:,.2f}"


def safe_number(key, default=0.0):
    """Read a numeric value from Streamlit session state safely."""
    value = st.session_state.get(key, default)
    try:
        return float(value)
    except (TypeError, ValueError):
        return float(default)


def safe_units(key, default=0):
    return max(0, int(round(safe_number(key, default))))


def calculate_profit(price, variable_cost, fixed_cost, units):
    revenue = price * units
    total_variable_cost = variable_cost * units
    total_expenses = total_variable_cost + fixed_cost
    profit = revenue - total_expenses
    contribution = price - variable_cost

    if revenue > 0:
        margin = (profit / revenue) * 100
    else:
        margin = 0.0

    if contribution > 0:
        break_even_units = math.ceil(fixed_cost / contribution)
    else:
        break_even_units = None

    return {
        "revenue": revenue,
        "variable_cost": total_variable_cost,
        "fixed_cost": fixed_cost,
        "total_expenses": total_expenses,
        "profit": profit,
        "margin": margin,
        "break_even_units": break_even_units,
        "contribution": contribution,
    }


def metric_card(label, value, note=""):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------- Read values entered in the other sections ----------
# Calculator keys
selling_price = safe_number("selling_price", 100)
variable_cost = safe_number("variable_cost", 50)
fixed_expenses = safe_number("fixed_expenses", 10000)
expected_sales = safe_units("expected_sales", 500)

# What-if Analysis keys
whatif_price = safe_number("whatif_selling_price", 110)
whatif_variable_cost = safe_number("whatif_variable_cost", 55)
whatif_fixed_expenses = safe_number("whatif_fixed_expenses", 10000)
whatif_sales = safe_units("whatif_expected_sales", 500)

# Target Profit Planner key
target_profit = safe_number("target_profit", 30000)

# Calculate results
current = calculate_profit(
    selling_price, variable_cost, fixed_expenses, expected_sales
)
whatif = calculate_profit(
    whatif_price, whatif_variable_cost, whatif_fixed_expenses, whatif_sales
)

profit_difference = whatif["profit"] - current["profit"]
if whatif["profit"] > current["profit"]:
    comparison_text = "Higher than current profit"
elif whatif["profit"] < current["profit"]:
    comparison_text = "Lower than current profit"
else:
    comparison_text = "Same as current profit"

target_contribution = selling_price - variable_cost
if target_contribution > 0:
    required_units = math.ceil((fixed_expenses + target_profit) / target_contribution)
    additional_units = max(0, required_units - expected_sales)
    required_revenue = required_units * selling_price
    target_possible = True
else:
    required_units = None
    additional_units = None
    required_revenue = None
    target_possible = False


# ---------- Header ----------
st.markdown(
    '<div class="main-title">Business Performance Summary</div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="subtitle">A consolidated view of your Calculator, What-if Analysis, and Target Profit Planner results.</div>',
    unsafe_allow_html=True,
)

st.caption("SUMMARY OVERVIEW")

# ---------- Main calculator results ----------
st.markdown('<div class="section-title">Calculator Results</div>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)
with col1:
    metric_card("Total Revenue", money(current["revenue"]), f"{expected_sales:,} units sold")
with col2:
    metric_card("Total Expenses", money(current["total_expenses"]), "Variable costs + fixed expenses")
with col3:
    metric_card("Net Profit", money(current["profit"]), "Revenue minus total expenses")
with col4:
    metric_card("Profit Margin", f'{current["margin"]:.2f}%', "Net profit Ã· revenue")

st.markdown("")
left, right = st.columns(2)
with left:
    st.markdown('<div class="info-card">', unsafe_allow_html=True)
    st.markdown("**Calculator Input Details**")
    st.write(f"Selling price per unit: **{money(selling_price)}**")
    st.write(f"Variable cost per unit: **{money(variable_cost)}**")
    st.write(f"Fixed expenses: **{money(fixed_expenses)}**")
    st.write(f"Expected sales: **{expected_sales:,} units**")
    st.markdown("</div>", unsafe_allow_html=True)

with right:
    st.markdown('<div class="info-card">', unsafe_allow_html=True)
    st.markdown("**Break-even Information**")
    if current["break_even_units"] is not None:
        st.metric("Break-even sales", f'{current["break_even_units"]:,} units')
        st.write(
            f"At least **{current['break_even_units']:,} units** must be sold "
            "to cover fixed expenses at the current contribution per unit."
        )
    else:
        st.warning("Break-even cannot be calculated because the selling price is not greater than the variable cost.")
    st.markdown("</div>", unsafe_allow_html=True)


# ---------- What-if results ----------
st.markdown('<div class="section-title">What-if Analysis</div>', unsafe_allow_html=True)

w1, w2, w3 = st.columns(3)
with w1:
    metric_card("Current Profit", money(current["profit"]), "Based on Calculator inputs")
with w2:
    metric_card("What-if Profit", money(whatif["profit"]), comparison_text)
with w3:
    difference_class = "positive" if profit_difference >= 0 else "negative"
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">Profit Difference</div>
            <div class="metric-value">{money(profit_difference)}</div>
            <div class="{difference_class}">{"Increase" if profit_difference >= 0 else "Decrease"} versus current profit</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with st.container(border=True):
    st.markdown("**What-if Input Details**")
    a, b = st.columns(2)
    with a:
        st.write(f"Proposed selling price: **{money(whatif_price)}**")
        st.write(f"Proposed variable cost: **{money(whatif_variable_cost)}**")
    with b:
        st.write(f"Proposed fixed expenses: **{money(whatif_fixed_expenses)}**")
        st.write(f"Proposed expected sales: **{whatif_sales:,} units**")

    a, b = st.columns(2)
    with a:
        st.metric(
            "Current break-even",
            f'{current["break_even_units"]:,} units'
            if current["break_even_units"] is not None else "Not available",
        )
    with b:
        st.metric(
            "What-if break-even",
            f'{whatif["break_even_units"]:,} units'
            if whatif["break_even_units"] is not None else "Not available",
        )


# ---------- Target profit planner ----------
st.markdown('<div class="section-title">Target Profit Planner</div>', unsafe_allow_html=True)

t1, t2, t3 = st.columns(3)
with t1:
    metric_card("Desired Net Profit", money(target_profit), "Your target profit")
with t2:
    metric_card(
        "Required Sales",
        f"{required_units:,} units" if target_possible else "Not available",
        "Units needed to reach the target",
    )
with t3:
    metric_card(
        "Additional Units Needed",
        f"{additional_units:,} units" if target_possible else "Not available",
        "Compared with expected sales",
    )

with st.container(border=True):
    st.markdown("**Target Planner Details**")
    st.write(f"Desired net profit: **{money(target_profit)}**")
    if target_possible:
        st.write(f"Required sales units: **{required_units:,} units**")
        st.write(f"Required revenue: **{money(required_revenue)}**")
        st.write(f"Current expected sales: **{expected_sales:,} units**")
        if additional_units == 0:
            st.success("Your current expected sales already meet or exceed the required number of units.")
        else:
            st.info(f"You need to sell **{additional_units:,} additional units** to reach your target profit.")
    else:
        st.warning(
            "The target cannot be calculated because the selling price must be "
            "greater than the variable cost per unit."
        )


# ---------- Footer / integration reminder ----------
st.divider()
st.caption(
    "This summary reads values from st.session_state. "
    "Make sure the Calculator, What-if Analysis, and Target Profit Planner "
    "save their inputs using the session-state keys documented at the top of this file."
)
