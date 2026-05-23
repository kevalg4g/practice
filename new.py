
import pandas as pd
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt

# Page title
st.set_page_config(page_title="Fraud Detection Dashboard")

st.title("💳 Fraud Detection Dashboard")

# Load dataset
df = pd.read_csv(r"C:\Users\dell\Desktop\dataset.csv")

# Show basic information
st.subheader("Dataset Overview")

st.write("Total Transactions:", len(df))
st.write("Fraud Cases:", len(df[df["Is Fraudulent"] == 1]))
st.write("Normal Cases:", len(df[df["Is Fraudulent"] == 0]))

# Display dataset
st.subheader("Dataset Preview")
st.dataframe(df.head())

# Fraud count graph
st.subheader("Fraud vs Normal Transactions")

fraud_count = df["Is Fraudulent"].value_counts()

fig, ax = plt.subplots()

ax.bar(
    ["Normal","Fraud"],
    fraud_count
)

ax.set_ylabel("Count")
ax.set_title("Fraud Analysis")

st.pyplot(fig)

# Transaction type analysis
st.subheader("Transaction Types")

transaction_count = df["Payment Method"].value_counts()

fig2, ax2 = plt.subplots()

ax2.pie(
    transaction_count,
    labels=transaction_count.index,
    autopct="%1.1f%%"
)

st.pyplot(fig2)