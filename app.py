import streamlit as st
from orchestrator import handle_customer_ticket

st.set_page_config(page_title="Fintech AI Support", layout="centered")

st.title("🏦 Fintech Customer Support AI")
st.write("Multi-Agent GenAI System for Automated Ticket Handling")

customer_input = st.text_area(
    "Enter customer complaint:",
    height=150,
    placeholder="e.g. Money debited but payment failed and I am angry..."
)

if st.button("Process Ticket"):

    if not customer_input.strip():
        st.warning("Please enter a customer complaint.")
        st.stop()

    with st.spinner("AI agents are working..."):
        result = handle_customer_ticket(customer_input)

    st.subheader("🧠 Ticket Classification")
    st.json(result["ticket"])

    if result["status"] == "auto_resolved":
        st.success("✅ Auto Resolved by AI")
        st.subheader("💬 Customer Response")
        st.write(result["response"])

    else:
        st.error("🚫 Escalated to Human Support")
        st.write("Reason:", result["reason"])
