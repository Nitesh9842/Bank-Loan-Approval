# Bank Loan Approval Analysis Using Python

A complete beginner-friendly Python data analysis and visualization project outlining the key determinators of bank loan approval outcomes. 

## Tools Used
- **Python** (Core language)
- **Pandas** (Data manipulation, loading, and handling missing items)
- **Matplotlib & Seaborn** (Graph generation and visualization)
- **Jupyter Notebook** (Code experimentation and markdown explanation)

## Steps to Run
1. Open up a terminal/command prompt.
2. Ensure you have the required Python modules installed:
   ```bash
   pip install pandas matplotlib seaborn jupyter
   ```
3. Provide the full data experience by going into the `src/` direction and running the Python script directly. It will cleanly build the graphs inside `outputs/graphs`.
   ```bash
   cd src
   python analysis.py
   ```
4. Optionally, dive into the interactive code execution structure by booting up Jupyter Notebook from the project root and clicking on `notebook/bank_loan_analysis.ipynb`.
   ```bash
   jupyter notebook
   ```

## Key Insights
1. **Volume of Approval:** More loans are approved overall than rejected.
2. **Gender Factor:** Men apply for loans significantly more than women, but both share similar approval probability rates.
3. **Applicant Earnings:** Most applicants reside in lower-middle income classes, forming a right-skewed peak.
4. **Crucial Conclusion:** **Credit History is the most critical and dominant factor**. Favorable credit history ensures loan approval, whereas unfavorable credit leads directly to loan rejection.
