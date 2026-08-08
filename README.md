# QueryVerse-AI
QueryVerse AI is an LLM-powered SQL learning assistant that converts natural language into SQL queries, explains SQL concepts in simple language, and helps identify and correct SQL errors using the Gemini API. Built with Python and Streamlit.

## ✨ Features
### 🧠 1. Natural Language → SQL

Describe your requirement in simple English.

Example:

> Show employees who earn more than 50000.

QueryVerse AI generates:

```sql
SELECT *
FROM employees
WHERE salary > 50000;
