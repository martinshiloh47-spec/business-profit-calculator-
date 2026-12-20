import streamlit as st
from io import BytesIO
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


# ==========================================
# BUSINESS SUMMARY PAGE
# ==========================================

def money(value):
    if value is None:
        return "Not available"
    return f"₱{value:,.0f}"


def units(value):
    if value is None:
        return "Not available"
    return f"{value:,} units"


def pdf_money(value):
    if value is None:
        return "Not available"
    return f"PHP {value:,.2f}"


# ==========================================
# RETRIEVE INFORMATION FROM OTHER PAGES
# ==========================================

calculator = st.session_state.get(
    "calculator_data", {}
)

target = st.session_state.get(
    "target_data", {}
)

what_if = st.session_state.get(
    "what_if_data", {}
)


# ==========================================
# CALCULATOR INFORMATION
# ==========================================

selling_price = calculator.get("selling_price")
unit_cost = calculator.get("variable_cost")
fixed_expenses = calculator.get("fixed_expenses")
expected_sales = calculator.get("expected_sales")

projected_profit = None

if all(
    value is not None
    for value in [
        selling_price,
        unit_cost,
        fixed_expenses,
        expected_sales
    ]
):
    projected_profit = (
        (selling_price - unit_cost) * expected_sales
    ) - fixed_expenses


# ==========================================
# WHAT-IF INFORMATION
# ==========================================

current_profit = what_if.get("current_profit")
proposed_profit = what_if.get("new_profit")
profit_difference = what_if.get("difference")


# ==========================================
# TARGET PROFIT INFORMATION
# ==========================================

desired_profit = target.get("target_profit")
required_sales = target.get("required_units")
additional_units = target.get("additional_units")


# ==========================================
# PAGE DESIGN
# ==========================================

st.markdown("""
<style>

/* MAIN BACKGROUND */

.stApp {
    background-color: #FFFFFF;
    color: #111111;
}

/* PAGE CONTENT */

.block-container {
    max-width: 1400px;
    padding-top: 3rem;
    padding-bottom: 3rem;
}

/* TITLE */

.summary-title {
    font-size: 46px;
    font-weight: 800;
    color: #111111;
    letter-spacing: -1px;
    margin-bottom: 5px;
}

/* SUBTITLE */

.summary-subtitle {
    font-size: 17px;
    color: #777777;
    margin-bottom: 40px;
}

/* SUMMARY CARDS */

.summary-card {
    background-color: #F5F5F5;
    border-radius: 18px;
    padding: 22px;
    min-height: 235px;
    height: 100%;
    box-sizing: border-box;
}

/* CARD HEADINGS */

.card-title {
    font-size: 19px;
    font-weight: 750;
    color: #111111;
    margin-bottom: 20px;
}

/* INFORMATION ROWS */

.info-row {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 12px;
    margin-bottom: 18px;
}

/* LABELS */

.info-label {
    color: #777777;
    font-size: 14px;
}

/* VALUES */

.info-value {
    color: #111111;
    font-size: 16px;
    font-weight: 750;
    text-align: right;
}

/* CALCULATOR GRID */

.calculator-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 16px;
    margin-bottom: 20px;
}

.calculator-item {
    display: flex;
    flex-direction: column;
    gap: 4px;
}

/* PROFIT SECTION */

.profit-section {
    display: flex;
    justify-content: space-between;
    gap: 12px;
    border-top: 2px solid #DDDDDD;
    padding-top: 16px;
    font-size: 15px;
    font-weight: 750;
}

/* BLUE PROFIT */

.profit-value {
    color: #0758D5;
    font-weight: 800;
    font-size: 18px;
}

/* EXPORT SECTION */

.export-title {
    color: #111111;
    font-weight: 750;
    font-size: 19px;
    margin-bottom: 15px;
}

/* DOWNLOAD BUTTON */

div.stDownloadButton > button {
    background-color: #252525;
    color: #FFFFFF;
    border-radius: 14px;
    padding: 18px 28px;
    font-size: 16px;
    font-weight: 650;
    border: none;
    min-height: 70px;
}

div.stDownloadButton > button:hover {
    background-color: #0758D5;
    color: #FFFFFF;
    border: none;
}

/* SMALL SCREENS */

@media (max-width: 900px) {

    .block-container {
        padding: 1.5rem;
    }

    .summary-title {
        font-size: 34px;
    }

    .summary-card {
        min-height: auto;
    }
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# PAGE HEADER
# ==========================================

st.markdown("""
<div class="summary-title">
    Business Summary
</div>

<div class="summary-subtitle">
    Overview of your current session calculations.
</div>
""", unsafe_allow_html=True)


# ==========================================
# SUMMARY CARDS
# ==========================================

col1, col2, col3 = st.columns(
    3,
    gap="medium"
)


# ==========================================
# CARD 1 - CALCULATOR SUMMARY
# ==========================================

with col1:

    st.markdown(f"""
    <div class="summary-card">

        <div class="card-title">
            Calculator Summary
        </div>

        <div class="calculator-grid">

            <div class="calculator-item">
                <span class="info-label">
                    Selling Price
                </span>
                <strong>{money(selling_price)}</strong>
            </div>

            <div class="calculator-item">
                <span class="info-label">
                    Unit Cost
                </span>
                <strong>{money(unit_cost)}</strong>
            </div>

            <div class="calculator-item">
                <span class="info-label">
                    Fixed Expenses
                </span>
                <strong>{money(fixed_expenses)}</strong>
            </div>

            <div class="calculator-item">
                <span class="info-label">
                    Expected Sales
                </span>
                <strong>{units(expected_sales)}</strong>
            </div>

        </div>

        <div class="profit-section">

            <span>
                Projected Net Profit
            </span>

            <span class="profit-value">
                {money(projected_profit)}
            </span>

        </div>

    </div>
    """, unsafe_allow_html=True)


# ==========================================
# CARD 2 - WHAT-IF ANALYSIS SUMMARY
# ==========================================

with col2:

    st.markdown(f"""
    <div class="summary-card">

        <div class="card-title">
            What-if Analysis Summary
        </div>

        <div class="info-row">

            <span class="info-label">
                Current Set-up Profit
            </span>

            <span class="info-value">
                {money(current_profit)}
            </span>

        </div>

        <div class="info-row">

            <span class="info-label">
                Proposed Setup Profit
            </span>

            <span class="info-value">
                {money(proposed_profit)}
            </span>

        </div>

        <div class="info-row">

            <span class="info-label">
                Profit Difference
            </span>

            <span class="info-value">
                {money(profit_difference)}
            </span>

        </div>

    </div>
    """, unsafe_allow_html=True)


# ==========================================
# CARD 3 - TARGET PROFIT SUMMARY
# ==========================================

with col3:

    st.markdown(f"""
    <div class="summary-card">

        <div class="card-title">
            Target Profit Summary
        </div>

        <div class="info-row">

            <span class="info-label">
                Desired Net Profit
            </span>

            <span class="info-value">
                {money(desired_profit)}
            </span>

        </div>

        <div class="info-row">

            <span class="info-label">
                Required Sales Quantity
            </span>

            <span class="info-value">
                {units(required_sales)}
            </span>

        </div>

        <div class="info-row">

            <span class="info-label">
                Additional Units Needed
            </span>

            <span class="info-value">
                {units(additional_units)}
            </span>

        </div>

    </div>
    """, unsafe_allow_html=True)


# ==========================================
# CREATE PDF REPORT
# ==========================================

def generate_pdf():

    buffer = BytesIO()

    pdf = canvas.Canvas(
        buffer,
        pagesize=A4
    )

    width, height = A4

    y = height - 60

    # REPORT TITLE

    pdf.setFont("Helvetica-Bold", 22)

    pdf.drawString(
        50,
        y,
        "Business Summary Report"
    )

    y -= 45

    pdf.setStrokeColor(colors.lightgrey)

    pdf.line(
        50,
        y,
        width - 50,
        y
    )

    y -= 35

    # HELPER FUNCTION

    def write_line(label, value):

        nonlocal y

        pdf.setFont("Helvetica", 11)

        pdf.drawString(
            55,
            y,
            label
        )

        pdf.setFont("Helvetica-Bold", 11)

        pdf.drawRightString(
            width - 55,
            y,
            str(value)
        )

        y -= 25

    def section_title(title):

        nonlocal y

        y -= 12

        pdf.setFont("Helvetica-Bold", 15)

        pdf.drawString(
            50,
            y,
            title
        )

        y -= 35

    # CALCULATOR SECTION

    section_title("Calculator Summary")

    write_line(
        "Selling Price",
        pdf_money(selling_price)
    )

    write_line(
        "Unit Cost",
        pdf_money(unit_cost)
    )

    write_line(
        "Fixed Expenses",
        pdf_money(fixed_expenses)
    )

    write_line(
        "Expected Sales",
        units(expected_sales)
    )

    write_line(
        "Projected Net Profit",
        pdf_money(projected_profit)
    )

    # WHAT-IF SECTION

    section_title("What-if Analysis Summary")

    write_line(
        "Current Setup Profit",
        pdf_money(current_profit)
    )

    write_line(
        "Proposed Setup Profit",
        pdf_money(proposed_profit)
    )

    write_line(
        "Profit Difference",
        pdf_money(profit_difference)
    )

    # TARGET SECTION

    section_title("Target Profit Summary")

    write_line(
        "Desired Net Profit",
        pdf_money(desired_profit)
    )

    write_line(
        "Required Sales Quantity",
        units(required_sales)
    )

    write_line(
        "Additional Units Needed",
        units(additional_units)
    )

    # FOOTER

    y -= 35

    pdf.setFont("Helvetica-Oblique", 9)

    pdf.drawString(
        50,
        y,
        "Results are estimates based on entered business data."
    )

    pdf.save()

    buffer.seek(0)

    return buffer.getvalue()


# ==========================================
# EXPORT REPORT SECTION
# ==========================================

st.write("")
st.write("")

left_space, export_column = st.columns(
    [2.4, 1]
)

with export_column:

    st.markdown("""
    <div class="export-title">
        ↓ Export Report
    </div>
    """, unsafe_allow_html=True)

    st.download_button(
        label="📄 Download Business Summary",
        data=generate_pdf(),
        file_name="Business_Summary_Report.pdf",
        mime="application/pdf",
        use_container_width=True
    )
