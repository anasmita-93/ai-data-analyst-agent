import streamlit as st
import pandas as pd
import duckdb
from google import genai
import plotly.express as px
import os
from dotenv import load_dotenv

load_dotenv()

st.title("AI Data Analyst Agent💚🤖")

if "history" not in st.session_state:
    st.session_state.history = []

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

file = st.file_uploader("CSV ya Excel File Daalo", type=["csv", "xlsx"])

if file is not None:
    if file.name.endswith(".csv"):
        df = pd.read_csv(file)
    else:
        df = pd.read_excel(file)

    st.write("Data inside the Given File:")
    st.write(df)

    st.subheader("Ask AI💬")
    st.write("Jaise: 'Sabse zyada bikne wala product kaun sa hai?'")
    question = st.text_input("Write your question:")

    if st.button("AI se Pucho"):
        if question:
            # Follow-up ke liye Puraani Baat-Cheet nikaalo
            history_text = ""
            for old_q, old_df, old_ins in st.session_state.history[-3:]:
                history_text += f"Pehla Question tha: {old_q}\n"

            # 1. Question -> SQL
            prompt_sql = f"""
            Table ka naam 'df' hai.
            Columns: {list(df.columns)}
            Sample data: {df.head(3).to_string()}

            Puraani Baat-Cheet:
            {history_text}

            User ka Naya Question: {question}

            Agar naya question adhoora hai jaise 'aur keyboard ka?', 'iska kya?', 'aur iska?' to puraani baat-cheet se samajh ke usko poora question banao.
            Jaise agar pehle 'mouse ki total sales' puchi thi aur ab 'aur keyboard ka?' pucha hai to matlab 'keyboard ki total sales' hai.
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
                    try:
                        insight = client.models.generate_content(model="gemini-3.8-flash", contents=prompt_insight)
                        insight_text = insight.text
                        st.success(insight_text)
                    except:
                        insight_text = "AI busy hai, par Jawab upar mil gaya hai!"
                        st.info(insight_text)
                    
                    st.session_state.history.append((question, result_df, insight_text))

                except Exception as e:
                    st.error(f"SQL me galti ho gayi: {e}")
                    st.info("Let's ask Question in another Way!")

    st.subheader("Puraani Baat-Cheet 💬")
    for q, ans_df, ins in st.session_state.history:
        st.write(f"Q: {q}")
        st.write(ans_df)
        st.success(ins)

    # --- Download Report Wala Code ---
    if len(st.session_state.history) > 0:
        report = "AI Data Analyst - Report\n\n"
        for q, ans_df, ins in st.session_state.history:
            report += f"Question: {q}\n"
            report += f"Answer:\n{ans_df.to_string()}\n"
            report += f"Insight: {ins}\n"
            report += "\n------------------------\n\n"
        
        st.download_button(
            label="Report Download Karo 📥",
            data=report,
            file_name="AI_Report.txt",
            mime="text/plain"
        )

    if st.button("Clear Chat History 🧹"):
        st.session_state.history = []
        st.rerun()

else:
    st.info("First Upload your File!")
