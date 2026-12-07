
from pathlib import Path
import pandas as pd

DATA_FOLDER = Path(__file__).parent.parent / "data"

csv_files = sorted(DATA_FOLDER.glob("*.csv"))

print("TOTAL CSV FILES:", len(csv_files))

for file in csv_files:
    print("\n" + "=" * 50)
    print("FILE:", file.name)

    try:
        df = pd.read_csv(file)

        print("ROWS AND COLUMNS:", df.shape)
        print("COLUMN NAMES:")
        print(df.columns.tolist())

        print("\nFIRST 3 ROWS:")
        print(df.head(3).to_string(index=False))

    except Exception as error:
        print("ERROR:", error)
