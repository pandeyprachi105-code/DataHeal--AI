
import pandas as pd
import numpy as np

from sklearn.ensemble import IsolationForest


def detect_anomalies(df, contamination=0.05):

    # Select numerical columns
    numerical_df = df.select_dtypes(include=np.number)

    # Check if numerical data exists
    if numerical_df.empty:

        return pd.DataFrame(
            columns=["Row Index", "Anomaly Score", "Status"]
        )

    # Handle missing values
    numerical_df = numerical_df.fillna(
        numerical_df.median()
    )

    # Check for insufficient data
    if len(numerical_df) < 5:

        return pd.DataFrame(
            columns=["Row Index", "Anomaly Score", "Status"]
        )

    # Initialize Isolation Forest
    model = IsolationForest(
        n_estimators=100,
        contamination=contamination,
        random_state=42
    )

    # Train model and predict
    predictions = model.fit_predict(numerical_df)

    # Calculate anomaly scores
    scores = model.decision_function(numerical_df)

    # Create results
    results = pd.DataFrame({

        "Row Index": df.index,

        "Anomaly Score": scores,

        "Status": [
            "Normal" if prediction == 1 else "Anomaly"
            for prediction in predictions
        ]

    })

    # Return only anomalous records
    anomalies = results[
        results["Status"] == "Anomaly"
    ]

    return anomalies.sort_values(
        by="Anomaly Score"
    )
