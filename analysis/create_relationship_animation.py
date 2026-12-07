
from pathlib import Path
import pandas as pd
import plotly.graph_objects as go

BASE_FOLDER = Path(__file__).parent.parent

DATA_FILE = BASE_FOLDER / "data" / "aqu03_analysis_dataset.csv"
OUTPUT_FOLDER = BASE_FOLDER / "outputs" / "animations"

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_FILE)

# Select a manageable sample
sample_df = df.sample(
    n=min(2000, len(df)),
    random_state=42
).sort_values("Turbidity_NTU").reset_index(drop=True)

# Create animation frames
frame_size = 200
frames = []

for end in range(frame_size, len(sample_df) + frame_size, frame_size):
    current_df = sample_df.iloc[:end]

    frames.append(
        go.Frame(
            data=[
                go.Scatter(
                    x=current_df["Turbidity_NTU"],
                    y=current_df["Dissolved_Oxygen_raw"],
                    mode="markers",
                    marker=dict(size=6, opacity=0.5)
                )
            ],
            name=str(min(end, len(sample_df)))
        )
    )

# Initial graph
initial_df = sample_df.iloc[:frame_size]

fig = go.Figure(
    data=[
        go.Scatter(
            x=initial_df["Turbidity_NTU"],
            y=initial_df["Dissolved_Oxygen_raw"],
            mode="markers",
            marker=dict(size=6, opacity=0.5)
        )
    ],
    layout=go.Layout(
        title="Progressive Relationship of Turbidity and Dissolved Oxygen",
        xaxis=dict(title="Turbidity (NTU)", range=[0, 100]),
        yaxis=dict(
            title="Dissolved Oxygen (raw recorded value)",
            range=[0, 46]
        ),
        template="plotly_white",
        updatemenus=[
            dict(
                type="buttons",
                buttons=[
                    dict(
                        label="Play",
                        method="animate",
                        args=[
                            None,
                            {
                                "frame": {"duration": 400, "redraw": True},
                                "transition": {"duration": 200},
                                "fromcurrent": True
                            }
                        ]
                    ),
                    dict(
                        label="Pause",
                        method="animate",
                        args=[
                            [None],
                            {
                                "frame": {"duration": 0, "redraw": False},
                                "mode": "immediate"
                            }
                        ]
                    )
                ]
            )
        ]
    ),
    frames=frames
)

# Save animation
output_file = OUTPUT_FOLDER / "progressive_relationship_animation.html"

fig.write_html(
    output_file,
    auto_play=False,
    include_plotlyjs=True
)

print("SECOND DATA ANIMATION CREATED SUCCESSFULLY")
print("Sample observations:", len(sample_df))
print("Animation frames:", len(frames))
print("Saved to:", output_file)
