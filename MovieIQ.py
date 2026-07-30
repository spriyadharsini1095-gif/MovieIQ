import streamlit as st

from utils import load_data

st.set_page_config(page_title="MovieIQ", layout="wide", page_icon="🎬")

df = load_data()
all_genres = sorted({g for genre_list in df["genre_names"] for g in genre_list})

st.sidebar.header("Filters")
selected_genres = st.sidebar.multiselect(
    "Genre", options=all_genres, default=all_genres
)
min_vote = st.sidebar.slider(
    "Minimum vote average",
    min_value=float(df["vote_average"].min()),
    max_value=float(df["vote_average"].max()),
    value=float(df["vote_average"].min()),
    step=0.1,
)

mask = (
    df["genre_names"].apply(lambda lst: any(g in selected_genres for g in lst))
    & (df["vote_average"] >= min_vote)
)
filtered = df[mask]

st.session_state["df"] = df
st.session_state["all_genres"] = all_genres
st.session_state["selected_genres"] = selected_genres
st.session_state["min_vote"] = min_vote
st.session_state["filtered"] = filtered

st.title("🎬 MovieIQ — Movie Success Dashboard")
st.caption(f"Showing {len(filtered)} of {len(df)} movies after filtering")

home_page = st.Page("pages/0_Home.py", title="Home", icon="🏠", default=True)
eda_page = st.Page("pages/1_EDA.py", title="Exploratory Data Analysis", icon="📊")
stats_page = st.Page("pages/2_Statistical_Tests.py", title="Statistical Tests", icon="🧮")
model_page = st.Page(
    "pages/3_Model_Performance.py", title="Model Performance & Prediction", icon="🤖"
)

pg = st.navigation([home_page, eda_page, stats_page, model_page])
pg.run()