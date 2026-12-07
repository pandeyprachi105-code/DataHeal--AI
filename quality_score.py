
import pandas as pd


def calculate_quality_score(df):

    if df is None or df.empty:
        return 0

    total_cells = df.shape[0] * df.shape[1]

    if total_cells == 0:
        return 0

    # Missing value penalty
    missing_count = int(df.isnull().sum().sum())
    missing_percentage = (missing_count / total_cells) * 100

    # Duplicate row penalty
    duplicate_count = int(df.duplicated().sum())

    duplicate_percentage = (
        duplicate_count / len(df)
    ) * 100

    # Calculate quality score
    score = 100 - (
        missing_percentage * 0.6
        + duplicate_percentage * 0.4
    )

    score = max(0, min(100, score))

    return round(score, 2)
