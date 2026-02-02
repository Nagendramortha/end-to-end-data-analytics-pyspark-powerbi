# 📊 Data Analysis Internship Project
### End-to-End Big Data Analytics using PySpark & Power BI

---

## 📌 Project Overview
This project demonstrates a complete data analytics lifecycle using Big Data tools.  
It covers **data cleaning, data analysis, data visualization, and data security & compliance** on a real-world dataset.

The goal is to transform raw data into meaningful business insights while following best practices in data handling and privacy.

---

## 🧰 Tools & Technologies
- Python
- PySpark
- Apache Spark
- Spark SQL
- Power BI Desktop
- CSV datasets (Kaggle)
- Windows OS

---

## 📂 Project Structure

## Data_Analysis_Internship_Project/
│
- ├── Task1_Data_Cleaning/
- ├── Task2_Data_Analysis/
- ├── Task3_Data_Visualization/
- ├── Task4_Security_Compliance/
- └── README.md


---

## ✅ TASK-1: DATA CLEANING

### 🔹 Objective
To clean and preprocess a large raw dataset using PySpark.

### 🔹 Input
- Raw Kaggle dataset (`raw_kaggle_data.csv`)

### 🔹 Cleaning Steps
- Removed missing and null values
- Removed duplicate records
- Filtered invalid data (negative quantity or price)
- Standardized schema and data types

### 🔹 Output
- `cleanded_data1.csv`

### 🔹 Tool Used
- PySpark (Spark DataFrame API)

### 🔹 Result
The dataset was converted into a clean and structured format suitable for large-scale analysis.

---

## ✅ TASK-2: DATA ANALYSIS

### 🔹 Objective
To analyze the cleaned dataset and extract meaningful insights using Spark.

### 🔹 Input
- Cleaned dataset from Task-1

### 🔹 Analysis Performed
- Country-wise sales aggregation
- Transaction count per country
- Average sales calculation
- GroupBy and aggregation using Spark SQL functions

### 🔹 Output
- `analysis_result.csv`

### 🔹 Tool Used
- Apache Spark
- Spark SQL

### 🔹 Result
Generated summarized analytical data ready for visualization.

---

## ✅ TASK-3: DATA VISUALIZATION

### 🔹 Objective
To visualize analytical insights using a BI tool.

### 🔹 Input
- `analysis_result.csv` (Task-2 output)

### 🔹 Tool Used
- Power BI Desktop

### 🔹 Dashboard Features
- KPI Cards:
  - Total Sales
  - Total Transactions
  - Average Sales
- Bar Chart:
  - Top countries by sales
- Map Visualization:
  - Sales distribution by country
- Slicer:
  - Country-based filtering
- Dark theme executive-style layout

### 🔹 Outcome
An interactive and professional dashboard that enables quick and intuitive business insights.

---

## ✅ TASK-4: DATA SECURITY & COMPLIANCE

### 🔹 Objective
To demonstrate awareness of data security, privacy, and compliance practices.

### 🔹 Data Security
- Restricted access to datasets
- Separation of raw, cleaned, and analyzed data
- Secure in-memory processing using Spark

### 🔹 Data Privacy
- No personally identifiable information (PII) exposed
- Customer identifiers anonymized
- Only aggregated data used in dashboards

### 🔹 Compliance Awareness
- Privacy-first data handling
- Aggregated outputs aligned with data protection principles (GDPR-style)
- Ethical use of data strictly for analytics

---

## 🧠 Key Learnings
- Hands-on experience with Big Data tools
- Practical understanding of PySpark and Spark SQL
- Building professional Power BI dashboards
- Awareness of data security and compliance standards
- End-to-end data analytics workflow

---

## 🎯 Final Outcome
The project successfully demonstrates a **complete data analytics pipeline**, from raw data ingestion to secure, interactive visualization.


