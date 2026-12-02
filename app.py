import streamlit as st
import mysql.connector
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

st.set_page_config(
    page_title="QuickCommerce AI",
    page_icon="🚚",
    layout="wide"
)

st.title("🚚 QuickCommerce AI")
st.subheader("Delivery Analytics & Delay Prediction")


connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="bhavasql@0906",
    database="quickcommerce"
)

df = pd.read_sql(
    "SELECT * FROM orders",
    connection
)

connection.close()

# Business metrics
total = len(df)
delayed = int(df["is_delayed"].sum())
on_time = total - delayed
average = df["delivery_minutes"].mean()

# KPI cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Orders", total)
col2.metric("Delayed Orders", delayed)
col3.metric("On-time Orders", on_time)
col4.metric("Average Delivery", f"{average:.2f} min")

st.divider()

# Charts
st.header("Delivery Analytics")

left, right = st.columns(2)

with left:
    st.subheader("Orders by Traffic")
    traffic_data = df["traffic"].value_counts()
    st.bar_chart(traffic_data)

with right:
    st.subheader("Delivery Status")
    status_data = pd.Series({
        "Delayed": delayed,
        "On Time": on_time
    })
    st.bar_chart(status_data)

st.subheader("Average Delivery Time by Traffic")

traffic_time = df.groupby(
    "traffic"
)["delivery_minutes"].mean()

st.bar_chart(traffic_time)

st.divider()

# Train model
st.header("AI Delivery Delay Prediction")

X = df[["distance_km", "traffic", "weather"]]
y = df["is_delayed"]

preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown="ignore"),
         ["traffic", "weather"])
    ],
    remainder="passthrough"
)

model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression())
])

model.fit(X, y)

# User inputs
distance = st.number_input(
    "Delivery Distance (KM)",
    min_value=0.1,
    max_value=50.0,
    value=10.0
)

traffic = st.selectbox(
    "Traffic",
    ["Low", "Medium", "High"]
)

weather = st.selectbox(
    "Weather",
    ["Clear", "Rainy", "Cloudy"]
)

if st.button("Predict Delivery Risk"):
    new_order = pd.DataFrame([{
        "distance_km": distance,
        "traffic": traffic,
        "weather": weather
    }])

    prediction = model.predict(new_order)[0]
    probability = model.predict_proba(new_order)[0][1]

    st.metric(
        "Estimated Delay Probability",
        f"{probability * 100:.1f}%"
    )

    if prediction == 1:
        st.warning("This delivery may be delayed!")
    else:
        st.success("This delivery may arrive on time!")