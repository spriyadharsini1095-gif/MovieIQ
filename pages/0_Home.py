import streamlit as st

filtered = st.session_state["filtered"]
df = st.session_state["df"]

st.header("Welcome")
st.write(
    "Use the sidebar to filter movies by genre and minimum vote average. "
    "Every page in this app — EDA, Statistical Tests, and Model Performance — "
    "reacts to those filters (except the model itself, which is trained once "
    "on the full dataset)."
)

col1, col2, col3 = st.columns(3)
col1.metric("Movies (filtered)", len(filtered))
col2.metric("Movies (total)", len(df))
col3.metric(
    "Success rate (filtered)",
    f"{filtered['success'].mean():.1%}" if len(filtered) else "—",
)

st.info("Pick a page from the sidebar navigation above the filters to get started.")