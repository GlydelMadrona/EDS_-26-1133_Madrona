
from pathlib import Path
import pandas as pd
from scipy.stats import kruskal

BASE_FOLDER = Path(__file__).parent.parent

DATA_FILE = BASE_FOLDER / "data" / "aqu03_analysis_dataset.csv"
OUTPUT_FOLDER = BASE_FOLDER / "outputs" / "tables"

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_FILE)

variables = [
    "Turbidity_NTU",
    "Dissolved_Oxygen_raw"
]

# Store group summaries
summary_results = []

# Store statistical test results
test_results = []

for variable in variables:

    print("\n" + "=" * 65)
    print("GROUP COMPARISON:", variable)
    print("=" * 65)

    groups = []

    for pond, group in df.groupby("Pond_ID"):

        values = pd.to_numeric(
            group[variable],
            errors="coerce"
        ).dropna()

        groups.append(values)

        summary_results.append({
            "Pond_ID": pond,
            "Variable": variable,
            "Observations": len(values),
            "Mean": values.mean(),
            "Median": values.median(),
            "Standard_Deviation": values.std()
        })

        print(
            f"{pond}: "
            f"Count={len(values)}, "
            f"Mean={values.mean():.4f}, "
            f"Median={values.median():.4f}"
        )

    # Kruskal-Wallis test
    h_statistic, p_value = kruskal(*groups)

    test_results.append({
        "Variable": variable,
        "Test": "Kruskal-Wallis H-test",
        "H_Statistic": h_statistic,
        "P_Value": p_value,
        "Groups_Compared": len(groups),
        "Interpretation": (
            "Statistically different distributions (exploratory)"
            if p_value < 0.05
            else "No statistically significant difference detected"
        )
    })

    print("\nKruskal-Wallis H-statistic:", h_statistic)
    print("P-value:", p_value)

# Save summary
summary_df = pd.DataFrame(summary_results)
summary_file = OUTPUT_FOLDER / "pond_group_summary.csv"
summary_df.to_csv(summary_file, index=False)

# Save test results
test_df = pd.DataFrame(test_results)
test_file = OUTPUT_FOLDER / "group_comparison_results.csv"
test_df.to_csv(test_file, index=False)

print("\n" + "=" * 65)
print("GROUP COMPARISON COMPLETED")
print("=" * 65)
print("Summary saved to:", summary_file)
print("Statistical results saved to:", test_file)
