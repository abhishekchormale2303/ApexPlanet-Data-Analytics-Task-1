# ApexPlanet Data Analytics Internship — Task 1
## Data Immersion & Wrangling

### Dataset
Sales_Dataset worksheet; 1,000 rows and 12 original columns.

### Initial data-quality assessment
- Missing Age values: 20
- Missing City values: 13
- Exact duplicate rows: 0
- Invalid Order_Date values: 0
- Age values outside 0–100: 0
- Total_Sales formula mismatches: 0

### Cleaning decisions
1. Converted Order_Date to a consistent YYYY-MM-DD date format.
2. Filled missing Age values with the dataset median (41 years). This is an imputation choice and should be disclosed.
3. Replaced missing City values with "Unknown" rather than guessing a city.
4. Trimmed surrounding whitespace in text fields.
5. Recalculated Total_Sales as Quantity × Unit_Price, rounded to two decimals.
6. Added Sales_Outlier_Flag using the 1.5×IQR rule. Outliers are flagged for review, not deleted automatically.

### Deliverables
- `data_dictionary.csv`: column definitions and business relevance.
- `clean_data.py`: reproducible cleaning script.
- `cleaned_sales_dataset.csv`: analysis-ready dataset.
- `task1_profile.txt`: initial profiling summary.

### Reproducibility
Place the original Excel workbook beside `clean_data.py`, rename it to `ApexPlanet_DataAnalytics_Dataset.xlsx`, install pandas and openpyxl, then run:
`python clean_data.py`

### Important
The original dataset is not modified. Verify assumptions and inspect flagged outliers before using the data for business conclusions.
