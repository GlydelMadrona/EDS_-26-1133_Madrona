
from pathlib import Path
import subprocess
import sys

BASE_FOLDER = Path(__file__).parent.parent
ANALYSIS_FOLDER = BASE_FOLDER / "analysis"

# Scripts arranged in the correct execution order
scripts = [
    "data_cleaning.py",
    "prepare_analysis_dataset.py",
    "descriptive_statistics.py",
    "correlation_analysis.py",
    "pond_correlation.py",
    "outlier_analysis.py",
    "group_comparison.py",
    "create_scatter_plot.py",
    "create_turbidity_distribution.py",
    "create_oxygen_distribution.py",
    "create_pond_animation.py",
    "create_relationship_animation.py"
]

print("=" * 60)
print("AQU-03 MASTER DATA ANALYSIS PIPELINE")
print("=" * 60)

for script in scripts:

    script_path = ANALYSIS_FOLDER / script

    print("\nRunning:", script)

    try:
        subprocess.run(
            [sys.executable, str(script_path)],
            cwd=BASE_FOLDER,
            check=True
        )

        print("COMPLETED:", script)

    except subprocess.CalledProcessError:
        print("\nPIPELINE STOPPED!")
        print("Error encountered in:", script)
        sys.exit(1)

print("\n" + "=" * 60)
print("ALL DATA ANALYSIS TASKS COMPLETED!")
print("=" * 60)
