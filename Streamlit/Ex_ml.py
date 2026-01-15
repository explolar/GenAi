import streamlit as st
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

# -----------------------------
# Page configuration
# -----------------------------
st.set_page_config(
    page_title="Iris Flower Prediction",
    page_icon="🌸",
    layout="centered"
)

# -----------------------------
# Load and cache data
# -----------------------------
@st.cache_data
def load_data():
    iris = load_iris()
    df = pd.DataFrame(iris.data, columns=iris.feature_names)
    df["species"] = iris.target
    return df, iris.target_names, iris.feature_names

df, target_names, feature_names = load_data()

# -----------------------------
# Train and cache model
# -----------------------------
@st.cache_resource
def train_model(X, y):
    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )
    model.fit(X, y)
    return model

model = train_model(df[feature_names], df["species"])

# -----------------------------
# Sidebar inputs
# -----------------------------
st.sidebar.title("🌼 Iris Flower Prediction")

sepal_length = st.sidebar.slider(
    "Sepal Length (cm)",
    float(df[feature_names[0]].min()),
    float(df[feature_names[0]].max()),
    float(df[feature_names[0]].mean())
)

sepal_width = st.sidebar.slider(
    "Sepal Width (cm)",
    float(df[feature_names[1]].min()),
    float(df[feature_names[1]].max()),
    float(df[feature_names[1]].mean())
)

petal_length = st.sidebar.slider(
    "Petal Length (cm)",
    float(df[feature_names[2]].min()),
    float(df[feature_names[2]].max()),
    float(df[feature_names[2]].mean())
)

petal_width = st.sidebar.slider(
    "Petal Width (cm)",
    float(df[feature_names[3]].min()),
    float(df[feature_names[3]].max()),
    float(df[feature_names[3]].mean())
)

input_data = pd.DataFrame(
    [[sepal_length, sepal_width, petal_length, petal_width]],
    columns=feature_names
)

# -----------------------------
# Main App
# -----------------------------
st.title("🌸 Iris Flower Species Prediction App")

st.write(
    "Use the sliders in the sidebar to enter flower measurements "
    "and predict the **Iris species** using a Random Forest model."
)

st.subheader("🔢 Input Features")
st.dataframe(input_data, use_container_width=True)

# -----------------------------
# Prediction
# -----------------------------
if st.sidebar.button("Predict 🌼"):
    prediction = model.predict(input_data)[0]
    probabilities = model.predict_proba(input_data)[0]

    st.subheader("✅ Prediction Result")
    st.success(f"**Predicted Species:** {target_names[prediction]}")

    st.subheader("📊 Prediction Probabilities")
    prob_df = pd.DataFrame({
        "Species": target_names,
        "Probability": probabilities
    })
    st.bar_chart(prob_df.set_index("Species"))

# -----------------------------
# Dataset preview
# -----------------------------
st.subheader("📄 Iris Dataset Sample")
st.dataframe(df.sample(10), use_container_width=True)

with st.expander("📘 Iris Dataset Description"):
    st.text(load_iris().DESCR)
