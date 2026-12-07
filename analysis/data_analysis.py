
import pandas as pd


# 1. LOAD DATASET
def load_dataset(file_path):
    """Load the research dataset from a CSV file."""
    return pd.read_csv(file_path)


# 2. STANDARDIZE COLUMN NAMES
def standardize_columns(df):
    """Standardize column names for consistent processing."""

    df = df.copy()

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    column_mapping = {
        "pond": "pond_id",
        "pond_name": "pond_id",
        "date": "timestamp",
        "datetime": "timestamp",
        "do": "dissolved_oxygen",
        "do_mg_l": "dissolved_oxygen",
        "dissolved_oxygen_mg_l": "dissolved_oxygen",
        "turbidity_ntu": "turbidity"
    }

    df = df.rename(columns=column_mapping)

    return df


# 3. CLEAN DATASET
def clean_dataset(df):
    """Clean missing, duplicate, and invalid observations."""

    df = standardize_columns(df)

    required_columns = [
        "turbidity",
        "dissolved_oxygen"
    ]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(
                f"Missing required column: {column}"
            )

    original_count = len(df)

    # Convert research variables into numeric values
    for column in required_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # Convert timestamp when available
    if "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(
            df["timestamp"],
            errors="coerce"
        )

    # Remove missing research measurements
    df = df.dropna(subset=required_columns)

    # Remove physically impossible negative measurements
    df = df[
        (df["turbidity"] >= 0) &
        (df["dissolved_oxygen"] >= 0)
    ]

    # Remove duplicate observations
    df = df.drop_duplicates()

    cleaning_summary = {
        "original_rows": original_count,
        "cleaned_rows": len(df),
        "removed_rows": original_count - len(df)
    }

    return df, cleaning_summary


# 4. DESCRIPTIVE STATISTICS
def descriptive_statistics(df):
    """Calculate descriptive statistics and outlier counts."""

    results = {}

    variables = [
        "turbidity",
        "dissolved_oxygen"
    ]

    for column in variables:

        data = df[column].dropna()

        q1 = data.quantile(0.25)
        q3 = data.quantile(0.75)
        iqr = q3 - q1

        lower_bound = q1 - (1.5 * iqr)
        upper_bound = q3 + (1.5 * iqr)

        outliers = data[
            (data < lower_bound) |
            (data > upper_bound)
        ]

        results[column] = {
            "count": int(data.count()),
            "mean": float(data.mean()),
            "median": float(data.median()),
            "standard_deviation": float(data.std()),
            "variance": float(data.var()),
            "skewness": float(data.skew()),
            "minimum": float(data.min()),
            "maximum": float(data.max()),
            "range": float(data.max() - data.min()),
            "iqr": float(iqr),
            "outlier_count": int(outliers.count())
        }

    return results


# 5. CORRELATION ANALYSIS
def correlation_analysis(df):
    """Calculate Pearson and Spearman correlations."""

    pearson = df["turbidity"].corr(
        df["dissolved_oxygen"],
        method="pearson"
    )

    spearman = df["turbidity"].corr(
        df["dissolved_oxygen"],
        method="spearman"
    )

    return {
        "pearson_correlation": float(pearson),
        "spearman_correlation": float(spearman)
    }


# 6. GROUP COMPARISON
def compare_ponds(df):
    """Compare measurements across pond groups."""

    if "pond_id" not in df.columns:
        return None

    comparison = (
        df.groupby("pond_id")
        .agg(
            observation_count=("turbidity", "count"),
            average_turbidity=("turbidity", "mean"),
            average_dissolved_oxygen=(
                "dissolved_oxygen", "mean"
            )
        )
        .reset_index()
    )

    return comparison


# 7. SAVE CLEANED DATASET
def save_cleaned_dataset(df, output_path):
    """Save the cleaned dataset as a CSV file."""

    df.to_csv(output_path, index=False)

    return output_path