import streamlit as st

from llm import ask_gemini
from prompts import (
    SQL_GENERATOR_PROMPT,
    SQL_EXPLAIN_PROMPT,
    SQL_ERROR_PROMPT
)

st.set_page_config(
    page_title="QueryVerse AI",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>
.main{
    padding-top:20px;
}
.stButton>button{
    width:100%;
    border-radius:10px;
    height:45px;
    font-size:16px;
}
textarea{
    font-size:16px;
}
.output{
    background:#f5f5f5;
    padding:20px;
    border-radius:10px;
}
</style>
""", unsafe_allow_html=True)

st.title("🤖 QueryVerse AI")
st.divider()
st.sidebar.title("Navigation")

option = st.sidebar.radio(

    "Choose Feature",
    [
        "SQL Generator",
        "SQL Explainer",
        "SQL Error Fixer"
    ]
)

if option == "SQL Generator":

    st.header("English ➜ SQL")

    user_input = st.text_area("Enter your request",
        placeholder="Example : Show employees earning more than 50000")
    
    if st.button("Generate SQL"):
        if user_input == "":
            st.warning("Please enter your request.")

        else:
            prompt = SQL_GENERATOR_PROMPT + user_input

            with st.spinner("Generating SQL..."):
                answer = ask_gemini(prompt)

            st.success("Generated Successfully")
            st.code(answer, language="sql")


elif option == "SQL Explainer":
    st.header("Explain SQL")

    sql_query = st.text_area("Paste SQL Query",
        height=200,placeholder="SELECT * FROM employees;")

    if st.button("Explain SQL"):
        if sql_query == "":
            st.warning("Please enter SQL.")

        else:
            prompt = SQL_EXPLAIN_PROMPT + sql_query
            with st.spinner("Explaining..."):
                answer = ask_gemini(prompt)

            st.success("Done")
            st.write(answer)


elif option == "SQL Error Fixer":
    st.header("Fix SQL Errors")

    sql_query = st.text_area("Paste Incorrect SQL",
        height=200,placeholder="SELEC * FORM employees")

    if st.button("Fix SQL"):
        if sql_query == "":
            st.warning("Please enter SQL.")

        else:
            prompt = SQL_ERROR_PROMPT + sql_query

            with st.spinner("Finding Errors..."):
                answer = ask_gemini(prompt)

            st.success("Completed")
            st.write(answer)
