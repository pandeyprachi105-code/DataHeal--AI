
import pandas as pd
from datetime import datetime


def generate_report(
    df,
    issues_df,
    quality_score,
    root_cause_df=None
):

    report = []

    # Report Header
    report.append("DATAHEAL AI")
    report.append("SELF-HEALING DATA DETECTIVE")
    report.append("=" * 50)

    report.append(
        f"Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    )

    report.append("")

    # Dataset Overview
    report.append("1. DATASET OVERVIEW")
    report.append("-" * 30)

    report.append(f"Total Rows: {df.shape[0]}")
    report.append(f"Total Columns: {df.shape[1]}")
    report.append(f"Missing Values: {df.isnull().sum().sum()}")
    report.append(f"Duplicate Rows: {df.duplicated().sum()}")

    report.append("")

    # Quality Score
    report.append("2. DATA QUALITY SCORE")
    report.append("-" * 30)

    report.append(f"Overall Quality Score: {quality_score}/100")

    report.append("")

    # Detected Issues
    report.append("3. DETECTED DATA ISSUES")
    report.append("-" * 30)

    if issues_df is not None and not issues_df.empty:

        report.append(
            issues_df.to_string(index=False)
        )

    else:

        report.append("No data quality issues detected.")

    report.append("")

    # Root Cause Analysis
    report.append("4. ROOT CAUSE ANALYSIS")
    report.append("-" * 30)

    if root_cause_df is not None and not root_cause_df.empty:

        report.append(
            root_cause_df.to_string(index=False)
        )

    else:

        report.append("Root cause analysis was not performed.")

    report.append("")

    # Recommendations
    report.append("5. RECOMMENDATIONS")
    report.append("-" * 30)

    if issues_df is not None and not issues_df.empty:

        for recommendation in issues_df["Recommendation"].unique():

            report.append(f"- {recommendation}")

    else:

        report.append("Maintain regular data quality monitoring.")

    report.append("")
    report.append("=" * 50)
    report.append("END OF REPORT")

    return "\n".join(report)
