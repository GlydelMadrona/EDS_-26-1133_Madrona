
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_FOLDER = Path(__file__).parent.parent

DATA_FILE = BASE_FOLDER / "data" / "aqu03_analysis_dataset.csv"
OUTPUT_FOLDER = BASE_FOLDER / "outputs" / "static"

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_FILE)

# Create histogram
plt.figure(figsize=(10, 6))

plt.hist(
    df["Dissolved_Oxygen_raw"],
    bins=30,
    edgecolor="black"
)

plt.title("Distribution of Dissolved Oxygen Readings")
plt.xlabel("Dissolved Oxygen (raw recorded value)")
plt.ylabel("Frequency")
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

# Save graph
output_file = OUTPUT_FOLDER / "oxygen_distribution.png"

plt.savefig(output_file, dpi=300)
plt.close()

print("OXYGEN DISTRIBUTION GRAPH CREATED")
print("Total observations:", len(df))
print("Saved to:", output_file)
