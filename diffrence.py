import pandas as pd

def compare_csv(file1, file2):
    
    df1 = pd.read_csv(file1)
    df2 = pd.read_csv(file2)

    min_len = min(len(df1), len(df2))
    df1 = df1.iloc[:min_len]
    df2 = df2.iloc[:min_len]

    differences = (df1['Category'] != df2['Category']).sum()
    total = len(df1)

    return (differences / total) * 100 if total > 0 else 0.0

file1 = 'initial_predictions.csv'
file2 = 'predictions_improved.csv'
diff_percent = compare_csv(file1, file2)
print(f"Percentage of differing Category values: {diff_percent:.2f}%")
