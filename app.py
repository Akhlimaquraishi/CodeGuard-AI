
import ast
import streamlit as st

st.set_page_config(
    page_title="CodeGuard AI",
    page_icon="🛡️",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #080d19;
    color: #e2e8f0;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.hero {
    background: linear-gradient(120deg,#111c35,#142a50);
    border: 1px solid #263b60;
    border-radius: 20px;
    padding: 30px;
    margin-bottom: 25px;
}

.hero h1 {
    color: #ffffff;
    font-size: 36px;
    font-weight: 800;
    margin: 0;
}

.hero p {
    color: #a5b4fc;
    font-size: 15px;
    margin-top: 8px;
}

.section-title {
    color: #f1f5f9;
    font-size: 21px;
    font-weight: 700;
    margin: 24px 0 12px;
}

.metric-card {
    background: #111a2b;
    border: 1px solid #263449;
    border-radius: 15px;
    padding: 19px;
    min-height: 105px;
}

.metric-label {
    color: #94a3b8;
    font-size: 13px;
}

.metric-value {
    color: #ffffff;
    font-size: 30px;
    font-weight: 800;
    margin-top: 7px;
}

.editor-card {
    background: #111a2b;
    border: 1px solid #263449;
    border-radius: 16px;
    padding: 20px;
}

.finding-card {
    background: #111a2b;
    border: 1px solid #29384e;
    border-radius: 13px;
    padding: 18px;
    margin-bottom: 12px;
}

.finding-title {
    color: #f8fafc;
    font-size: 16px;
    font-weight: 700;
}

.finding-detail {
    color: #cbd5e1;
    font-size: 14px;
    margin-top: 10px;
    line-height: 1.6;
}

.finding-fix {
    color: #a5f3fc;
    font-size: 14px;
    margin-top: 10px;
}

.stTextArea textarea {
    background: #080f1d !important;
    color: #e2e8f0 !important;
    border: 1px solid #34445d !important;
    border-radius: 12px !important;
    font-family: monospace !important;
}

.stButton button, .stDownloadButton button {
    border-radius: 10px;
    font-weight: 700;
    min-height: 45px;
}

div[data-testid="stExpander"] {
    background: #111a2b;
    border: 1px solid #29384e;
    border-radius: 12px;
}

div[data-testid="stExpander"] details summary,
div[data-testid="stExpander"] details summary p,
div[data-testid="stExpander"] details summary span {
    color: #ffffff !important;
}

div[data-testid="stExpander"] details div {
    color: #cbd5e1;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>🛡️ CodeGuard AI</h1>
    <p>Intelligent Python Code Review · Bug Detection · Security Analysis</p>
    <p>Analyze your code. Discover risks. Improve quality.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown("## 🛡️ CodeGuard AI")
    st.caption("Developer Security Toolkit")
    st.divider()
    st.markdown("### Navigation")
    st.markdown("🔍 Code Review")
    st.markdown("📊 Analysis Dashboard")
    st.markdown("📄 Export Reports")
    st.divider()
    st.markdown("### Technology")
    st.caption("Python · AST · Streamlit")
    st.caption("Static Code Analysis")


# ---------------- DEFAULT CODE ----------------

default_code = '''import os

def calculate_average(numbers):
    total = 0
    for number in numbers:
        total += number
    return total / len(numbers)

password = "admin123"

query = "SELECT * FROM users WHERE name = '" + input("Name: ") + "'"

print(calculate_average([10, 20, 30]))
'''


# ---------------- CODE REVIEW ENGINE ----------------

def review_python(source):
    findings = []

    try:
        tree = ast.parse(source)
    except SyntaxError as exc:
        return [{
            "severity": "High",
            "title": "Syntax Error",
            "detail": f"{exc.msg} (line {exc.lineno})",
            "fix": "Correct the syntax near the reported line."
        }]

    for node in ast.walk(tree):

        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            findings.append({
                "severity": "Medium",
                "title": "Possible Division by Zero",
                "detail": f"Division operation found on line {node.lineno}.",
                "fix": "Validate the denominator before dividing."
            })

        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "eval":
                findings.append({
                    "severity": "High",
                    "title": "Unsafe eval() Usage",
                    "detail": f"eval() found on line {node.lineno}.",
                    "fix": "Avoid eval() and use safer parsing methods."
                })

            if node.func.id == "exec":
                findings.append({
                    "severity": "High",
                    "title": "Unsafe exec() Usage",
                    "detail": f"exec() found on line {node.lineno}.",
                    "fix": "Avoid executing dynamically supplied code."
                })

            if node.func.id == "input":
                findings.append({
                    "severity": "Low",
                    "title": "Input Validation Required",
                    "detail": f"User input found on line {node.lineno}.",
                    "fix": "Validate and sanitize user-provided data."
                })

    for i, line in enumerate(source.splitlines(), start=1):
        s = line.strip().lower()

        if any(token in s for token in [
            "password =", "api_key =", "secret ="
        ]):
            findings.append({
                "severity": "High",
                "title": "Possible Hardcoded Secret",
                "detail": f"Possible credential found on line {i}.",
                "fix": "Use environment variables for secrets."
            })

        if "select " in s and "+" in s:
            findings.append({
                "severity": "High",
                "title": "Possible SQL Injection",
                "detail": f"SQL string concatenation found on line {i}.",
                "fix": "Use parameterized SQL queries."
            })

        if s.startswith("except:"):
            findings.append({
                "severity": "Medium",
                "title": "Bare Except Clause",
                "detail": f"Bare except found on line {i}.",
                "fix": "Catch specific exception types."
            })

        if len(line) > 100:
            findings.append({
                "severity": "Low",
                "title": "Long Line",
                "detail": f"Line {i} contains {len(line)} characters.",
                "fix": "Break long expressions into smaller lines."
            })

    if not findings:
        findings.append({
            "severity": "Info",
            "title": "No Basic Issues Detected",
            "detail": "No patterns covered by this demo were detected.",
            "fix": "Add unit tests and use dedicated security tools."
        })

    return findings


# ---------------- CODE EDITOR ----------------

st.markdown('<div class="section-title">🔍 Code Analysis Workspace</div>',
            unsafe_allow_html=True)

st.markdown("Paste your Python source code below to start reviewing.")

code = st.text_area(
    "Python Source Code",
    value=default_code,
    height=320,
    label_visibility="collapsed",
    placeholder="Paste your Python code here..."
)

if st.button("🚀 Analyze My Code", type="primary",
             use_container_width=True):
    st.session_state["findings"] = review_python(code)
    st.session_state["reviewed_code"] = code


# ---------------- RESULTS ----------------

if (
    "findings" in st.session_state
    and st.session_state.get("reviewed_code") == code
):

    findings = st.session_state["findings"]

    high = sum(x["severity"] == "High" for x in findings)
    medium = sum(x["severity"] == "Medium" for x in findings)
    low = sum(x["severity"] == "Low" for x in findings)

    st.markdown(
        '<div class="section-title">📊 Analysis Dashboard</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    metrics = [
        (c1, "Total Findings", len(findings)),
        (c2, "High Severity", high),
        (c3, "Medium Severity", medium),
        (c4, "Low Severity", low)
    ]

    for col, label, value in metrics:
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">🧾 Review Findings</div>',
        unsafe_allow_html=True
    )

    for item in findings:

        severity = item["severity"]

        colors = {
            "High": "#f87171",
            "Medium": "#fbbf24",
            "Low": "#38bdf8",
            "Info": "#4ade80"
        }

        color = colors.get(severity, "#94a3b8")

        st.markdown(f"""
        <div class="finding-card">
            <div class="finding-title">
                <span style="color:{color}">● {severity}</span>
                &nbsp; {item["title"]}
            </div>
            <div class="finding-detail">{item["detail"]}</div>
            <div class="finding-fix">
                💡 Suggested Fix: {item["fix"]}
            </div>
        </div>
        """, unsafe_allow_html=True)

    report = "# CodeGuard AI - Code Review Report\n\n"
    report += (
        f"Total: {len(findings)} | High: {high} | "
        f"Medium: {medium} | Low: {low}\n\n"
    )

    for item in findings:
        report += (
            f'## {item["severity"]}: {item["title"]}\n'
            f'{item["detail"]}\n\n'
            f'Suggested fix: {item["fix"]}\n\n'
        )

    st.download_button(
        "⬇️ Download Review Report",
        report,
        file_name="CodeGuard_AI_Report.md",
        mime="text/markdown",
        use_container_width=True
    )


# ---------------- FOOTER ----------------

st.divider()

st.markdown("""
<div style="text-align:center; color:#64748b; padding:15px;">
    <b>🛡️ CodeGuard AI</b><br>
    Python Static Analysis · Built with Python & Streamlit
    <br><br>
    <small>Demo MVP: Rule-based static checks, not a full AI model
    or complete security scanner. Findings require human verification.</small>
</div>
""", unsafe_allow_html=True)
