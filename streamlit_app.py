import streamlit as st

st.title("🎓 CGPA to Percentage Calculator (As per JNTUK)")
st.set_page_config(page_title="PercentageCalculator", page_icon="🎓", layout="centered")

sgpa1 = st.number_input(
    "Enter your 1st Sem SGPA:",
    min_value=0.0,
    max_value=10.0,
    value=0.0,
    step=0.01
)

credits1 = st.number_input(
    "Enter your 1st Sem Credits:",
    min_value=0.0,
    value=0.0,
    step=1.0
)

sgpa2 = st.number_input(
    "Enter your 2nd Sem SGPA:",
    min_value=0.0,
    max_value=10.0,
    value=0.0,
    step=0.01
)

credits2 = st.number_input(
    "Enter your 2nd Sem Credits:",
    min_value=0.0,
    value=0.0,
    step=1.0
)

if st.button("Calculate"):
    total_credits = credits1 + credits2

    if total_credits == 0:
        st.error("Credits cannot both be zero.")
    else:
        cgpa = (
            sgpa1 * credits1 +
            sgpa2 * credits2
        ) / total_credits

        percentage = (cgpa - 0.75) * 10

        st.success("Calculation completed!")

        st.metric("Your CGPA this year", f"{cgpa:.3f}")
        st.metric("Your Percentage", f"{percentage:.2f}%")
