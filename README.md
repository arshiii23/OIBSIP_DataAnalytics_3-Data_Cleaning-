🧹 Data Cleaning and Preprocessing using NYC Airbnb Dataset

📌 Project Overview

Data cleaning is one of the most important steps in the data analytics pipeline. Poor-quality data containing missing values, duplicates, inconsistencies, and outliers can lead to inaccurate analysis and unreliable results.

This project focuses on cleaning and preprocessing the New York City Airbnb Open Data (2019) dataset. The dataset is analyzed, cleaned, and transformed into a structured format suitable for further analysis and machine learning applications.

This project was completed as part of the Oasis Infobyte Data Analytics Internship Program.

---

🎯 Objectives

- Identify and handle missing values
- Detect and remove duplicate records
- Standardize text-based columns
- Improve data quality and consistency
- Generate a cleaned dataset for future analysis
- Create a data cleaning report

---

🗂 Dataset Information

Dataset: NYC Airbnb Open Data 2019

The dataset contains Airbnb listing information for New York City, including:

- Listing ID
- Host Information
- Neighbourhood Details
- Room Type
- Price
- Availability
- Reviews
- Geographic Coordinates

---

🛠 Technologies Used

- Python
- Pandas
- NumPy
- VS Code

---

📁 Project Structure

OIBSIP_DATAANALYTICS_4/
│
├── AB_NYC_2019.csv
├── New_York_City.png
├── main.py
│
├── outputs/
│   ├── cleaned_airbnb_data.csv
│   └── cleaning_report.txt
│
└── README.md

---

⚙️ Data Cleaning Steps Performed

1. Dataset Loading

The Airbnb dataset is loaded using Pandas.

2. Missing Value Analysis

Missing values are identified using:

df.isnull().sum()

3. Duplicate Removal

Duplicate records are detected and removed.

df.drop_duplicates()

4. Missing Value Handling

- Missing values in "name" column are replaced with ""Unknown""
- Missing values in "host_name" column are replaced with ""Unknown""
- Numerical missing values are filled using median values

5. Data Standardization

Text columns are cleaned by removing leading and trailing spaces.

6. Export Cleaned Dataset

The cleaned dataset is saved as:

outputs/cleaned_airbnb_data.csv

7. Report Generation

A cleaning report is automatically generated containing:

- Dataset dimensions
- Duplicate row count
- Missing value summary

---

▶️ How to Run the Project

Step 1: Install Required Libraries

pip install pandas numpy

Step 2: Run the Project

python main.py

---

📊 Output Files

After successful execution, the following files are generated:

Cleaned Dataset

outputs/cleaned_airbnb_data.csv

Cleaning Report

outputs/cleaning_report.txt

---

📈 Skills Demonstrated

- Data Cleaning
- Data Preprocessing
- Missing Value Handling
- Duplicate Detection and Removal
- Data Standardization
- Data Quality Assessment
- Pandas Data Analysis

---

🔍 Key Learning Outcomes

Through this project, I gained hands-on experience in:

- Preparing raw datasets for analysis
- Identifying data quality issues
- Applying preprocessing techniques
- Generating reusable cleaned datasets
- Building a structured data analytics workflow

---

🏢 Internship Information

Internship Provider: Oasis Infobyte

Domain: Data Analytics

Task: Data Cleaning and Preprocessing

---

👨‍💻 Author
Arsheen Shaikh
Data Analytics Intern – Oasis Infobyte
