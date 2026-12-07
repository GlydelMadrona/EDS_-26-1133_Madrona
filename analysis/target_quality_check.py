
from pathlib import Path
import pandas as pd
import numpy as np

DATA_FOLDER = Path(__file__).parent.parent / "data"

csv_files = sorted(
    file for file in DATA_FOLDER.glob("*.csv")
    if file.name.lower() != "aqu03_dataset.csv"
)

for file in csv_files:
    df = pd.read_csv(file, low_memory=False)

    print("\n" + "=" * 55)
    print("FILE:", file.name)

    for variable in ["turbidity", "oxygen"]:
        matching_columns = [
            col for col in df.columns
            if variable in col.lower()
        ]

        if not matching_columns:
            print(f"\n{variable.upper()}: COLUMN NOT FOUND")
            continue

        for column in matching_columns:
            values = pd.to_numeric(
                df[column], errors="coerce"
            )

            finite = values[np.isfinite(values)]

            print(f"\nCOLUMN: {column}")
            print("Total readings:", len(values))
            print("Missing/non-numeric:", values.isna().sum())
            print("Infinite:", np.isinf(values).sum())
            print("Negative:", (finite < 0).sum())
            print("Zero:", (finite == 0).sum())
            print("Minimum:", finite.min())
            print("Median:", finite.median())
            print("Maximum:", finite.max())
