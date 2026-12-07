
from pathlib import Path
import pandas as pd
import numpy as np

# Folders
BASE_FOLDER = Path(__file__).parent.parent
DATA_FOLDER = BASE_FOLDER / "data"
OUTPUT_FOLDER = BASE_FOLDER / "outputs" / "tables"

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

# Find original pond CSV files
excluded_files = {
    "aqu03_dataset.csv",
    "aqu03_analysis_dataset.csv"
}

csv_files = sorted(
    file for file in DATA_FOLDER.glob("*.csv")
    if file.name.lower() not in excluded_files
)

cleaned_datasets = []
quality_reports = []

for file in csv_files:

    print("\nProcessing:", file.name)

    df = pd.read_csv(file, low_memory=False)

    # Identify target columns
    turbidity_column = next(
        (col for col in df.columns if "turbidity" in col.lower()),
        None
    )

    oxygen_column = next(
        (col for col in df.columns if "oxygen" in col.lower()),
        None
    )

    if turbidity_column is None or oxygen_column is None:
        print("Skipped: Required columns not found.")
        continue

    # Standardize target variable names
    df["Turbidity_NTU"] = pd.to_numeric(
        df[turbidity_column], errors="coerce"
    )

    df["Dissolved_Oxygen_raw"] = pd.to_numeric(
        df[oxygen_column], errors="coerce"
    )

    # Record original number of rows
    original_rows = len(df)

    # Flag invalid turbidity and missing target readings
    valid_mask = (
        df["Turbidity_NTU"].notna()
        & df["Dissolved_Oxygen_raw"].notna()
        & np.isfinite(df["Turbidity_NTU"])
        & np.isfinite(df["Dissolved_Oxygen_raw"])
        & (df["Turbidity_NTU"] >= 0)
    )

    # Keep valid rows
    cleaned_df = df.loc[valid_mask].copy()

    # Identify pond
    pond_name = file.stem

    cleaned_df["Pond_ID"] = pond_name

    # Add to combined dataset
    cleaned_datasets.append(cleaned_df)

    # Quality report
    quality_reports.append({
        "Pond": pond_name,
        "Original_Rows": original_rows,
        "Cleaned_Rows": len(cleaned_df),
        "Removed_Rows": original_rows - len(cleaned_df),
        "Negative_Turbidity": (
            df["Turbidity_NTU"] < 0
        ).sum(),
        "Missing_Target_Readings": (
            df["Turbidity_NTU"].isna()
            | df["Dissolved_Oxygen_raw"].isna()
        ).sum()
    })

    print("Original rows:", original_rows)
    print("Cleaned rows:", len(cleaned_df))
    print("Removed rows:", original_rows - len(cleaned_df))


# Combine all cleaned ponds
if cleaned_datasets:

    combined_df = pd.concat(
        cleaned_datasets,
        ignore_index=True
    )

    # Save cleaned dataset
    combined_df.to_csv(
        DATA_FOLDER / "aqu03_dataset.csv",
        index=False
    )

    # Save quality report
    report_df = pd.DataFrame(quality_reports)

    report_df.to_csv(
        OUTPUT_FOLDER / "data_quality_report.csv",
        index=False
    )

    print("\n" + "=" * 50)
    print("DATA CLEANING COMPLETED")
    print("Total original ponds:", len(cleaned_datasets))
    print("Total cleaned rows:", len(combined_df))
    print("Combined dataset saved to data/aqu03_dataset.csv")
    print("Quality report saved to outputs/tables/data_quality_report.csv")

else:
    print("No datasets were successfully processed.")
