
from pathlib import Path
import pandas as pd

DATA_FOLDER = Path(__file__).parent.parent / "data"

csv_files = sorted(
    file for file in DATA_FOLDER.glob("*.csv")
    if file.name.lower() != "aqu03_dataset.csv"
)

for file in csv_files:
    print("\n" + "=" * 65)
    print("DATASET:", file.name)

    try:
        df = pd.read_csv(file, low_memory=False)

        print("Total rows:", len(df))
        print("Total columns:", len(df.columns))

        print("\nMissing values:")
        print(df.isnull().sum().to_string())

        print("\nNumeric column summary:")
        numeric_df = df.apply(pd.to_numeric, errors="coerce")

        print(
            numeric_df.describe()
            .round(3)
            .to_string()
        )

        print("\nPossible unusual readings:")

        for column in df.columns:
            name = column.lower()

            if "temperature" in name:
                values = pd.to_numeric(df[column], errors="coerce")
                unusual = df[values < 0]

            elif "turbidity" in name:
                values = pd.to_numeric(df[column], errors="coerce")
                unusual = df[values < 0]

            else:
                continue

            print(f"\n{column}: {len(unusual)} negative readings")

    except Exception as error:
        print("ERROR:", error)
