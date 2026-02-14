import streamlit as st
import pandas as pd

st.title("AI Smart Data Pipeline Dashboard")

df = pd.read_csv("processed_data.csv")

st.subheader("Processed Data")
st.write(df)

st.subheader("Detected Anomalies")
anomalies = df[df["anomaly"] == -1]
st.write(anomalies)

st.subheader("Temperature & Humidity Trends")
st.line_chart(df[["temperature", "humidity"]])
