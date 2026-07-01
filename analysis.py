import pandas as pd

# Load your generated dataset
df = pd.read_csv('all_quotes.csv')

# Simple Analysis: How many quotes per author?
author_counts = df['Author'].value_counts()

print("--- Data Summary ---")
print(author_counts)

# Save the summary to a new file
author_counts.to_csv('author_summary.csv')