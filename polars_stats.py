import sys
import polars as pl


def load_data(file_path):
    return pl.read_csv(file_path, ignore_errors=True)


def dataset_overview(df, file_path):
    print("\nDATASET OVERVIEW")
    print("File:", file_path)
    print("Rows:", df.height)
    print("Columns:", df.width)


def missing_values(df):
    print("\nMISSING VALUES")

    missing = df.select([
        pl.col(col).null_count().alias(col)
        for col in df.columns
    ])

    print(missing)


def data_types(df):
    print("\nDATA TYPES")

    for col, dtype in zip(df.columns, df.dtypes):
        print(f"{col}: {dtype}")


def get_numeric_columns(df):
    numeric_types = [
        pl.Int8, pl.Int16, pl.Int32, pl.Int64,
        pl.UInt8, pl.UInt16, pl.UInt32, pl.UInt64,
        pl.Float32, pl.Float64
    ]

    return [
        col for col, dtype in zip(df.columns, df.dtypes)
        if dtype in numeric_types
    ]


def numeric_statistics(df):
    print("\nNUMERIC STATISTICS")

    numeric_cols = get_numeric_columns(df)

    for col in numeric_cols:
        print(f"\nColumn: {col}")

        stats = df.select([
            pl.col(col).count().alias("count"),
            pl.col(col).mean().alias("mean"),
            pl.col(col).min().alias("min"),
            pl.col(col).max().alias("max"),
            pl.col(col).std().alias("std"),
            pl.col(col).median().alias("median")
        ])

        print(stats)


def categorical_statistics(df):
    print("\nCATEGORICAL STATISTICS")

    numeric_cols = get_numeric_columns(df)
    categorical_cols = [col for col in df.columns if col not in numeric_cols]

    for col in categorical_cols:
        print(f"\nColumn: {col}")

        print(
            df.select([
                pl.col(col).count().alias("count"),
                pl.col(col).n_unique().alias("unique_count")
            ])
        )

        print("Top 5 Values:")
        print(
            df.group_by(col)
            .len()
            .sort("len", descending=True)
            .head(5)
        )


def grouped_analysis(df):
    print("\nGROUPED ANALYSIS")

    possible_single_groups = ["page_id", "account_id", "user_id", "author_id"]

    for group_col in possible_single_groups:
        if group_col in df.columns:
            print(f"\nGrouped by {group_col}")

            print(
                df.group_by(group_col)
                .len()
                .sort("len", descending=True)
                .head(20)
            )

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

            print(
                df.group_by(group_cols)
                .len()
                .sort("len", descending=True)
                .head(20)
            )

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
        print("Usage: python polars_stats.py data/file_name.csv")
    else:
        analyze_dataset(sys.argv[1])