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


## 🛠️ Technologies Used

| Technology | Purpose |
| :--- | :--- |
| Python | Application logic & backend processing |
| Streamlit | Web application interface |
| Gemini API | Large Language Model integration |
| python-dotenv | Environment variable & API key security |
| SQL | Query generation, explanation, and error correction |
| Git & GitHub | Source code control & repository hosting |


## ⚙️ Installation & Setup
1. Clone the repository

```sql
git clone https://github.com/YOUR_USERNAME/QueryVerseAI.git
```
Move into the project directory:

```sql
cd QueryVerseAI
```

2. Create a virtual environment
Windows
```sql
python -m venv .venv
```
Activate it:

Command Prompt
```sql
.venv\Scripts\activate
```
PowerShell
```sql
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies
```sql
pip install -r requirements.txt
```
```sql
SELEC * FORM employees;
```











