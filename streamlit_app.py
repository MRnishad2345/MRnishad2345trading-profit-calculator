import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="AI Trade & Profit Calculator",
    page_icon="📈",
    layout="centered"
)

st.title("📈 AI Trade & Profit Calculator")
st.caption("Calculate entry, exit, fees, net profit, and ROI for your trades.")

st.markdown("---")

# Input Section
col1, col2 = st.columns(2)

with col1:
    entry_price = st.number_input("Entry Price ($)", min_value=0.0, value=100.0, step=1.0)
    quantity = st.number_input("Quantity / Trade Size", min_value=0.0, value=10.0, step=1.0)

with col2:
    exit_price = st.number_input("Exit Price ($)", min_value=0.0, value=110.0, step=1.0)
    fee_percentage = st.number_input("Platform Fee (%)", min_value=0.0, value=0.1, step=0.01)

# Calculations
total_investment = entry_price * quantity
gross_return = exit_price * quantity
total_fee = (total_investment + gross_return) * (fee_percentage / 100)
net_profit = gross_return - total_investment - total_fee
roi = (net_profit / total_investment * 100) if total_investment > 0 else 0.0

st.markdown("---")

# Output Section
if st.button("📊 Calculate Profit / Loss", use_container_width=True):
    st.subheader("Calculation Results:")
    
    c1, c2, c3 = st.columns(3)
    c1.metric("Investment", f"${total_investment:,.2f}")
    c2.metric("Total Fee", f"${total_fee:,.2f}")
    c3.metric("ROI (%)", f"{roi:.2f}%")

    if net_profit > 0:
        st.success(f"🎉 **Net Profit:** ${net_profit:,.2f}")
    elif net_profit < 0:
        st.error(f"⚠️ **Net Loss:** ${abs(net_profit):,.2f}")
    else:
        st.info("⚖️ **Break-even:** No profit, no loss.")
