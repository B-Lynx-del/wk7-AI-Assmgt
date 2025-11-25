# Ethical AI Assignment – Part 3: COMPAS Bias Audit

This project audits the **COMPAS Recidivism Dataset** for racial bias using Python and IBM’s **AI Fairness 360 (AIF360)** toolkit.  
It includes code, visualizations, and a written audit report.

---

## 📂 Folder Structure

ethical_ai_assignment/ │ ├── ethical_ai_assignment.md # Written answers for Parts 1–4 + Bonus Task ├── compas_audit.py # Python script for COMPAS bias audit ├── compas_bias_audit.png # Visualization output (auto-generated) ├── compas_audit_report.txt # Text report (auto-generated) └── README.md # Instructions (this file)

Code

---

## ⚙️ Requirements

Install dependencies before running the audit:

```bash
pip install aif360 seaborn matplotlib pandas numpy scikit-learn
▶️ How to Run
Open the folder in VS Code.

Run the script in terminal:

bash
python compas_audit.py
Outputs:

Console: Fairness metrics table + full audit report.

File: compas_bias_audit.png (visualizations).

File: compas_audit_report.txt (text report).

📊 What the Script Does
Data Simulation: Creates synthetic COMPAS-like dataset with injected bias.

Fairness Metrics: Calculates false positive/negative rates, predictive parity, accuracy, and disparate impact.

Visualizations: Generates histograms and bar charts comparing racial disparities.

Audit Report: Prints and saves a structured report with findings, root causes, and remediation recommendations.

📝 Deliverables
Code: compas_audit.py

Visuals: compas_bias_audit.png

Report: compas_audit_report.txt

Written Assignment: ethical_ai_assignment.md

📌 Notes
The dataset here is synthetic for demonstration.

In practice, replace with the actual COMPAS dataset from ProPublica’s analysis.

Regular audits and fairness checks are essential for ethical AI deployment.

Code

---


