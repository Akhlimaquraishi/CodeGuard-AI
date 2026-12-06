# 🛡️ CodeGuard AI – Python Code Review Dashboard

<p align="center">
  <strong>A Python Static Code Analysis and Code Review Dashboard</strong>
</p>

<p align="center">
  <a href="https://codeguard-ai-akhlima.streamlit.app/">🚀 Live Demo</a> •
  <a href="https://github.com/Akhlimaquraishi/CodeGuard-AI">💻 GitHub Repository</a>
</p>

---

## 📌 Project Overview

**CodeGuard AI** is a Python-based code review dashboard built with Streamlit. It analyzes Python source code and identifies common coding issues, potential security risks, and programming mistakes.

The application uses Python's Abstract Syntax Tree (AST) and rule-based analysis to inspect source code and generate understandable findings with severity levels.

It provides a simple and interactive interface where developers can review their Python code and download a report of the analysis.

## 🌐 Live Application

**Try CodeGuard AI here:**

👉 https://codeguard-ai-akhlima.streamlit.app/

## ✨ Key Features

- **Python Code Analysis:** Analyze Python source code through an interactive dashboard.
- **Issue Detection:** Identify common programming mistakes and potential code risks.
- **Security Checks:** Detect patterns such as hardcoded passwords, unsafe `eval()` and `exec()` usage, and SQL string concatenation.
- **Error Detection:** Identify possible division-by-zero issues and other coding concerns.
- **Severity Classification:** Organize findings according to their severity.
- **Interactive Dashboard:** View code review results through a clean Streamlit interface.
- **Report Generation:** Download code review findings as a Markdown report.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web dashboard |
| AST | Python source code analysis |
| Regular Expressions | Pattern-based checks |
| Git & GitHub | Version control and project hosting |

## ⚙️ How It Works

1. Enter or paste Python source code into the application.
2. Click the Review Code button.
3. The application analyzes the code using AST and predefined rules.
4. Detected issues are displayed with severity classifications.
5. Review the findings and download the generated report.

## 📂 Project Structure

```text
CodeGuard-AI/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 💻 Installation and Setup

Follow these steps to run CodeGuard AI locally.

**1. Clone the repository**

```bash
git clone https://github.com/Akhlimaquraishi/CodeGuard-AI.git
```

**2. Open the project directory**

```bash
cd CodeGuard-AI
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the application**

```bash
python -m streamlit run app.py
```

**5. Open the local application**

```text
http://localhost:8501
```

## 🎯 Project Objectives

- Understand Python static code analysis.
- Explore AST-based source code inspection.
- Identify common programming and security-related coding patterns.
- Build an interactive developer tool using Streamlit.
- Practice Python development, debugging, and application deployment.

## ⚠️ Current Limitations

CodeGuard AI is an educational MVP and uses predefined rule-based checks. It is not a full security scanner, does not execute or sandbox submitted code, and does not use a trained AI/ML model.

Its findings should be treated as suggestions for code review, not as a guarantee that code is secure or error-free.

## 🚀 Future Improvements

- Add more advanced static analysis rules.
- Integrate machine learning-based code analysis.
- Support additional programming languages.
- Add code quality scoring.
- Provide more detailed recommendations for detected issues.
- Improve report generation and analysis history.

## 👩‍💻 Author

**Akhlima Quraishi**

Aspiring Software Engineer | Python Developer | AI/ML Enthusiast

- GitHub: https://github.com/Akhlimaquraishi
- Project Repository: https://github.com/Akhlimaquraishi/CodeGuard-AI
- Live Demo: https://codeguard-ai-akhlima.streamlit.app/

---

<p align="center">
  <strong>Built with Python and Streamlit ❤️</strong>
</p>
