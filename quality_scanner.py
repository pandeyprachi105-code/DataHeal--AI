
import pandas as pd
import numpy as np
import re


def scan_data_quality(df):

    issues = []

    if df is None or df.empty:
        return pd.DataFrame(
            columns=[
                "Column",
                "Issue",
                "Count",
                "Severity",
                "Recommendation"
            ]
        )

    # 1. Missing Value Detection
    for column in df.columns:

        missing_count = int(df[column].isnull().sum())

        if missing_count > 0:

            issues.append({
                "Column": column,
                "Issue": "Missing Values",
                "Count": missing_count,
                "Severity": "High",
                "Recommendation": "Fill missing values"
            })

    # 2. Duplicate Row Detection
    duplicate_count = int(df.duplicated().sum())

    if duplicate_count > 0:

        issues.append({
            "Column": "All Columns",
            "Issue": "Duplicate Rows",
            "Count": duplicate_count,
            "Severity": "Medium",
            "Recommendation": "Remove duplicate rows"
        })

    # 3. Constant Column Detection
    for column in df.columns:

        unique_count = df[column].nunique(dropna=True)

        if unique_count <= 1:

            issues.append({
                "Column": column,
                "Issue": "Constant Column",
                "Count": 1,
                "Severity": "Low",
                "Recommendation": "Consider removing this column"
            })

    # 4. Negative Value Detection
    for column in df.select_dtypes(include=np.number).columns:

        negative_count = int((df[column] < 0).sum())

        if negative_count > 0:

            issues.append({
                "Column": column,
                "Issue": "Negative Values",
                "Count": negative_count,
                "Severity": "High",
                "Recommendation": "Verify whether negative values are valid"
            })

    # 5. Invalid Email Detection
    email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"

    for column in df.select_dtypes(include="object").columns:

        values = df[column].dropna().astype(str)

        email_like = values[
            values.str.contains("@", regex=False)
        ]

        invalid_count = sum(
            not bool(re.match(email_pattern, value))
            for value in email_like
        )

        if invalid_count > 0:

            issues.append({
                "Column": column,
                "Issue": "Invalid Email Format",
                "Count": int(invalid_count),
                "Severity": "Medium",
                "Recommendation": "Correct invalid email addresses"
            })

    # 6. Numerical Outlier Detection using IQR
    for column in df.select_dtypes(include=np.number).columns:

        series = df[column].dropna()

        if len(series) < 4:
            continue

        Q1 = series.quantile(0.25)
        Q3 = series.quantile(0.75)

        IQR = Q3 - Q1

        if IQR == 0:
            continue

        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR

        outliers = series[
            (series < lower_bound) |
            (series > upper_bound)
        ]

        if len(outliers) > 0:

            issues.append({
                "Column": column,
                "Issue": "Numerical Outliers",
                "Count": int(len(outliers)),
                "Severity": "Medium",
                "Recommendation": "Investigate unusual values"
            })

    # Return Results
    return pd.DataFrame(
        issues,
        columns=[
            "Column",
            "Issue",
            "Count",
            "Severity",
            "Recommendation"
        ]
    )
