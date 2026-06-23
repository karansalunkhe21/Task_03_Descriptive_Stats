import sys
import pandas as pd


def load_data(file_path):
    return pd.read_csv(file_path)


def dataset_overview(df, file_path):
    print("\nDATASET OVERVIEW")
    print("File:", file_path)
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])


def missing_values(df):
    print("\nMISSING VALUES")
    missing = pd.DataFrame({
        "missing_count": df.isnull().sum(),
        "missing_percent": (df.isnull().sum() / len(df) * 100).round(2)
    })
    print(missing)


def data_types(df):
    print("\nDATA TYPES")
    print(df.dtypes)


def numeric_statistics(df):
    print("\nNUMERIC STATISTICS")
    numeric_cols = df.select_dtypes(include="number").columns

    for col in numeric_cols:
        print(f"\nColumn: {col}")
        print("Count:", df[col].count())
        print("Mean:", df[col].mean())
        print("Min:", df[col].min())
        print("Max:", df[col].max())
        print("Standard Deviation:", df[col].std())
        print("Median:", df[col].median())


def categorical_statistics(df):
    print("\nCATEGORICAL STATISTICS")
    categorical_cols = df.select_dtypes(exclude="number").columns

    for col in categorical_cols:
        print(f"\nColumn: {col}")
        print("Count:", df[col].count())
        print("Unique Count:", df[col].nunique())

        mode = df[col].mode(dropna=True)
        if not mode.empty:
            print("Mode:", mode.iloc[0])
            print("Mode Frequency:", df[col].value_counts(dropna=True).iloc[0])

        print("Top 5 Values:")
        print(df[col].value_counts(dropna=False).head(5))


def grouped_analysis(df):
    print("\nGROUPED ANALYSIS")

    possible_single_groups = ["page_id", "account_id", "user_id", "author_id"]

    for group_col in possible_single_groups:
        if group_col in df.columns:
            print(f"\nGrouped by {group_col}")
            print(df.groupby(group_col).size().sort_values(ascending=False).head(20))
            break

    possible_double_groups = [
        ["page_id", "ad_id"],
        ["page_id", "post_id"],
        ["account_id", "post_id"],
        ["account_id", "tweet_id"],
        ["user_id", "tweet_id"]
    ]

    for group_cols in possible_double_groups:
        if all(col in df.columns for col in group_cols):
            print(f"\nGrouped by {group_cols}")
            print(df.groupby(group_cols).size().sort_values(ascending=False).head(20))
            break


def analyze_dataset(file_path):
    df = load_data(file_path)

    dataset_overview(df, file_path)
    missing_values(df)
    data_types(df)
    numeric_statistics(df)
    categorical_statistics(df)
    grouped_analysis(df)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python pandas_stats.py data/file_name.csv")
    else:
        analyze_dataset(sys.argv[1])