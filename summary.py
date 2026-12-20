import math
import streamlit as st

st.set_page_config(page_title="Small Business Profit Dashboard", page_icon="📊", layout="wide")

st.markdown("""
<style>
.stApp { background: #f6f8fc; }
.block-container { max-width: 1250px; padding-top: 2rem; }
.card { background: white; border: 1px solid #e6ebf2; border-radius: 13px;
        padding: 17px 18px; min-height: 104px; margin-bottom: 12px; }
.label { color: #68778d; font-size: .85rem; margin-bottom: 8px; }
.value { color: #172b4d; font-size: 1.55rem; font-weight: 750; }
.note { color: #68778d; font-size: .8rem; margin-top: 5px; }
</style>
""", unsafe_allow_html=True)

DEFAULTS = {
    "selling_price": 100.0, "variable_cost": 50.0,
    "fixed_expenses": 10000.0, "expected_sales": 500,
    "whatif_selling_price": 110.0, "whatif_variable_cost": 55.0,
    "whatif_fixed_expenses": 10000.0, "whatif_expected_sales": 500,
    "target_profit": 30000.0,
}
for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value


def money(number):
    return f"₱{number:,.2f}"


def calculate_profit(price, variable_cost, fixed_cost, units):
    revenue = price * units
    expenses = variable_cost * units + fixed_cost
    contribution = price - variable_cost
    return {
        "revenue": revenue,
        "expenses": expenses,
        "profit": revenue - expenses,
        "margin": ((revenue - expenses) / revenue * 100) if revenue > 0 else None,
        "contribution": contribution,
        "break_even": math.ceil(fixed_cost / contribution) if contribution > 0 else None,
    }


def card(label, value, note=""):
    # Values here are assembled from app-controlled labels and numeric values.
    st.markdown(
        f'<div class="card"><div class="label">{label}</div>'
        f'<div class="value">{value}</div><div class="note">{note}</div></div>',
        unsafe_allow_html=True,
    )


def currency_input(label, key):
    st.number_input(label, min_value=0.0, step=1.0, format="%.2f", key=key)


def units_input(label, key):
    st.number_input(label, min_value=0, step=1, key=key)


st.title("📊 Small Business Profit Dashboard")
st.caption("Calculator • What-if Analysis • Target Profit Planner • Summary")
calculator_tab, whatif_tab, target_tab, summary_tab = st.tabs(
    ["🧮 Calculator", "🔄 What-if Analysis", "🎯 Target Profit", "📈 Summary"]
)

with calculator_tab:
    st.subheader("Calculator inputs")
    a, b = st.columns(2)
    with a:
        currency_input("Selling price per unit (₱)", "selling_price")
        currency_input("Variable cost per unit (₱)", "variable_cost")
    with b:
        currency_input("Fixed expenses (₱)", "fixed_expenses")
        units_input("Expected sales (units)", "expected_sales")

with whatif_tab:
    st.subheader("Test a new scenario")
    a, b = st.columns(2)
    with a:
        currency_input("Proposed selling price (₱)", "whatif_selling_price")
        currency_input("Proposed variable cost (₱)", "whatif_variable_cost")
    with b:
        currency_input("Proposed fixed expenses (₱)", "whatif_fixed_expenses")
        units_input("Proposed expected sales (units)", "whatif_expected_sales")

with target_tab:
    st.subheader("Set a target profit")
    currency_input("Desired net profit (₱)", "target_profit")
    st.caption("Uses the selling price, variable cost and fixed expenses from Calculator.")

s = st.session_state
current = calculate_profit(s["selling_price"], s["variable_cost"], s["fixed_expenses"], s["expected_sales"])
whatif = calculate_profit(s["whatif_selling_price"], s["whatif_variable_cost"], s["whatif_fixed_expenses"], s["whatif_expected_sales"])
profit_difference = whatif["profit"] - current["profit"]
if current["contribution"] > 0:
    required_units = max(0, math.ceil((s["fixed_expenses"] + s["target_profit"]) / current["contribution"]))
    additional_units = max(0, required_units - s["expected_sales"])
    required_revenue = required_units * s["selling_price"]
else:
    required_units = additional_units = required_revenue = None

with calculator_tab:
    st.divider()
    st.subheader("Calculator results")
    c1, c2, c3, c4 = st.columns(4)
    with c1: st.metric("Revenue", money(current["revenue"]))
    with c2: st.metric("Expenses", money(current["expenses"]))
    with c3: st.metric("Net Profit", money(current["profit"]))
    with c4: st.metric("Profit Margin", f'{current["margin"]:.2f}%' if current["margin"] is not None else "N/A")
    if current["break_even"] is None:
        st.warning("Break-even is unavailable: selling price must exceed variable cost per unit.")
    else:
        st.info(f'Break-even sales: **{current["break_even"]:,} units**')

with whatif_tab:
    st.divider()
    st.subheader("Profit comparison")
    c1, c2, c3 = st.columns(3)
    with c1: st.metric("Current", money(current["profit"]))
    with c2: st.metric("Proposed", money(whatif["profit"]))
    with c3: st.metric("Difference", money(profit_difference), delta=money(profit_difference))
    st.write("Proposed break-even:", f'{whatif["break_even"]:,} units' if whatif["break_even"] is not None else "Not available")

with target_tab:
    st.divider()
    if required_units is None:
        st.warning("Target sales cannot be calculated: selling price must exceed variable cost per unit.")
    else:
        c1, c2, c3 = st.columns(3)
        with c1: st.metric("Required units", f"{required_units:,}")
        with c2: st.metric("Additional units", f"{additional_units:,}")
        with c3: st.metric("Required revenue", money(required_revenue))
        if additional_units == 0:
            st.success("Expected sales already meet or exceed your target.")
        else:
            st.info(f"Sell {additional_units:,} additional units to reach your target.")

with summary_tab:
    st.subheader("Business Performance Summary")
    st.caption("Results update automatically when you change the inputs on any tab.")
    st.markdown("#### Calculator Results")
    cols = st.columns(4)
    summary_items = [
        ("Total Revenue", money(current["revenue"]), f'{s["expected_sales"]:,} units sold'),
        ("Total Expenses", money(current["expenses"]), "Variable + fixed costs"),
        ("Net Profit", money(current["profit"]), "Revenue − expenses"),
        ("Profit Margin", f'{current["margin"]:.2f}%' if current["margin"] is not None else "N/A", "Profit ÷ revenue"),
    ]
    for col, (label, value, note) in zip(cols, summary_items):
        with col: card(label, value, note)
    left, right = st.columns(2)
    with left:
        with st.container(border=True):
            st.markdown("**Calculator Input Details**")
            st.write("Selling price:", money(s["selling_price"]))
            st.write("Variable cost:", money(s["variable_cost"]))
            st.write("Fixed expenses:", money(s["fixed_expenses"]))
            st.write("Expected sales:", f'{s["expected_sales"]:,} units')
    with right:
        with st.container(border=True):
            st.markdown("**Break-even Information**")
            if current["break_even"] is not None:
                st.metric("Break-even sales", f'{current["break_even"]:,} units')
            else:
                st.warning("Not available: contribution per unit is zero or negative.")
    st.markdown("#### What-if Analysis")
    c1, c2, c3 = st.columns(3)
    with c1: card("Current Profit", money(current["profit"]))
    with c2: card("What-if Profit", money(whatif["profit"]))
    with c3: card("Profit Difference", money(profit_difference), "Increase" if profit_difference > 0 else "Decrease" if profit_difference < 0 else "No change")
    with st.container(border=True):
        st.write("Proposed selling price:", money(s["whatif_selling_price"]))
        st.write("Proposed variable cost:", money(s["whatif_variable_cost"]))
        st.write("Proposed fixed expenses:", money(s["whatif_fixed_expenses"]))
        st.write("Proposed expected sales:", f'{s["whatif_expected_sales"]:,} units')
        st.write("Current break-even:", f'{current["break_even"]:,} units' if current["break_even"] is not None else "N/A")
        st.write("What-if break-even:", f'{whatif["break_even"]:,} units' if whatif["break_even"] is not None else "N/A")
    st.markdown("#### Target Profit Planner")
    c1, c2, c3 = st.columns(3)
    with c1: card("Desired Net Profit", money(s["target_profit"]))
    with c2: card("Required Sales", f"{required_units:,} units" if required_units is not None else "Not available")
    with c3: card("Additional Units Needed", f"{additional_units:,} units" if additional_units is not None else "Not available")
    with st.container(border=True):
        if required_units is None:
            st.warning("Selling price must exceed variable cost to plan a target profit.")
        else:
            st.write("Required revenue:", money(required_revenue))
            st.write("Current expected sales:", f'{s["expected_sales"]:,} units')
            if additional_units == 0:
                st.success("Your current expected sales meet or exceed the target.")
            else:
                st.info(f"You need {additional_units:,} additional units to reach your target.")
