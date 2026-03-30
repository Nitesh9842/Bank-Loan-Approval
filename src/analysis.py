import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def main():
    """
    Main function to run the bank loan data analysis.
    This script is a simplified version of the Jupyter Notebook analysis.
    """
    # 1. Setup outputs directory for graphs and results
    outputs_dir = '../outputs/graphs'
    os.makedirs(outputs_dir, exist_ok=True)
    
    print("Loading the dataset...")
    # Load data using pandas
    df = pd.read_csv('../data/loan_data.csv')
    
    # ------------------
    # Data Cleaning
    # ------------------
    print("Cleaning the data...")
    # Fill missing values simply for numeric columns (median)
    df['LoanAmount'] = df['LoanAmount'].fillna(df['LoanAmount'].median())
    
    # Fill missing values simply for categorical/binary columns (mode)
    df['Credit_History'] = df['Credit_History'].fillna(df['Credit_History'].mode()[0])
    df['Gender'] = df['Gender'].fillna(df['Gender'].mode()[0])
    
    # ------------------
    # Exploratory Data Analysis (EDA)
    # ------------------
    print("Generating and saving graphs...")
    # Set plot aesthetic style
    plt.style.use('ggplot')
    sns.set_theme(style="whitegrid")
    
    # Graph 1: Loan Approval Count
    plt.figure(figsize=(6,4))
    sns.countplot(data=df, x='Loan_Status', palette='Set2')
    plt.title('Overall Loan Approval Count')
    plt.xlabel('Loan Status (Y = Approved, N = Not Approved)')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig(f'{outputs_dir}/loan_approval_count.png')
    plt.close()
    
    # Graph 2: Gender vs Loan Approval
    plt.figure(figsize=(6,4))
    sns.countplot(data=df, x='Gender', hue='Loan_Status', palette='Pastel1')
    plt.title('Gender vs Loan Approval')
    plt.xlabel('Gender')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig(f'{outputs_dir}/gender_vs_approval.png')
    plt.close()
    
    # Graph 3: Applicant Income Distribution
    plt.figure(figsize=(8,5))
    sns.histplot(data=df, x='ApplicantIncome', bins=30, kde=True, color='skyblue')
    plt.title('Applicant Income Distribution')
    plt.xlabel('Applicant Income ($)')
    plt.ylabel('Frequency')
    plt.tight_layout()
    plt.savefig(f'{outputs_dir}/applicant_income_distribution.png')
    plt.close()
    
    # Graph 4: Credit History vs Loan Approval
    plt.figure(figsize=(6,4))
    sns.countplot(data=df, x='Credit_History', hue='Loan_Status', palette='Set1')
    plt.title('Credit History vs Loan Approval')
    plt.xlabel('Credit History (1.0 = Good, 0.0 = Bad)')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig(f'{outputs_dir}/credit_history_vs_approval.png')
    plt.close()
    
    # ------------------
    # Save Results Documentation
    # ------------------
    print("Saving text results summary...")
    with open('../outputs/results.txt', 'w') as f:
        f.write("Bank Loan Approval Analysis Results\n")
        f.write("===================================\n\n")
        f.write(f"Total Applications Processed: {len(df)}\n\n")
        
        f.write("Key Insights from the Analysis:\n")
        f.write("- The bank approves a majority of the loan applications it receives.\n")
        f.write("- Male applicants strongly outnumber female applicants, but gender itself does not dictate loan refusal.\n")
        f.write("- The income of most applicants falls in the lower-to-middle bracket, presenting a right-skewed distribution.\n")
        f.write("- Credit History is the most critical factor! Solid credit history yields very high approval rates, while poor credit usually guarantees rejection.\n")
        
    print("Analysis complete! Graphs and results saved in the 'outputs' folder.")

if __name__ == "__main__":
    main()
