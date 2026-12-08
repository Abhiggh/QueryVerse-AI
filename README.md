<h1 align="center">QueryVerse-AI</h1>
<p align="center"> <a href="https://queryverse-ai.streamlit.app/"><strong>🚀 Launch Live Streamlit App</strong></a></p>

QueryVerse AI is an LLM-powered SQL learning assistant that converts natural language into SQL queries, explains SQL concepts in simple language, and helps identify and correct SQL errors using the Gemini API. Built with Python and Streamlit.


## ✨ Features
### 🧠 1. SQL Generator 

Describe your requirement in simple English.

Example:

> Show employees who earn more than 50000.

QueryVerse AI generates:

```sql
SELECT *
FROM employees
WHERE salary > 50000;
```
<img width="1791" height="908" alt="Screenshot 2026-08-08 195638" src="https://github.com/user-attachments/assets/6d394582-45c7-4f7c-8629-d585e07afa9d" />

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
<img width="1783" height="897" alt="Screenshot 2026-08-08 195754" src="https://github.com/user-attachments/assets/0ba1d275-2970-4bee-86be-ba8c40b1f2f2" />
<img width="1806" height="912" alt="Screenshot 2026-08-08 195841" src="https://github.com/user-attachments/assets/e2916960-217b-4d92-a4d5-774cc7c6553a" />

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
<img width="1782" height="882" alt="Screenshot 2026-08-08 195923" src="https://github.com/user-attachments/assets/abadb0bc-6710-4d4c-8e2f-ea736abfeeba" />
<img width="1821" height="898" alt="Screenshot 2026-08-08 195940" src="https://github.com/user-attachments/assets/c18d74d8-3bee-4282-98fb-d508394aed08" />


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
Prerequisites:
Before running the project, make sure you have:
- Python 3.10+
- Git
- A Gemini API key

1. Clone the repository

```bash
git clone https://github.com/Abhiggh/QueryVerse-AI.git
```
Move into the project directory:

```bash
cd QueryVerse-AI
```

2. Create a virtual environment
Windows
```bash
python -m venv .venv
```
Activate the Environment

Command Prompt
```cmd
.venv\Scripts\activate
```
PowerShell
```powershell
.\.venv\Scripts\Activate.ps1
```
After activation, you should see:
```
(.venv)
```
at the beginning of your terminal.

3. Install dependencies
```bash
pip install -r requirements.txt
```


## 🔑 Gemini API Configuration

QueryVerse AI requires a Gemini API key to communicate with the LLM.

Create a .env file in the root directory:
```
GEMINI_API_KEY=YOUR_API_KEY_HERE
```
Replace:
```
YOUR_API_KEY_HERE
```
with your actual Gemini API key.


## ▶️ Running the Application

After activating the virtual environment and installing the dependencies, run:
```bash
streamlit run app.py
```


## 🧠 LLM Concepts Demonstrated

This project demonstrates practical usage of Large Language Models.

### LLM API Integration

The application sends user prompts to the Gemini API and receives generated responses.

### Prompt Engineering

Different prompts are created for different tasks:
- SQL Generation
- SQL Explanation
- SQL Error Correction

### Natural Language to SQL

The application demonstrates how an LLM can translate human language into a structured query language.

### AI-Assisted Learning

Instead of simply generating SQL, the application also explains queries and helps users understand SQL concepts.





