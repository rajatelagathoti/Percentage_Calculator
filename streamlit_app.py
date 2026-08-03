import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="SGPA Calculator",
    page_icon="🎓"
)

st.title("🎓 SGPA & Percentage Calculator")

# Number of completed semesters
semesters = st.number_input(
    "Enter your current completed semesters:",
    min_value=1,
    max_value=8,
    value=2,
    step=1
)

st.subheader("📚 Enter Semester Details")

sgpas = []
credits = []

for i in range(1, semesters + 1):

    st.markdown(f"### Semester {i}")

    col1, col2 = st.columns(2)

    with col1:
        sgpa = st.number_input(
            f"SGPA {i}",
            min_value=0.0,
            max_value=10.0,
            value=0.0,
            step=0.01,
            key=f"sgpa_{i}"
        )

    with col2:
        credit = st.number_input(
            f"Credits {i}",
            min_value=0.0,
            value=0.0,
            step=1.0,
            key=f"credits_{i}"
        )

    sgpas.append(sgpa)
    credits.append(credit)


# Calculate button
if st.button("Calculate", type="primary"):

    total_credits = sum(credits)

    if total_credits == 0:
        st.error("Please enter your semester credits.")
    else:

        # Credit-weighted CGPA
        total_points = sum(
            sgpas[i] * credits[i]
            for i in range(semesters)
        )

        cgpa = total_points / total_credits

        # Percentage conversion
        percentage = (cgpa - 0.75) * 10

        st.success("Calculation completed!")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Overall CGPA",
                f"{cgpa:.3f}"
            )

        with col2:
            st.metric(
                "Percentage",
                f"{percentage:.2f}%"
            )

        # -------------------------
        # SGPA LINE GRAPH
        # -------------------------

        st.subheader("📈 SGPA Progress")

        semester_names = [
            f"Sem {i}"
            for i in range(1, semesters + 1)
        ]

        fig, ax = plt.subplots()

        ax.plot(
            semester_names,
            sgpas,
            marker="o"
        )

        ax.set_title("SGPA Progress Across Semesters")
        ax.set_xlabel("Semester")
        ax.set_ylabel("SGPA")

        ax.set_ylim(0, 10)

        ax.grid(True)

        st.pyplot(fig)
