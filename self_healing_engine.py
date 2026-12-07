
import pandas as pd
import numpy as np


def self_heal_data(df):

    # Create a copy to preserve original data
    cleaned_df = df.copy()

    healing_log = []

    # 1. Repair Missing Numerical Values
    numerical_columns = cleaned_df.select_dtypes(
        include=np.number
    ).columns

    for column in numerical_columns:

        missing_count = int(
            cleaned_df[column].isnull().sum()
        )

        if missing_count > 0:

            median_value = cleaned_df[column].median()

            cleaned_df[column] = cleaned_df[column].fillna(
                median_value
            )

            healing_log.append({
                "Column": column,
                "Issue": "Missing Numerical Values",
                "Repaired Count": missing_count,
                "Repair Method": "Median Imputation"
            })

    # 2. Repair Missing Categorical Values
    categorical_columns = cleaned_df.select_dtypes(
        include=["object", "category", "string"]
    ).columns

    for column in categorical_columns:

        missing_count = int(
            cleaned_df[column].isnull().sum()
        )

        if missing_count > 0:

            mode_values = cleaned_df[column].mode(
                dropna=True
            )

            if not mode_values.empty:

                mode_value = mode_values.iloc[0]

                cleaned_df[column] = cleaned_df[column].fillna(
                    mode_value
                )

                healing_log.append({
                    "Column": column,
                    "Issue": "Missing Categorical Values",
                    "Repaired Count": missing_count,
                    "Repair Method": "Mode Imputation"
                })

    # 3. Remove Duplicate Rows
    duplicate_count = int(
        cleaned_df.duplicated().sum()
    )

    if duplicate_count > 0:

        cleaned_df = cleaned_df.drop_duplicates()

        healing_log.append({
            "Column": "All Columns",
            "Issue": "Duplicate Rows",
            "Repaired Count": duplicate_count,
            "Repair Method": "Duplicate Removal"
        })

    # Return cleaned data and repair log
    healing_log_df = pd.DataFrame(
        healing_log,
        columns=[
            "Column",
            "Issue",
            "Repaired Count",
            "Repair Method"
        ]
    )

    return cleaned_df, healing_log_df
