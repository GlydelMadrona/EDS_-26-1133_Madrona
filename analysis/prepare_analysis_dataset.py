
from pathlib import Path
import pandas as pd

BASE_FOLDER = Path(__file__).parent.parent
DATA_FILE = BASE_FOLDER / "data" / "aqu03_dataset.csv"
OUTPUT_FILE = BASE_FOLDER / "data" / "aqu03_analysis_dataset.csv"

# Load cleaned dataset
df = pd.read_csv(DATA_FILE, low_memory=False)

# Keep only the important research columns
analysis_df = df[
    [
        "Pond_ID",
        "Turbidity_NTU",
        "Dissolved_Oxygen_raw"
    ]
].copy()

# Ensure target variables are numeric
analysis_df["Turbidity_NTU"] = pd.to_numeric(
    analysis_df["Turbidity_NTU"],
    errors="coerce"
)

analysis_df["Dissolved_Oxygen_raw"] = pd.to_numeric(
    analysis_df["Dissolved_Oxygen_raw"],
    errors="coerce"
)

# Save separate analysis dataset
analysis_df.to_csv(OUTPUT_FILE, index=False)

print("ANALYSIS DATASET CREATED")
print("Total rows:", len(analysis_df))
print("Total columns:", len(analysis_df.columns))
print("Columns:", analysis_df.columns.tolist())
print("Saved to:", OUTPUT_FILE)
