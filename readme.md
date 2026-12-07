# DataPulse AI - Self-Healing Data Detective

## Project Overview

DataPulse AI is an intelligent data quality analysis and self-healing application developed using Python and Streamlit. It helps users identify data quality issues, detect anomalies, analyze possible root causes, automatically repair common data problems, and generate quality reports.

The project aims to simplify data cleaning through an interactive dashboard.

## Features

1. Dataset Upload
   Upload CSV and Excel datasets.

2. Data Quality Scanner
   Detect missing values, duplicate records, constant columns, invalid emails, negative values, and numerical outliers.

3. AI Anomaly Detection
   Identify unusual data records using the Isolation Forest algorithm.

4. Self-Healing Engine
   Automatically handle missing values and duplicate rows.

5. Data Quality Score
   Calculate an overall dataset quality score.

6. Root Cause Analysis
   Generate possible explanations for detected data quality issues.

7. Automated Report Generation
   Generate downloadable data quality reports.

8. Before and After Comparison
   Compare dataset quality before and after cleaning.

9. Data Visualization
   Display interactive charts and quality metrics.

10. Export Functionality
    Download cleaned datasets and healing logs.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web dashboard |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical computation |
| Scikit-learn | Machine learning and anomaly detection |
| Plotly | Interactive data visualization |
| OpenPyXL | Excel file support |

## Project Structure

```text
DataPulse-AI/
|
|-- app.py
|-- requirements.txt
|-- README.md
|-- .gitignore
|
|-- src/
    |-- quality_scanner.py
    |-- anomaly_detector.py
    |-- self_healing_engine.py
    |-- quality_score.py
    |-- root_cause_analyzer.py
    |-- report_generator.py
```

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/DataPulse-AI.git
```

### Step 2: Navigate to the Project Directory

```bash
cd DataPulse-AI
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
streamlit run app.py
```

The application will open in your web browser.

## How It Works

1. Upload a dataset.
2. View dataset overview and statistics.
3. Scan the dataset for quality issues.
4. Detect anomalies using machine learning.
5. Analyze possible root causes.
6. Run the self-healing engine.
7. Compare data quality before and after cleaning.
8. Generate reports and download cleaned data.

## Project Objective

The objective of DataPulse AI is to reduce the manual effort involved in data preprocessing by providing automated data quality analysis and repair capabilities through a user-friendly interface.

## Future Enhancements

1. Generative AI powered root cause explanations.
2. Advanced automated data repair recommendations.
3. Support for larger datasets and database connections.
4. PDF report generation.
5. Data quality monitoring over time.
6. Cloud deployment and user authentication.
7. Explainable anomaly detection.

## Author

Prachi Pandey

B.Tech in Artificial Intelligence and Machine Learning

COER University

## Project Status

Actively developed as an AI and Machine Learning portfolio project.

## License

This project is intended for educational and portfolio purposes.