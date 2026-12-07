
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_FOLDER = Path(__file__).parent.parent

DATA_FILE = BASE_FOLDER / "data" / "aqu03_analysis_dataset.csv"
OUTPUT_FOLDER = BASE_FOLDER / "outputs" / "static"

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_FILE)

# Sample up to 10,000 readings for visualization
sample_df = df.sample(
    n=min(10000, len(df)),
    random_state=42
)

# Create scatter plot
plt.figure(figsize=(10, 6))

plt.scatter(
    sample_df["Turbidity_NTU"],
    sample_df["Dissolved_Oxygen_raw"],
    alpha=0.35,
    s=12
)

plt.title("Turbidity versus Dissolved Oxygen")
plt.xlabel("Turbidity (NTU)")
plt.ylabel("Dissolved Oxygen (raw recorded value)")
plt.grid(True, alpha=0.3)

plt.tight_layout()

# Save graph
output_file = OUTPUT_FOLDER / "turbidity_vs_oxygen.png"

plt.savefig(output_file, dpi=300)
plt.close()

print("SCATTER PLOT CREATED SUCCESSFULLY")
print("Sample observations:", len(sample_df))
print("Saved to:", output_file)
