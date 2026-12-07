
import streamlit as st
if "issues_df" not in st.session_state:
    st.session_state.issues_df = None

if "root_cause_df" not in st.session_state:
    st.session_state.root_cause_df = None

if "cleaned_df" not in st.session_state:
    st.session_state.cleaned_df = None

if "healing_log" not in st.session_state:
    st.session_state.healing_log = None
import pandas as pd
import numpy as np
from src.quality_scanner import scan_data_quality
from src.anomaly_detector import detect_anomalies
from src.self_healing_engine import self_heal_data
from src.quality_score import calculate_quality_score
import plotly.express as px
from src.root_cause_analyzer import analyze_root_causes
from src.report_generator import generate_report

# PAGE CONFIGURATION 

st.set_page_config(
    page_title="DataPulse AI | Data Detective",
    page_icon="🔍",
    layout="wide"
)

# CUSTOM CSS 

st.markdown("""
<style>
    .stApp {
        background-color: #0E1117;
        color: white;
    }

    .main-title {
        font-size: 38px;
        font-weight: bold;
        color: #00D4FF;
    }

    .subtitle {
        font-size: 16px;
        color: #A0AEC0;
    }

    div[data-testid="stMetric"] {
        background-color: #1A2233;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #263449;
    }
    

[data-testid="stMetricLabel"] {
    color: #E5E7EB !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-weight: bold !important;
}

[data-testid="stMetricDelta"] {
    color: #4ADE80 !important;
}

[data-testid="stMetric"] {
    background-color: #161B22 !important;
    padding: 20px !important;
    border-radius: 12px !important;
    border: 1px solid #30363D !important;
}
</style>
""", unsafe_allow_html=True)

# HEADER 

st.markdown(
    '<div class="main-title">🔍 DataPulse AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Self-Healing Data Detective | AI-Powered Data Quality Analysis'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# SIDEBAR 

st.sidebar.title("⚙️ DataPulse AI")

st.sidebar.markdown("""
### Navigation

- 🏠 Dashboard
- 📂 Upload Dataset
- 🧪 Data Quality Scanner
- 🤖 AI Anomaly Detection
- 🛠️ Self-Healing Engine
- 📊 Reports
""")

st.sidebar.divider()

st.sidebar.info(
    "Upload your dataset to begin the data investigation."
)

# FILE UPLOAD

st.subheader("📂 Upload Your Dataset")

uploaded_file = st.file_uploader(
    "Upload a CSV or Excel file",
    type=["csv", "xlsx"]
)
# Export Cleaned Dataset

st.divider()

st.subheader("📥 Export Cleaned Dataset")

if st.session_state.get("cleaned_df") is not None:

    cleaned_df = st.session_state["cleaned_df"]
    healing_log = st.session_state["healing_log"]

    # Download cleaned dataset
    cleaned_csv = cleaned_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="⬇️ Download Cleaned Dataset",
        data=cleaned_csv,
        file_name="DataPulse_Cleaned_Dataset.csv",
        mime="text/csv"
    )

    # Download healing log
    healing_log_df = pd.DataFrame(healing_log)

    healing_csv = healing_log_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📋 Download Healing Log",
        data=healing_csv,
        file_name="DataPulse_Healing_Log.csv",
        mime="text/csv"
    )

else:
    st.info("Run the Self-Healing Engine before exporting.")

# DATASET PROCESSING 

if uploaded_file is not None:

    try:

        # Read dataset
        if uploaded_file.name.lower().endswith(".csv"):
            df = pd.read_csv(uploaded_file)

        else:
            df = pd.read_excel(uploaded_file)

        if df.empty:
            st.warning("The uploaded dataset is empty.")

        else:

            st.success("Dataset uploaded successfully!")

            # DATASET METRICS

            total_rows = df.shape[0]
            total_columns = df.shape[1]
            missing_values = int(df.isnull().sum().sum())
            duplicate_rows = int(df.duplicated().sum())

            st.subheader("📊 Dataset Overview")

            col1, col2, col3, col4 = st.columns(4)

            col1.metric("Total Rows", total_rows)

            col2.metric("Total Columns", total_columns)

            col3.metric("Missing Values", missing_values)

            col4.metric("Duplicate Rows", duplicate_rows)

            st.divider()

            # DATA PREVIEW 

            st.subheader("👀 Dataset Preview")

            st.dataframe(
                df.head(10),
                use_container_width=True
            )

            # DATASET INFORMATION

            st.subheader("📋 Dataset Information")

            info_df = pd.DataFrame({
                "Column Name": df.columns,
                "Data Type": df.dtypes.astype(str).values,
                "Missing Values": df.isnull().sum().values,
                "Unique Values": df.nunique().values
            })

            st.dataframe(
                info_df,
                use_container_width=True
            )

            st.divider()

            # DATA QUALITY SUMMARY 

            st.subheader("🧪 Initial Data Quality Summary")

            total_cells = df.shape[0] * df.shape[1]

            if total_cells > 0:

                completeness = (
                    (total_cells - missing_values)
                    / total_cells
                ) * 100

            else:
                completeness = 100

            quality_col1, quality_col2 = st.columns(2)

            quality_col1.metric(
                "Data Completeness",
                f"{completeness:.2f}%"
            )

            quality_col2.metric(
                "Duplicate Records",
                duplicate_rows
            )

            st.progress(completeness / 100)

            st.divider()

            # DATA QUALITY SCANNER 

            st.subheader("🔍 Data Quality Investigation")

            with st.spinner("Scanning dataset for quality issues..."):

                issues_df = scan_data_quality(df)

            if issues_df is not None and not issues_df.empty:

                st.warning(
                    f"Detected {len(issues_df)} types of data issues."
                )

                st.dataframe(
                    issues_df,
                    use_container_width=True
                )

            else:

                st.success(
                    "No data quality issues detected!"
                )

    except Exception as e:

        st.error(f"Error while processing dataset: {e}")

else:

    st.info(
        "👆 Upload a CSV or Excel dataset to start your investigation."
    )

    st.markdown("""
    ### 🔍 What DataPulse AI will detect

    - Missing values
    - Duplicate records
    - Invalid data
    - Statistical anomalies
    - Data inconsistencies
    - Automatically repairable issues
    """)

# AI ANOMALY DETECTION 

st.divider()

st.subheader("🤖 AI Anomaly Detection")

contamination = st.slider(
    "Expected anomaly proportion",
    min_value=0.01,
    max_value=0.20,
    value=0.05,
    step=0.01
)

if st.button("Run AI Anomaly Detection"):

    with st.spinner("AI is investigating unusual records..."):

        anomalies_df = detect_anomalies(
            df,
            contamination=contamination
        )

    if anomalies_df.empty:

        st.success("No anomalies detected.")

    else:

        st.warning(
            f"AI detected {len(anomalies_df)} suspicious records."
        )

        st.dataframe(
            anomalies_df,
            use_container_width=True
        )
if st.button("Scan Data Quality"):
    issues_df = scan_data_quality(df)
    st.session_state.issues_df = issues_df

    st.success("Data quality scan completed!")
    st.dataframe(issues_df)
# SELF-HEALING ENGINE 

st.divider()

st.subheader("🛠️ Self-Healing Engine")

st.write(
    "Automatically repair detected data quality issues."
)

if st.button("🚀 Start Self-Healing"):

    with st.spinner("Repairing dataset..."):

        cleaned_df, healing_log = self_heal_data(df)

    st.success("Dataset healing completed!")

    # Before and After Metrics
    before_missing = int(df.isnull().sum().sum())
    after_missing = int(cleaned_df.isnull().sum().sum())

    before_duplicates = int(df.duplicated().sum())
    after_duplicates = int(cleaned_df.duplicated().sum())

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Missing Before",
        before_missing
    )

    col2.metric(
        "Missing After",
        after_missing,
        delta=after_missing - before_missing
    )

    col3.metric(
        "Duplicates Before",
        before_duplicates
    )

    col4.metric(
        "Duplicates After",
        after_duplicates,
        delta=after_duplicates - before_duplicates
    )

    # Repair Log
    st.subheader("📋 Healing Report")

    if not healing_log.empty:

        st.dataframe(
            healing_log,
            use_container_width=True
        )

    else:

        st.info("No repairable issues were found.")

    # Cleaned Dataset Preview
    st.subheader("🧹 Cleaned Dataset Preview")

    st.dataframe(
        cleaned_df.head(10),
        use_container_width=True
    )

    # Download Cleaned Dataset
    csv_data = cleaned_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📥 Download Cleaned Dataset",
        data=csv_data,
        file_name="datapulse_cleaned_data.csv",
        mime="text/csv"
    )
if st.button("Heal Dataset"):
    cleaned_df, healing_log = self_heal_data(df)

    st.session_state.cleaned_df = cleaned_df
    st.session_state.healing_log = healing_log

    st.success("Dataset successfully cleaned!")
    st.dataframe(cleaned_df)

# Before and After Data Quality Comparison

st.subheader("📊 Before vs After Data Quality")

if st.session_state.get("cleaned_df") is not None:

    original_score = st.session_state.get(
        "original_quality_score", 0
    )

    cleaned_score = calculate_quality_score(
        st.session_state["cleaned_df"]
    )

    improvement = cleaned_score - original_score

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Before Cleaning",
        f"{original_score}/100"
    )

    col2.metric(
        "After Cleaning",
        f"{cleaned_score}/100",
        delta=f"{improvement:+.2f} points"
    )

    col3.metric(
        "Quality Improvement",
        f"{improvement:.2f} points"
    )

    st.progress(cleaned_score / 100)

else:
    st.info("Run the Self-Healing Engine to compare results.")
# DATA QUALITY SCORE 

st.divider()

st.subheader("🎯 Overall Data Quality Score")

quality_score = calculate_quality_score(df)

st.metric(
    "Data Quality Score",
    f"{quality_score}/100"
)

st.progress(quality_score / 100)

if quality_score >= 90:
    st.success("Excellent Data Quality!")

elif quality_score >= 70:
    st.warning("Moderate Data Quality")

else:
    st.error("Poor Data Quality - Cleaning Required")
# VISUAL ANALYTICS 

st.divider()

st.subheader("📊 Data Quality Visual Analytics")

# Missing Values Chart

missing_data = pd.DataFrame({
    "Column": df.columns,
    "Missing Values": df.isnull().sum().values
})

fig_missing = px.bar(
    missing_data,
    x="Column",
    y="Missing Values",
    title="Missing Values by Column",
    color="Missing Values",
    template="plotly_dark"
)

st.plotly_chart(
    fig_missing,
    use_container_width=True
)

# Duplicate Visualization

duplicate_count = int(df.duplicated().sum())

duplicate_data = pd.DataFrame({
    "Category": ["Unique Rows", "Duplicate Rows"],
    "Count": [
        len(df) - duplicate_count,
        duplicate_count
    ]
})

fig_duplicates = px.pie(
    duplicate_data,
    names="Category",
    values="Count",
    title="Duplicate Record Distribution",
    template="plotly_dark"
)

st.plotly_chart(
    fig_duplicates,
    use_container_width=True
)

# ROOT CAUSE ANALYSIS

st.divider()

st.subheader("🕵️ Root Cause Analysis")

if issues_df is not None and not issues_df.empty:

    if st.button("🔍 Investigate Root Causes"):

        with st.spinner("Investigating data issues..."):

            root_cause_df = analyze_root_causes(
                df,
                issues_df
            )

        st.success("Root cause investigation completed!")

        st.dataframe(
            root_cause_df,
            use_container_width=True
        )

else:

    st.info(
        "No detected issues available for root cause analysis."
    )

# AUTOMATED REPORT GENERATION 

st.subheader("📄 Automated Report Generation")

if st.button("Generate Report"):

    if "issues_df" not in locals() or issues_df is None:
        st.warning("Please scan data quality first.")

    else:
        report_text = generate_report(
            df,
            issues_df,
            quality_score,
            root_cause_df if "root_cause_df" in locals() else None
        )

        st.session_state["report_text"] = report_text

        if report_text:
            st.success("Report generated successfully!")
        else:
            st.error("Report is empty. Check report_generator.py.")

if "report_text" in st.session_state:

    st.subheader("📋 Report Preview")

    st.markdown(
        st.session_state["report_text"]
    )

    st.download_button(
        label="⬇️ Download Report",
        data=st.session_state["report_text"],
        file_name="DataPulse_AI_Report.txt",
        mime="text/plain"
    )