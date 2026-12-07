
from pathlib import Path
import pandas as pd

BASE_FOLDER = Path(__file__).parent.parent

DATA_FILE = BASE_FOLDER / "data" / "aqu03_analysis_dataset.csv"
OUTPUT_FOLDER = BASE_FOLDER / "outputs" / "tables"

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_FILE)

# Function to identify outliers using IQR
def assess_outliers(data, variable, group_name):
    values = pd.to_numeric(data[variable], errors="coerce").dropna()

    q1 = values.quantile(0.25)
    q3 = values.quantile(0.75)

    iqr = q3 - q1

    lower_fence = q1 - (1.5 * iqr)
    upper_fence = q3 + (1.5 * iqr)

    outliers = values[
        (values < lower_fence) |
        (values > upper_fence)
    ]

    return {
        "Group": group_name,
        "Variable": variable,
        "Observations": len(values),
        "Q1": q1,
        "Q3": q3,
        "IQR": iqr,
        "Lower_Fence": lower_fence,
        "Upper_Fence": upper_fence,
        "Outlier_Count": len(outliers),
        "Outlier_Percentage": (
            len(outliers) / len(values) * 100
            if len(values) > 0 else 0
        )
    }


# Store outlier results
results = []

variables = [
    "Turbidity_NTU",
    "Dissolved_Oxygen_raw"
]

# Overall dataset assessment
for variable in variables:
    results.append(
        assess_outliers(df, variable, "Overall Dataset")
    )

# Individual pond assessment
for pond, group in df.groupby("Pond_ID"):
    for variable in variables:
        results.append(
            assess_outliers(group, variable, pond)
        )

# Convert results to DataFrame
results_df = pd.DataFrame(results)

# Save results
output_file = OUTPUT_FOLDER / "outlier_assessment.csv"

results_df.to_csv(output_file, index=False)

# Display overall results
print("=" * 60)
print("OUTLIER ASSESSMENT RESULTS")
print("=" * 60)

print(
    results_df[
        results_df["Group"] == "Overall Dataset"
    ].to_string(index=False)
)

print("\nOUTLIER ASSESSMENT PER POND")
print("=" * 60)

print(
    results_df[
        results_df["Group"] != "Overall Dataset"
    ][
        ["Group", "Variable", "Observations",
         "Outlier_Count", "Outlier_Percentage"]
    ].to_string(index=False)
)

print("\nOUTLIER ASSESSMENT COMPLETED")
print("Saved to:", output_file)
