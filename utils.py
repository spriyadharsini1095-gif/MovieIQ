import ast

import pandas as pd
import streamlit as st
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split


@st.cache_data
def load_data(path: str = "movies.csv") -> pd.DataFrame:
    df = pd.read_csv(path)

    df["genres_parsed"] = df["genres"].apply(ast.literal_eval)
    df["genre_names"] = df["genres_parsed"].apply(
        lambda lst: [d["name"] for d in lst] if lst else ["Unknown"]
    )
    df["success"] = (df["revenue"] > df["budget"]).astype(int)

    return df


@st.cache_resource
def train_model(data: pd.DataFrame):
    d = data.copy()
    genre_dummies = d["genre_names"].explode().str.get_dummies().groupby(level=0).sum()
    d = pd.concat([d, genre_dummies], axis=1)

    feature_cols = ["budget", "popularity", "runtime"] + list(genre_dummies.columns)
    X = d[feature_cols]
    y = d["success"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = RandomForestClassifier(n_estimators=300, random_state=42)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    test_accuracy = accuracy_score(y_test, y_pred)

    return {
        "model": model,
        "feature_cols": feature_cols,
        "genre_cols": list(genre_dummies.columns),
        "test_accuracy": test_accuracy,
        "y_test": y_test,
        "y_pred": y_pred,
    }