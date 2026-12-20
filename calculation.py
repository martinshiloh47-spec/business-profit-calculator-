from calculation import (
    calculate_revenue,
    calculate_variable_cost,
    calculate_total_expenses,
    calculate_profit,
    calculate_profit_margin,
    calculate_break_even
)

def show_calculator_ui():

    # CSS DESIGN

    st.markdown("""
        <style>

        /* MAIN PAGE */
        .stApp {
            background-color: #FFFFFF;
        }

        /* PAGE WIDTH AND SPACING */
        .block-container {
            max-width: 1200px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }

        /* MAIN TITLE */
        h1 {
            color: #000000;
            font-size: 34px;
            font-weight: 800;
        }

        /* SUBHEADINGS */
        h2, h3 {
            color: #484848;
            font-weight: 700;
        }

        /* INPUT PANEL */
        .st-key-input_panel {
            background-color: #F3F3F3;
            padding: 25px;
            border-radius: 16px;
            border: none;
        }

        /* INPUT FIELDS */
        .st-key-input_panel div[data-testid="stNumberInput"] input {
            background-color: #FFFFFF;
            border-radius: 20px;
            border: 1px solid #EEEEEE;
            color: #484848;
        }

        /* INPUT LABELS */
        .st-key-input_panel label {
            color: #484848;
            font-weight: 500;
        }

        /* RESULTS PANEL */
        .st-key-results_panel {
            background: linear-gradient(
                135deg,
                #0052CC,
                #337FE8,
                #83B8FF
            );

            padding: 25px;
            border-radius: 16px;
            border: none;
        }

        /* RESULTS TITLE */
        .st-key-results_panel h3 {
            color: #FFFFFF !important;
        }

        /* METRIC CARDS */
        .st-key-results_panel [data-testid="stMetric"] {
            background: transparent;
            border: none;
            box-shadow: none;
            padding: 8px 0;
        }

        /* METRIC LABELS */
        .st-key-results_panel [data-testid="stMetricLabel"],
        .st-key-results_panel [data-testid="stMetricLabel"] p {
            color: #E6FFED !important;
        }

        /* METRIC VALUES */
        .st-key-results_panel [data-testid="stMetricValue"],
        .st-key-results_panel [data-testid="stMetricValue"] div {
            color: #FFFFFF !important;
            font-weight: 700;
        }

        /* DIVIDERS */
        .st-key-results_panel hr {
            border-color: rgba(255,255,255,0.4);
        }

        /* STATUS MESSAGE */
        .st-key-results_panel [data-testid="stAlert"] {
            border-radius: 25px;
        }

        </style>
    """, unsafe_allow_html=True)

    # PAGE HEADER
 
    st.title("Business Calculator")

    st.caption(
        "Enter your business figures to calculate profitability."
    )

    # MAIN LAYOUT
 
    left, right = st.columns(
        [1, 1.15],
        gap="large"
    )

    # LEFT SIDE - INPUT PANEL

    with left:

        with st.container(key="input_panel"):

            st.subheader("Product Information")

            selling_price = st.number_input(
                "Selling Price per Unit (â±)",
                min_value=0.0,
                value=100.0,
                step=10.0,
                key="selling_price"
            )

            variable_cost = st.number_input(
                "Variable Cost per Unit (â±)",
                min_value=0.0,
                value=50.0,
                step=10.0,
                key="variable_cost"
            )

            st.divider()

            st.subheader("Business Expenses & Sales")

            fixed_expenses = st.number_input(
                "Fixed Expenses (â±)",
                min_value=0.0,
                value=10000.0,
                step=500.0,
                key="fixed_expenses"
            )

            expected_sales = st.number_input(
                "Expected Sales (Units)",
                min_value=0,
                value=500,
                step=10,
                key="expected_sales"
            )

    # CALCULATIONS

    revenue = calculate_revenue(
        selling_price,
        expected_sales
    )

    product_cost = calculate_variable_cost(
        variable_cost,
        expected_sales
    )

    expenses = calculate_total_expenses(
        product_cost,
        fixed_expenses
    )

    profit = calculate_profit(
        revenue,
        expenses
    )

    margin = calculate_profit_margin(
        profit,
        revenue
    )

    break_even = calculate_break_even(
        fixed_expenses,
        selling_price,
        variable_cost
    )

    # RIGHT SIDE - RESULTS PANEL
   
    with right:

        with st.container(key="results_panel"):

            st.subheader("Automatic Results")

            # FIRST ROW

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Total Revenue",
                    f"â±{revenue:,.2f}"
                )

            with col2:
                st.metric(
                    "Total Product Cost",
                    f"â±{product_cost:,.2f}"
                )

            # SECOND ROW

            col3, col4 = st.columns(2)

            with col3:
                st.metric(
                    "Fixed Expenses",
                    f"â±{fixed_expenses:,.2f}"
                )

            with col4:
                st.metric(
                    "Total Expenses",
                    f"â±{expenses:,.2f}"
                )

            st.divider()

            # THIRD ROW

            col5, col6 = st.columns(2)

            with col5:
                st.metric(
                    "Net Profit / Loss",
                    f"â±{profit:,.2f}"
                )

            with col6:
                st.metric(
                    "Profit Margin",
                    f"{margin:.2f}%"
                )

            st.divider()

            # BREAK-EVEN QUANTITY

            if break_even is not None:
                st.metric(
                    "Break-even Quantity",
                    f"{break_even:,.2f} units"
                )
            else:
                st.warning(
                    "Break-even cannot be achieved."
                )

            st.divider()

            # BUSINESS STATUS

            if profit > 0:
                st.success("â PROFITABLE")

            elif profit < 0:
                st.error("â OPERATING AT A LOSS")

            else:
                st.info("ï¼ AT BREAK-EVEN")

    # RETURN USER INPUTS

    return {
        "selling_price": selling_price,
        "variable_cost": variable_cost,
        "fixed_expenses": fixed_expenses,
        "expected_sales": expected_sales
    }
