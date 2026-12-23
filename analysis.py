
# 1. Import Libraries
import pandas as pd
import numpy as np

# 2. Read Dataset
df = pd.read_csv("DATA/Student Performance Factors (1).csv")

# 3. Display First 5 Rows
print("First 5 Rows:")
print(df.head())

# 4. Dataset Information
print("\nDataset Shape:")
print(df.shape)

print("\nData Types:")
print(df.dtypes)

# 5. Check Missing Values
print("\nMissing Values:")
print(df.isna().sum())

# 6. Handle Missing Values

# Method 1: Drop Missing Values
df_drop = df.dropna()

# Method 2: Fill Missing Values
df_fill = df.copy()

columns = [
    'Teacher_Quality',
    'Parental_Education_Level',
    'Distance_from_Home'
]

# Fill missing categorical values with the mode (most frequent value).
# Mode is suitable for categorical columns because it replaces missing
# values with the most common existing category.
for col in columns:
    df_fill[col] = df_fill[col].fillna(df_fill[col].mode()[0])

print("\nOriginal Dataset:", df.shape)
print("After dropna:", df_drop.shape)
print("After fillna:", df_fill.shape)

# 7. Using loc
print("\nUsing loc:")
print(df_fill.loc[0:4, ['Hours_Studied', 'Exam_Score']])

# 8. Using iloc
print("\nUsing iloc:")
print(df_fill.iloc[0:5, [0, 19]])

# 9. Filtering with Two Conditions
filtered_students = df_fill[
    (df_fill['Hours_Studied'] > 20) &
    (df_fill['Exam_Score'] > 70)
]

print("\nFiltered Students:")
print(filtered_students.head())

# 10. Create a Calculated Column
df_fill['Study_Attendance_Total'] = (
    df_fill['Hours_Studied'] + df_fill['Attendance']
)

print("\nCalculated Column:")
print(df_fill[['Hours_Studied', 'Attendance',
               'Study_Attendance_Total']].head())

# 11. Sort and Display Top 5
top_5 = df_fill.sort_values(
    by='Exam_Score',
    ascending=False
).head(5)

print("\nTop 5 Students:")
print(top_5[['Hours_Studied', 'Attendance', 'Exam_Score']])

# 12. GroupBy Analysis
income_analysis = df_fill.groupby(
    'Family_Income'
)['Exam_Score'].agg(['mean', 'count'])

print("\nExam Scores by Family Income:")
print(income_analysis)

# 13. Convert Pandas Column to NumPy Array
scores = df_fill['Exam_Score'].to_numpy()

# 14. NumPy Statistics
print("\nNumPy Statistics:")
print("Mean:", np.mean(scores))
print("Standard Deviation:", np.std(scores))
print("Maximum Score:", np.max(scores))
print("Index of Maximum Score:", np.argmax(scores))

# 15. Classification Using np.where
results = np.where(scores >= 70, 'Pass', 'Fail')

print("\nPass/Fail Results:")
print(results[:10])

# 16. Normalization Using Broadcasting
normalized_scores = (
    (scores - np.min(scores)) /
    (np.max(scores) - np.min(scores))
)

print("\nNormalized Scores:")
print(normalized_scores[:10])

# Pandas std() uses ddof=1 by default (Sample Standard Deviation).
# NumPy np.std() uses ddof=0 by default (Population Standard Deviation).
