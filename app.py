
import streamlit as st
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="Investment Robo Advisor",
    page_icon="📊",
    layout="wide"
)

# Application Title
st.title("📊 Basic Investment Robo Advisor")
st.write("Welcome! This application helps you understand your investment risk profile and suggested asset allocation.")

st.info(
    "Disclaimer: This application is for educational purposes only. "
    "It does not provide professional financial advice or guarantee returns."
)

# --------------------------------
# 1. Investor Information
# --------------------------------

st.header("1. Investor Information")

age = st.number_input(
    "Enter Your Age",
    min_value=18,
    max_value=100,
    value=25
)

investment_amount = st.number_input(
    "Enter Your Investment Amount",
    min_value=1000.0,
    value=10000.0,
    step=1000.0
)

investment_period = st.selectbox(
    "Select Investment Period",
    ["Less than 3 years", "3-5 years", "6-10 years", "More than 10 years"]
)

risk_tolerance = st.selectbox(
    "Select Your Risk Tolerance",
    ["Low", "Medium", "High"]
)

# --------------------------------
# 2. Risk Profile Assessment
# --------------------------------

st.header("2. Risk Profile Assessment")

if st.button("Analyze My Investment Profile"):

    score = 0

    # Investment Period Score
    if investment_period == "Less than 3 years":
        score += 1
    elif investment_period == "3-5 years":
        score += 2
    elif investment_period == "6-10 years":
        score += 3
    else:
        score += 4

    # Risk Tolerance Score
    if risk_tolerance == "Low":
        score += 1
    elif risk_tolerance == "Medium":
        score += 2
    else:
        score += 3

    # Age Adjustment
    if age >= 60:
        score -= 1

    # Determine Investor Profile
    if score <= 3:
        profile = "Conservative"
    elif score <= 5:
        profile = "Moderate"
    else:
        profile = "Aggressive"

    st.success(f"Your Investment Profile: {profile}")

    # --------------------------------
    # 3. Asset Allocation
    # --------------------------------

    st.header("3. Recommended Asset Allocation")

    if profile == "Conservative":

        allocation = {
            "Cash": 20,
            "Bonds": 50,
            "Stocks": 20,
            "Gold": 10
        }

    elif profile == "Moderate":

        allocation = {
            "Cash": 10,
            "Bonds": 35,
            "Stocks": 45,
            "Gold": 10
        }

    else:

        allocation = {
            "Cash": 5,
            "Bonds": 20,
            "Stocks": 65,
            "Gold": 10
        }

    allocation_df = pd.DataFrame(
        list(allocation.items()),
        columns=["Asset Class", "Allocation (%)"]
    )

    st.dataframe(
        allocation_df,
        use_container_width=True,
        hide_index=True
    )

    st.bar_chart(
        allocation_df.set_index("Asset Class")
    )

    # --------------------------------
    # 4. Investment Distribution
    # --------------------------------

    st.header("4. Investment Distribution")

    distribution = {}

    for asset, percentage in allocation.items():

        distribution[asset] = (
            investment_amount * percentage / 100
        )

    distribution_df = pd.DataFrame(
        list(distribution.items()),
        columns=["Asset Class", "Investment Amount"]
    )

    st.dataframe(
        distribution_df,
        use_container_width=True,
        hide_index=True
    )

    # --------------------------------
    # 5. Investment Growth Calculator
    # --------------------------------

    st.header("5. Investment Growth Calculator")

    years = st.slider(
        "Select Number of Investment Years",
        1,
        30,
        10
    )

    annual_return = {
        "Conservative": 0.05,
        "Moderate": 0.07,
        "Aggressive": 0.09
    }

    expected_return = annual_return[profile]

    future_value = investment_amount * (
        1 + expected_return
    ) ** years

    profit = future_value - investment_amount

    st.write(
        f"Illustrative Annual Return: {expected_return * 100:.0f}%"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Initial Investment",
        f"{investment_amount:,.2f}"
    )

    col2.metric(
        "Estimated Future Value",
        f"{future_value:,.2f}"
    )

    col3.metric(
        "Estimated Growth",
        f"{profit:,.2f}"
    )

    # Yearly Growth Chart

    growth_data = []

    for year in range(1, years + 1):

        value = investment_amount * (
            1 + expected_return
        ) ** year

        growth_data.append({
            "Year": year,
            "Portfolio Value": value
        })

    growth_df = pd.DataFrame(growth_data)

    st.line_chart(
        growth_df.set_index("Year")
    )

    # --------------------------------
    # 6. Investment Advice
    # --------------------------------

    st.header("6. Investment Suggestions")

    if profile == "Conservative":

        st.write("""
        - Focus on capital preservation.
        - Consider lower-risk investment options.
        - Maintain a higher allocation to bonds and cash.
        """)

    elif profile == "Moderate":

        st.write("""
        - Maintain a balanced investment portfolio.
        - Diversify between stocks and bonds.
        - Balance potential growth with risk.
        """)

    else:

        st.write("""
        - Focus on long-term investment growth.
        - Consider diversified equity investments.
        - Be prepared for higher market fluctuations.
        """)

    st.success("Your Investment Analysis is Complete!")

    st.caption(
        "All allocations and return assumptions are illustrative. "
        "Actual investment returns may be lower or negative. "
        "Fees, taxes, and inflation are not included."
    )

