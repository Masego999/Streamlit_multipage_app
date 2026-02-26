import streamlit as st
from forms.contact import contact_form

@st.dialog("Contact Me")
def show_contact_form():
    contact_form()  # ✅ call the imported function directly

# --- HERO SECTION ---
col1, col2 = st.columns(2, gap="small", vertical_alignment="center")
with col1:
    st.image("./assets/IMG_9084.jpg", width=230)
with col2:
    st.title("Masego Kotlhai", anchor=False)
    st.write(
        "Aspiring Data Analyst, by making data-driven decision making for enterprises."
    )
    if st.button("💌 Contact Me"):
        show_contact_form()

# ----EXPERIENCE & QUALIFICATIONS ----
st.write("\n")
st.subheader("Experience & Qualifications", anchor=False)
st.write(
    """

    - Strong hands-on experience and knowledge in Python and Excel
    -Have a good understanding of statistical principle and other applications
    - Great team player when it comes to tasks
    """
)


# ---SKILLS-----
st.write("\n")
st.subheader("Hard Skills", anchor=False)
st.write(
    """

    - Programming: Python(Scikit-learn, Pandas), SQL
    - Data Visualization: PowerBi , MS Excel, 
    - Modelling: Logistic Regression, Linear Regression, Decision Trees
    - Databases: MongoDB, MySQL
    """
)
