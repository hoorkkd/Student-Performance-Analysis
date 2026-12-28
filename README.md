
# Student Performance Analysis

## 1. Project Overview

This project focuses on processing, cleaning, and analyzing student performance data using Python, Pandas, and NumPy.

The main goal is to understand the dataset, handle missing values, perform statistical analysis, and explore factors related to students' exam scores.

## 2. Dataset Description

The dataset contains 6,607 student records and 20 columns.

It includes information about:
- Hours studied
- Attendance
- Parental involvement
- Access to resources
- Sleep hours
- Previous scores
- Family income
- Teacher quality
- Exam scores

**Dataset source:** [Insert the original dataset source URL here.]

## 3. Tools and Libraries

- Python
- Pandas
- NumPy
- Google Colab
- Git and GitHub

## 4. Data Cleaning

The following steps were performed:

1. Loaded the original CSV dataset using Pandas.
2. Inspected the first five rows, dataset shape, and data types.
3. Identified 235 missing values in three columns:
   - Teacher_Quality
   - Parental_Education_Level
   - Distance_from_Home
4. Replaced missing values using mode imputation.
5. Checked for duplicate records.
6. Exported the cleaned dataset as `cleaned_data.csv`.

After cleaning, the dataset contained 6,607 rows and 20 columns, with no missing values or duplicate records.

One unusual Exam_Score value of 101 was identified and retained for verification.

## 5. Data Analysis

### Pandas Analysis

The project used:
- Data filtering
- Data selection using `loc` and `iloc`
- Sorting
- Grouping using `groupby`

Two main questions were investigated:

**Question 1:** What is the average exam score for each family income group?

**Question 2:** How many students studied more than 20 hours and scored above 70?

The second analysis identified 853 students, with an average exam score of approximately 72.87.

### NumPy Analysis

NumPy was used to calculate:
- Mean exam score
- Standard deviation
- Maximum exam score
- Index of the maximum score
- Pass/Fail classification
- Min-max normalization

## 6. Results

The average exam score was approximately 67.24.

The average scores by family income group were:

- High: 67.84
- Medium: 67.33
- Low: 66.85

These results describe the observed dataset and do not establish causal relationships.

## 7. Project Files

- `student_performance_analysis.ipynb`: Main analysis notebook.
- `cleaned_data.csv`: Cleaned dataset.
- `summary.csv`: Summary statistics.
- `numpy_analysis.csv`: NumPy analysis results.

## 8. How to Run the Project

1. Download or open the Jupyter Notebook.
2. Upload the original CSV dataset to Google Colab.
3. Make sure the dataset filename matches the filename used in the code.
4. Run the notebook cells in order.
5. The notebook generates the cleaned dataset and analysis results.

## 9. Reproducibility

Version control with Git and GitHub helps track project changes and maintain a history of development.

Using Pandas and NumPy makes data processing more efficient and reproducible.

## 10. AI Assistance

AI tools were used to support code explanations, debugging, and documentation. The project code and results were reviewed during development.
## Version Control
This project uses Git branches and commits to track development changes and support reproducibility.
