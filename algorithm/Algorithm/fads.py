import pandas as pd

# Sample DataFrame with job posting dates
df = pd.DataFrame({'Job Title': ['Data Scientist', 'ML Engineer', 'Software Developer'],
                   'Posted Date': ['2024-03-15', '2024-03-10', '2024-02-28']})

# Convert "Posted Date" column to datetime format
df['Posted Date'] = pd.to_datetime(df['Posted Date'])

print(df.dtypes)  # Check column types
print(df)
