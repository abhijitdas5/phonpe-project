import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import pymysql

# Database Connection
connection = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="phonepe_db"
)

# Read Data
query = "SELECT * FROM transactions"
df = pd.read_sql(query, connection)

# Title
st.title("PhonePe Transaction Dashboard")

# Show Data
st.subheader("Transaction Data")
st.dataframe(df)

# Total Amount
total_amount = df["amount"].sum()
st.metric("Total Amount", total_amount)

# Transaction Type Chart
st.subheader("Transaction Types")

fig, ax = plt.subplots()
ax.bar(df["type"], df["amount"])

st.pyplot(fig)

# Pie Chart
st.subheader("Transaction Count Share")

fig2, ax2 = plt.subplots()
ax2.pie(df["count"], labels=df["type"], autopct="%1.1f%%")

st.pyplot(fig2)

# Close Connection
connection.close()