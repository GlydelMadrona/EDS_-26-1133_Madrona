
from pathlib import Path
import pandas as pd
from scipy.stats import pearsonr, spearmanr

BASE_FOLDER = Path(__file__).parent.parent

DATA_FILE = BASE_FOLDER / "data" / "aqu03_analysis_dataset.csv"
OUTPUT_FOLDER = BASE_FOLDER / "outputs" / "tables"

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_FILE)

results = []

for pond, group in df.groupby("Pond_ID"):

    turbidity = group["Turbidity_NTU"]
    oxygen = group["Dissolved_Oxygen_raw"]

    if len(group) < 3:
        continue

    if turbidity.nunique() < 2 or oxygen.nunique() < 2:
        continue

    pearson_r, pearson_p = pearsonr(turbidity, oxygen)
    spearman_r, spearman_p = spearmanr(turbidity, oxygen)

    results.append({
        "Pond_ID": pond,
        "Observations": len(group),
        "Pearson_Correlation": pearson_r,
        "Pearson_P_Value": pearson_p,
        "Spearman_Correlation": spearman_r,
        "Spearman_P_Value": spearman_p
    })

results_df = pd.DataFrame(results)

print("=" * 65)
print("CORRELATION ANALYSIS PER POND")
print("=" * 65)

print(results_df.round(6).to_string(index=False))

output_file = OUTPUT_FOLDER / "pond_correlation_results.csv"

results_df.to_csv(output_file, index=False)

print("\nResults saved to:", output_file)
