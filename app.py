import streamlit as st
import pandas as pd

st.title("Meri AI Data Analyst 💚")

file = st.file_uploader("Apni CSV File Yaha Daalo", type=["csv"])

if file is not None:
    df = pd.read_csv(file)
    
    st.write("Tera Data:")
    st.write(df)

    product = st.selectbox("Kaunsa Product dekhna hai?", df['Product'].unique())

    result = df[df['Product'] == product]
    st.write(result)

    st.success(f"Total Sales: {result['Sales'].sum()}")
else:
    st.info("Pehle upar se file upload karo!")