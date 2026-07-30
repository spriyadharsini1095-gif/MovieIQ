import pandas as pd
import streamlit as st
from sklearn.metrics import confusion_matrix

from utils import train_model

df = st.session_state["df"]
all_genres = st.session_state["all_genres"]

st.header("Model Performance")
st.caption(
    "Trained once on the full (unfiltered) dataset — sidebar filters don't "
    "affect this section, since the model needs a stable training set."
)

result = train_model(df)
model = result["model"]
feature_cols = result["feature_cols"]
genre_cols = result["genre_cols"]

st.metric("Held-out test accuracy", f"{result['test_accuracy']:.1%}")

baseline = df["success"].mean()
st.write(
    f"Baseline (always predicting the majority class, 'success'): **{baseline:.1%}**. "
    f"Compare this to the model's accuracy above — if they're close, the model "
    f"isn't adding much beyond the class imbalance in the data."
)

cm = confusion_matrix(result["y_test"], result["y_pred"])
cm_df = pd.DataFrame(
    cm,
    index=["Actual: Not Success", "Actual: Success"],
    columns=["Predicted: Not Success", "Predicted: Success"],
)
st.subheader("Confusion Matrix")
st.dataframe(cm_df)

importances = pd.Series(model.feature_importances_, index=feature_cols).sort_values(
    ascending=False
)
st.subheader("Feature Importance")
st.bar_chart(importances)

st.divider()

st.header("Predict Success for a New Movie")

with st.form("prediction_form"):
    c1, c2 = st.columns(2)
    with c1:
        in_budget = st.number_input(
            "Budget ($)", min_value=0, value=50_000_000, step=1_000_000
        )
        in_runtime = st.number_input("Runtime (minutes)", min_value=1, value=120)
    with c2:
        in_popularity = st.number_input(
            "Popularity score", min_value=0.0, value=50.0, step=1.0
        )
        in_genre = st.selectbox("Primary genre", options=all_genres)

    submitted = st.form_submit_button("Predict")

if submitted:
    input_row = {col: 0 for col in feature_cols}
    input_row["budget"] = in_budget
    input_row["runtime"] = in_runtime
    input_row["popularity"] = in_popularity
    if in_genre in genre_cols:
        input_row[in_genre] = 1

    X_new = pd.DataFrame([input_row])[feature_cols]
    pred = model.predict(X_new)[0]
    proba = model.predict_proba(X_new)[0][1]

    if pred == 1:
        st.success(f"✅ Likely a SUCCESS — predicted probability {proba:.1%}")
    else:
        st.error(f"❌ Likely NOT successful — predicted probability of success {proba:.1%}")