import streamlit as st
import pandas as pd

# Your exact class
class loan_application:
    def __init__(self, full_name, address, age, credit_score, income, debt):
        self.full_name = full_name
        self.address = address
        self.age = age
        self.credit_score = credit_score
        self.income = income
        self.debt = debt

    def eligibility_calculation(self):
        if self.age <= 18:
            return False
        elif self.credit_score < 700:
            return False
        else:
            return True

    def debt_to_income(self):
        if self.credit_score >= 700:
            if self.income == 0:
                return 100
            return (self.debt / self.income) * 100
        return 999

    def decision(self):
        if self.age <= 18:
            return "Rejected: Applicant is under the minimum age requirement"
        if self.credit_score < 700:
            return "Rejected: Credit score below 700"
        ratio = self.debt_to_income()
        if ratio >= 40:
            return "Rejected: High debt-to-income ratio"
        return "Approved"

# --- Web Page Interface ---
st.title("Loan Application Checker")

# Option A: Check a single applicant
st.subheader("Check a Single Applicant")
name = st.text_input("Full Name", "John Doe")
address = st.text_input("Address", "123 Main St")
age = st.number_input("Age", min_value=1, max_value=120, value=30)
credit_score = st.number_input("Credit Score", min_value=300, max_value=850, value=720)
income = st.number_input("Monthly Income ($)", min_value=0.0, value=5000.0)
debt = st.number_input("Monthly Debt ($)", min_value=0.0, value=1000.0)

if st.button("Check Eligibility"):
    applicant = loan_application(name, address, age, credit_score, income, debt)
    result = applicant.decision()
    if result == "Approved":
        st.success(result)
    else:
        st.error(result)

st.divider()

# Option B: Run on your sample CSV or upload a new one
st.subheader("Batch Check (CSV File)")
uploaded_file = st.file_uploader("Upload a CSV file (or leave empty to test with sample data)", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    df = pd.read_csv("loan_applicants.csv")

df["Result"] = df.apply(
    lambda row: loan_application(
        row["full_name"], row["address"], row["age"], row["credit_score"], row["income"], row["debt"]
    ).decision(),
    axis=1,
)
st.dataframe(df[["full_name", "Result"]], use_container_width=True)
