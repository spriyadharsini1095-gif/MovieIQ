import streamlit as st
from scipy import stats

filtered = st.session_state["filtered"]

st.header("Statistical Tests")
st.caption(f"Computed on the {len(filtered)} currently filtered movies")

if filtered.empty:
    st.warning("No movies match the current filters. Widen your selection in the sidebar.")
    st.stop()

if len(filtered) >= 3:
    r, p = stats.pearsonr(filtered["budget"], filtered["revenue"])
    st.markdown(
        f"**Pearson correlation — Budget vs Revenue:** r = `{r:.3f}`, "
        f"p = `{p:.4g}` &rarr; "
        f"{'statistically significant' if p < 0.05 else 'not statistically significant'} at α = 0.05"
    )
else:
    st.info("Not enough filtered rows to run the correlation test.")

genre_counts = filtered.explode("genre_names")["genre_names"].value_counts()
top_genres = genre_counts.head(5).index.tolist()
exploded = filtered.explode("genre_names")
groups = [exploded.loc[exploded["genre_names"] == g, "vote_average"] for g in top_genres]
groups = [g for g in groups if len(g) >= 2]

if len(groups) >= 2:
    f_stat, p_anova = stats.f_oneway(*groups)
    st.markdown(
        f"**ANOVA — Vote Average across top {len(groups)} genres "
        f"({', '.join(top_genres[: len(groups)])}):** F = `{f_stat:.3f}`, "
        f"p = `{p_anova:.4g}` &rarr; "
        f"{'statistically significant' if p_anova < 0.05 else 'not statistically significant'} at α = 0.05"
    )
else:
    st.info("Not enough genre groups in the current filter to run ANOVA.")