# AI Resume Analyzer MVP

This is a simple Streamlit app that analyzes a PDF resume using Google Gemini.
It extracts text from the uploaded PDF, sends it to Gemini, and displays:

- Professional Summary
- Technical Skills
- Strengths
- Weaknesses
- Resume Improvement Suggestions

Job description matching is intentionally not included in this MVP.

## Project Structure

```text
ai-resume-analyzer/
├── app.py
├── resume_parser.py
├── analyzer.py
├── prompts.py
├── .env.example
├── requirements.txt
└── README.md
```

## Setup

```bash
python -m venv .venv
pip install -r requirements.txt
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
Copy-Item .env.example .env
```

Add your Gemini API key to `.env`:

```text
GOOGLE_API_KEY=your_gemini_api_key_here
```

## Run

 jnkdkldj
```bash
streamlit run app.py
```
