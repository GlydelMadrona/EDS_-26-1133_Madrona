
from pathlib import Path
import pandas as pd

BASE_FOLDER = Path(__file__).parent.parent

DATA_FILE = BASE_FOLDER / "data" / "aqu03_analysis_dataset.csv"
OUTPUT_FOLDER = BASE_FOLDER / "outputs" / "tables"

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

# Load analysis dataset
df = pd.read_csv(DATA_FILE)

variables = [
    "Turbidity_NTU",
    "Dissolved_Oxygen_raw"
]

# Calculate descriptive statistics
results = []

for variable in variables:

    values = df[variable].dropna()

    results.append({
        "Variable": variable,
        "Count": values.count(),
        "Mean": values.mean(),
        "Median": values.median(),
        "Standard Deviation": values.std(),
        "Variance": values.var(),
        "Minimum": values.min(),
        "Maximum": values.max(),
        "Range": values.max() - values.min(),
        "Skewness": values.skew()
    })

# Convert results to DataFrame
statistics_df = pd.DataFrame(results)

# Display results
print("=" * 60)
print("DESCRIPTIVE STATISTICS")
print("=" * 60)

print(statistics_df.round(4).to_string(index=False))

# Save results
output_file = OUTPUT_FOLDER / "descriptive_statistics.csv"

statistics_df.to_csv(output_file, index=False)

print("\nStatistics saved to:", output_file)
