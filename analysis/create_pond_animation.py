
from pathlib import Path
import pandas as pd
import plotly.express as px

BASE_FOLDER = Path(__file__).parent.parent

DATA_FILE = BASE_FOLDER / "data" / "aqu03_analysis_dataset.csv"
OUTPUT_FOLDER = BASE_FOLDER / "outputs" / "animations"

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_FILE)

# Select a sample from each pond
sampled_df = pd.concat(
    [
        group.sample(
            n=min(500, len(group)),
            random_state=42
        )
        for _, group in df.groupby("Pond_ID")
    ],
    ignore_index=True
)

# Create animated scatter plot
fig = px.scatter(
    sampled_df,
    x="Turbidity_NTU",
    y="Dissolved_Oxygen_raw",
    animation_frame="Pond_ID",
    color="Pond_ID",
    title="Turbidity versus Dissolved Oxygen Across Ponds",
    labels={
        "Turbidity_NTU": "Turbidity (NTU)",
        "Dissolved_Oxygen_raw": "Dissolved Oxygen (raw recorded value)",
        "Pond_ID": "Pond"
    },
    opacity=0.6
)

fig.update_layout(
    xaxis_title="Turbidity (NTU)",
    yaxis_title="Dissolved Oxygen (raw recorded value)",
    template="plotly_white"
)

# Save as interactive HTML
output_file = OUTPUT_FOLDER / "pond_comparison_animation.html"

fig.write_html(
    output_file,
    auto_play=False,
    include_plotlyjs=True
)

print("FIRST DATA ANIMATION CREATED SUCCESSFULLY")
print("Sample observations:", len(sampled_df))
print("Ponds included:", sampled_df["Pond_ID"].nunique())
print("Saved to:", output_file)
