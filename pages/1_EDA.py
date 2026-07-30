import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

plt.style.use("dark_background")

filtered = st.session_state["filtered"]
df = st.session_state["df"]

st.header("Exploratory Data Analysis")
st.caption(f"Showing {len(filtered)} of {len(df)} movies after filtering")

if filtered.empty:
    st.warning("No movies match the current filters. Widen your selection in the sidebar.")
    st.stop()

col1, col2 = st.columns(2)

with col1:
    fig, ax = plt.subplots()
    ax.hist(filtered["budget"], bins=30, color="#4C72B0")
    ax.set_title("Budget Distribution")
    ax.set_xlabel("Budget ($)")
    st.pyplot(fig)
    plt.close(fig)

    fig, ax = plt.subplots()
    ax.hist(filtered["vote_average"], bins=20, color="#55A868")
    ax.set_title("Vote Average Distribution")
    ax.set_xlabel("Vote Average")
    st.pyplot(fig)
    plt.close(fig)

with col2:
    fig, ax = plt.subplots()
    ax.scatter(filtered["budget"], filtered["revenue"], alpha=0.5, color="#C44E52")
    ax.set_xlabel("Budget ($)")
    ax.set_ylabel("Revenue ($)")
    ax.set_title("Budget vs Revenue")
    st.pyplot(fig)
    plt.close(fig)

    fig, ax = plt.subplots()
    corr = filtered[["budget", "revenue", "popularity", "runtime", "vote_average"]].corr()
    sns.heatmap(
        corr,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        ax=ax,
        annot_kws={"color": "white"},
        cbar_kws={"label": ""},
    )
    ax.set_title("Correlation Heatmap")
    st.pyplot(fig)
    plt.close(fig)

genre_counts = filtered.explode("genre_names")["genre_names"].value_counts()
fig, ax = plt.subplots(figsize=(10, 4))
genre_counts.plot(kind="bar", ax=ax, color="#8172B2")
ax.set_title("Movie Count by Genre (filtered)")
ax.set_ylabel("Count")
st.pyplot(fig)
plt.close(fig)