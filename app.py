import streamlit as st
import pandas as pd
import duckdb
from google import genai
import plotly.express as px

st.title("Meri AI Data Analyst 💚🤖")

# Yaha apni API Key daalo - GitHub pe daalte time isko hata dena!
#model = genai.GenerativeModel("gemini-1.5-flash")

client = genai.Client(api_key="API KEY")

file = st.file_uploader("CSV ya Excel File Daalo", type=["csv", "xlsx"])

if file is not None:
    if file.name.endswith(".csv"):
        df = pd.read_csv(file)
    else:
        df = pd.read_excel(file)

    st.write("Tera Data:")
    st.write(df)

    st.subheader("AI se Kuch Bhi Pucho 💬")
    st.write("Jaise: 'Sabse zyada bikne wala product kaun sa hai?'")
    question = st.text_input("Apna Question Likho:")

    if st.button("AI se Pucho"):
        if question:
            # 1. Question -> SQL
            prompt_sql = f"""
            Table ka naam 'df' hai.
            Columns: {list(df.columns)}
            Sample data: {df.head(3).to_string()}

            User Question: {question}

            Sirf ek SQL query likho, koi extra baat mat karo, koi ``` mat lagao.
            Example: SELECT Product, SUM(Sales) as Total FROM df GROUP BY Product ORDER BY Total DESC
            """
            with st.spinner("AI SQL bana raha hai..."):
                sql_response = client.models.generate_content(model="gemini-3.8-flash", contents=prompt_sql)
                sql_query = sql_response.text.replace("```sql", "").replace("```", "").strip()
                
                st.write("AI ne ye SQL banaya:")
                st.code(sql_query)

                try:
                    # 2. SQL ko DuckDB pe chalao
                    result_df = duckdb.sql(sql_query).df()
                    st.write("Jawab:")
                    st.write(result_df)

                    # 3. Chart - Agar 2 column hai to Chart banao
                    if len(result_df.columns) >= 2:
                        x_col = result_df.columns[0]
                        y_col = result_df.columns[1]
                        fig = px.bar(result_df, x=x_col, y=y_col, title="AI ka Chart 📊")
                        st.plotly_chart(fig)

                    # 4. Simple Language me Insight
                    prompt_insight = f"""
                    Question: {question}
                    Answer Data: {result_df.to_string()}
                    Isko 3 line me bahut simple Hindi/Hinglish me samjhao, jaise dost ko samjhate hai.
                    """
                    insight = client.models.generate_content(model="gemini-3.8-flash", contents=prompt_insight)
                    st.success(insight.text)

                except Exception as e:
                    st.error(f"SQL me galti ho gayi: {e}")
                    st.info("Dobara thoda alag tarike se puch ke dekho!")
else:
    st.info("Pehle file upload karo!")