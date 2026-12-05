# Loan Application Eligibility Checker

 **Live App:** [Click here to test the Loan Application Checker](https://python-project-jluokunvdybcmwxlzse7hk.streamlit.app/)

## Project Overview
An end-to-end Python and Streamlit web application that automates loan underwriting decisions using object-oriented business rules. Users can evaluate individual loan applicants in real time or upload a CSV file to process batch applications.


##  Underwriting Rules (`loan_application` Class)
Each applicant is evaluated sequentially against three core banking policy criteria:
1. **Minimum Age Requirement:** Applicants must be **over 18 years old**.
2. **Minimum Credit Score:** Applicants must have a credit score of **700 or higher**.
3. **Debt-to-Income (DTI) Ratio:** Calculated as `(debt / income) × 100`. Applicants must maintain a **DTI below 40%** to qualify for approval.

---

## Features
* **Single Applicant Check:** Interactive form to input applicant details (`full_name`, `address`, `age`, `credit_score`, `income`, `debt`) and receive an instant **Approved** or **Rejected** decision with the exact reason.
* **Batch CSV Processing:** Automatically evaluates `loan_applicants.csv` on load and allows users to upload their own CSV files for bulk decisioning.

---

## Repository Structure
* `app.py` — Streamlit web application and `loan_application` underwriting logic.
* `loan_applicants.csv` — Sample dataset of 30 loan applicants for batch testing.
* `python project.ipynb` — Original Jupyter Notebook prototype and batch evaluation script.
* `requirements.txt` — Python dependencies (`streamlit`, `pandas`).

---

## Tech Stack & Local Setup
* **Tools:** Python 3, Pandas, Streamlit
* **Run Locally:**
  ```bash
  git clone https://github.com<Divyak1110/Python-Project>.git
  cd <Divyak1110/Python-Project>
  pip install -r requirements.txt
  streamlit run app.py
  ```

