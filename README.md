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
```

### 📖 2. SQL Explanation

Paste an SQL query and QueryVerse AI explains it in simple language.

Example:
```sql
SELECT name, salary
FROM employees
WHERE salary > 50000;
```
The AI explains:

- SELECT → selects the required columns
- FROM → specifies the table
- WHERE → filters the records
- salary > 50000 → selects employees earning more than 50000

This makes the application useful for beginners who are learning SQL.

### 🛠️ 3. SQL Error Fixer

Paste an incorrect SQL query and the AI identifies possible mistakes and provides a corrected version.

Example:

```sql
SELEC * FORM employees;
```
The AI can identify:

Incorrect SELECT keyword
Incorrect FROM keyword

and provide the corrected query.











