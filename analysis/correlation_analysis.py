
from pathlib import Path
import pandas as pd
from scipy.stats import pearsonr, spearmanr

BASE_FOLDER = Path(__file__).parent.parent

DATA_FILE = BASE_FOLDER / "data" / "aqu03_analysis_dataset.csv"
OUTPUT_FOLDER = BASE_FOLDER / "outputs" / "tables"

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_FILE)

# Select research variables
turbidity = df["Turbidity_NTU"]
oxygen = df["Dissolved_Oxygen_raw"]

# Pearson correlation
pearson_r, pearson_p = pearsonr(turbidity, oxygen)

# Spearman correlation
spearman_r, spearman_p = spearmanr(turbidity, oxygen)

print("=" * 55)
print("CORRELATION ANALYSIS")
print("=" * 55)

print("\nPearson Correlation:")
print("Correlation coefficient:", round(pearson_r, 4))
print("P-value:", pearson_p)

print("\nSpearman Correlation:")
print("Correlation coefficient:", round(spearman_r, 4))
print("P-value:", spearman_p)

# Save results
results = pd.DataFrame([
    {
        "Method": "Pearson",
        "Correlation": pearson_r,
        "P-value": pearson_p
    },
    {
        "Method": "Spearman",
        "Correlation": spearman_r,
        "P-value": spearman_p
    }
])

results.to_csv(
    OUTPUT_FOLDER / "correlation_results.csv",
    index=False
)

print("\nResults saved to correlation_results.csv")
