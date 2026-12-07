
import pandas as pd
import numpy as np


def analyze_root_causes(df, issues_df):

    root_causes = []

    if issues_df is None or issues_df.empty:
        return pd.DataFrame(
            columns=[
                "Column",
                "Detected Issue",
                "Possible Root Cause",
                "Suggested Action"
            ]
        )

    for _, issue in issues_df.iterrows():

        column = issue["Column"]
        issue_type = issue["Issue"]

        cause = "Unknown cause"
        action = issue["Recommendation"]

        # Missing Values
        if issue_type == "Missing Values":

            missing_percentage = (
                df[column].isnull().sum() / len(df)
            ) * 100

            if missing_percentage > 50:

                cause = (
                    "More than half of the column contains "
                    "missing values. Data collection may be incomplete."
                )

            else:

                cause = (
                    "Some records may have been skipped during "
                    "data entry or collection."
                )

            action = "Investigate data collection and fill missing values."

        # Duplicate Rows
        elif issue_type == "Duplicate Rows":

            cause = (
                "Repeated records may have been introduced "
                "during data merging or repeated data entry."
            )

            action = "Verify duplicate records and remove redundant entries."

        # Constant Column
        elif issue_type == "Constant Column":

            cause = (
                "The column contains only one unique value. "
                "It may be incorrectly populated or irrelevant."
            )

            action = "Verify the column's usefulness."

        # Negative Values
        elif issue_type == "Negative Values":

            cause = (
                "Negative values may result from incorrect data entry "
                "or may be valid depending on the business context."
            )

            action = "Check business rules before modifying values."

        # Invalid Email
        elif issue_type == "Invalid Email Format":

            cause = (
                "Email addresses may contain typing errors, "
                "missing domain information, or incorrect formatting."
            )

            action = "Validate and correct email addresses."

        # Numerical Outliers
        elif issue_type == "Numerical Outliers":

            cause = (
                "Values outside the typical statistical range "
                "may indicate unusual events or data entry errors."
            )

            action = "Investigate the outliers before removing them."

        root_causes.append({

            "Column": column,

            "Detected Issue": issue_type,

            "Possible Root Cause": cause,

            "Suggested Action": action

        })

    return pd.DataFrame(root_causes)
