import streamlit as st
import pandas as pd

st.title("Meri AI Data Analyst 💚")

file = st.file_uploader("Koi bhi CSV File Daalo", type=["csv"])

if file is not None:
    df = pd.read_csv(file)
    
    st.write("Tera Data:")
    st.write(df)

    st.subheader("Data ki Jankari 📋")
    st.write(f"Total Rows: {len(df)} | Total Columns: {len(df.columns)}")
    st.write(df.describe())

    # Smart Columns nikalna
    number_cols = df.select_dtypes(include=['number']).columns.tolist()
    text_cols = df.select_dtypes(include=['object']).columns.tolist()

    st.subheader("Apna Chart Banao 📊")

    if len(text_cols) > 0 and len(number_cols) > 0:
        x_col = st.selectbox("Kis cheez ke hisab se dekhna hai? (X-Axis)", text_cols)
        y_col = st.selectbox("Kya dekhna hai? (Number wala)", number_cols)
        chart_type = st.selectbox("Kaisa Chart chahiye?", ["Bar Chart", "Line Chart"])

        chart_data = df.groupby(x_col)[y_col].sum()

        if chart_type == "Bar Chart":
            st.bar_chart(chart_data)
        else:
            st.line_chart(chart_data)

        st.success(f"Total {y_col}: {df[y_col].sum()}")
    else:
        st.warning("Is file me Chart banane ke liye ek Naam wala aur ek Number wala column chahiye!")

else:
    st.info("Pehle upar se file upload karo!")