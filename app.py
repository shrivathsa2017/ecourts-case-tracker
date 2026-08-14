import streamlit as st

st.set_page_config(
    page_title="eCourts Case Tracker",
    page_icon="⚖️"
)

st.title("⚖️ eCourts Case Tracker")

st.write(
    "Enter your CNR number below to retrieve case information."
)

cnr = st.text_input(
    "16-character CNR Number",
    placeholder="Example: KABR012345672022"
)

if st.button("Search Case"):

    if not cnr:
        st.warning("Please enter your CNR number.")

    elif len(cnr.strip()) != 16:
        st.error("A CNR number should contain 16 characters.")

    else:
        st.success(
            f"CNR entered successfully: {cnr.strip()}"
        )

        st.info(
            "The eCourts case-history extraction module will be "
            "connected in the next step."
        )
