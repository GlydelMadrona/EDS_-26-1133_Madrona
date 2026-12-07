
from pathlib import Path
import pandas as pd
import numpy as np

BASE_FOLDER = Path(__file__).parent.parent
DATA_FILE = BASE_FOLDER / "data" / "aqu03_dataset.csv"

df = pd.read_csv(DATA_FILE, low_memory=False)

print("=" * 55)
print("CLEANED DATASET VERIFICATION")
print("=" * 55)

print("\nTotal rows:", len(df))
print("Total columns:", len(df.columns))

print("\nPond distribution:")
print(df["Pond_ID"].value_counts().to_string())

print("\nTarget variable information:")
for column in ["Turbidity_NTU", "Dissolved_Oxygen_raw"]:

    values = pd.to_numeric(df[column], errors="coerce")

    print("\nCOLUMN:", column)
    print("Missing:", values.isna().sum())
    print("Infinite:", np.isinf(values).sum())
    print("Negative:", (values < 0).sum())
    print("Zero:", (values == 0).sum())
    print("Minimum:", values.min())
    print("Median:", values.median())
    print("Maximum:", values.max())

print("\nVerification completed.")
