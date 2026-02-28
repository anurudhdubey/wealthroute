import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

st.set_page_config(page_title="LoanFree49", layout="wide")

st.title("🚀 WealthRoute – Financial Freedom Planner")
st.markdown("Plan your journey to Loan-Free & Financial Independence with clarity.")
st.markdown("Loan + Investment + FIRE with Annual Prepayment & SIP Step-Up")

# --------------------------
# SIDEBAR INPUTS
# --------------------------

st.sidebar.header("🏠 Loan")
loan_amount = st.sidebar.number_input("Loan Amount (₹)", value=8000000)
interest_rate = st.sidebar.number_input("Interest Rate (%)", value=8.0)
emi = st.sidebar.number_input("Monthly EMI (₹)", value=80000)
annual_prepayment = st.sidebar.number_input("Annual Loan Prepayment (₹)", value=0)

st.sidebar.header("📈 Investments")
current_investment = st.sidebar.number_input("Current Investment (₹)", value=700000)
monthly_sip = st.sidebar.number_input("Monthly SIP (₹)", value=45000)
expected_return = st.sidebar.number_input("Expected CAGR (%)", value=11.0)
annual_sip_stepup = st.sidebar.number_input("Annual SIP Increase (%)", value=10.0)

st.sidebar.header("📉 Expenses & FIRE")
monthly_expense = st.sidebar.number_input("Current Monthly Expense (₹)", value=80000)
inflation_rate = st.sidebar.number_input("Inflation (%)", value=6.0)
fire_multiple = st.sidebar.selectbox("FIRE Multiple", [25, 30])

years = st.sidebar.slider("Projection Years", 1, 20, 7)

# --------------------------
# CALCULATIONS
# --------------------------

monthly_rate = interest_rate / 100 / 12
monthly_return = expected_return / 100 / 12

balance = loan_amount
investment_value = current_investment
current_sip = monthly_sip

data = []

for year in range(1, years + 1):

    for month in range(12):

        if balance > 0:
            interest = balance * monthly_rate
            principal = emi - interest
            principal = min(principal, balance)
            balance -= principal

        investment_value = investment_value * (1 + monthly_return) + current_sip

    # Annual Loan Prepayment
    if balance > 0:
        balance -= min(annual_prepayment, balance)

    # Annual SIP Step-up
    current_sip *= (1 + annual_sip_stepup / 100)

    # Inflate expenses
    future_monthly_expense = monthly_expense * ((1 + inflation_rate/100) ** year)
    future_annual_expense = future_monthly_expense * 12
    required_fire = future_annual_expense * fire_multiple

    networth = investment_value - balance
    real_investment = investment_value / ((1 + inflation_rate/100) ** year)

    data.append([
        year,
        investment_value,
        real_investment,
        balance,
        networth,
        required_fire
    ])

df = pd.DataFrame(data, columns=[
    "Year",
    "Investment (Nominal)",
    "Investment (Real)",
    "Loan Outstanding",
    "Net Worth",
    "Required FIRE Corpus"
])

# --------------------------
# TOP METRICS
# --------------------------

col1, col2, col3 = st.columns(3)

col1.metric("💰 Investment", f"₹ {int(df.iloc[-1]['Investment (Nominal)']):,}")
col2.metric("🏠 Loan Balance", f"₹ {int(df.iloc[-1]['Loan Outstanding']):,}")
col3.metric("🔥 FIRE Target", f"₹ {int(df.iloc[-1]['Required FIRE Corpus']):,}")

progress = df.iloc[-1]["Net Worth"] / df.iloc[-1]["Required FIRE Corpus"]
progress = min(progress, 1.0)

st.subheader("🚀 FIRE Progress")
st.progress(progress)
st.write(f"**You are {round(progress*100,1)}% towards Financial Independence**")

# --------------------------
# CHART
# --------------------------

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=df["Year"],
    y=df["Investment (Nominal)"],
    mode="lines+markers",
    name="Investment"
))

fig.add_trace(go.Scatter(
    x=df["Year"],
    y=df["Loan Outstanding"],
    mode="lines+markers",
    name="Loan"
))

fig.add_trace(go.Scatter(
    x=df["Year"],
    y=df["Required FIRE Corpus"],
    mode="lines+markers",
    name="FIRE Target"
))

fig.update_layout(
    title="Wealth vs Loan vs FIRE Target",
    xaxis_title="Year",
    yaxis_title="Amount (₹)",
    template="plotly_white"
)

st.plotly_chart(fig, width="stretch")

# --------------------------
# YEARLY BREAKDOWN
# --------------------------

st.markdown("---")
st.subheader("📅 Detailed Yearly Breakdown")

st.dataframe(
    df.style.format({
        "Investment (Nominal)": "₹ {:,.0f}",
        "Investment (Real)": "₹ {:,.0f}",
        "Loan Outstanding": "₹ {:,.0f}",
        "Net Worth": "₹ {:,.0f}",
        "Required FIRE Corpus": "₹ {:,.0f}",
    })
)

# --------------------------
# FIRE EXPLANATION
# --------------------------

st.markdown("---")
st.subheader("📘 What is FIRE Corpus?")

st.markdown("""
FIRE (Financial Independence, Retire Early) means your investments can fund your yearly expenses.

Formula used:

FIRE Corpus = Future Annual Expense × FIRE Multiple

25x → Based on 4% withdrawal rule  
30x → More conservative (safer for India)

Expenses are adjusted for inflation each year before calculating target.
""")
st.markdown("---")
st.caption("WealthRoute – Financial Freedom Planner | Educational use only. Not financial advice.")