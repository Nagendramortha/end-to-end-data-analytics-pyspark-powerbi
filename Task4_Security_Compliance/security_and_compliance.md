# Task-4: Data Security and Compliance

## Overview
This task explains how data security, privacy, and compliance were considered
while working with large datasets in this project.

---

## 1. Data Security

### Access Control
- Only authorized users can access project data
- Raw and processed data are stored in separate folders

### Secure Processing
- Apache Spark processes data in-memory
- No raw data is exposed during visualization

---

## 2. Data Privacy

### Anonymization
- Customer identifiers are numeric and anonymized
- No personal information such as names, emails, or phone numbers is used

### Data Minimization
- Only required columns are used for analysis
- Individual customer data is not displayed in dashboards

---

## 3. Compliance

### Regulatory Awareness
- Aggregated data is used to comply with privacy regulations
- Sensitive data is not shared or published

### Ethical Use
- Data is used strictly for analytical purposes
- Results are presented at a summary level

---

## Conclusion
By following security best practices, anonymizing data, and using aggregated
results, this project aligns with standard data protection and compliance
principles.
