# CodeGuard AI

A beginner-friendly Python code review MVP built with Streamlit.

## Features
- Python syntax parsing with `ast`
- Rule-based checks for possible division by zero, `eval`, `exec`, hardcoded secrets, SQL string concatenation, bare `except`, user input, and long lines
- Severity labels, suggested fixes, and downloadable Markdown report

## Run on Windows

Open this folder in VS Code, then open Terminal > New Terminal and run:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL shown in the terminal, usually http://localhost:8501.

## Limitations
This is a static-analysis MVP using Python AST and simple rules. It does not call an AI model, execute submitted code, or guarantee vulnerability detection. Do not paste secrets or run untrusted code. Add tests, sandboxing, and an LLM review layer before production use.
