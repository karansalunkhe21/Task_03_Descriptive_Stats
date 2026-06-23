import csv
import sys
import math
from collections import Counter, defaultdict


def load_csv(file_path):
    with open(file_path, mode="r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        return list(reader)


def is_missing(value):
    return value is None or str(value).strip() == ""


def to_float(value):
    try:
        if is_missing(value):
            return None
        return float(str(value).replace(",", ""))
    except ValueError:
        return None


def infer_column_type(values):
    non_missing = [v for v in values if not is_missing(v)]

    if not non_missing:
        return "empty"

    numeric_count = sum(1 for v in non_missing if to_float(v) is not None)

    if numeric_count == len(non_missing):
        return "numeric"

    return "categorical"


def mean(values):
    return sum(values) / len(values) if values else None


def median(values):
    if not values:
        return None

    values = sorted(values)
    n = len(values)
    middle = n // 2

    if n % 2 == 0:
        return (values[middle - 1] + values[middle]) / 2

    return values[middle]


def std_dev(values):
    if len(values) < 2:
        return None

    avg = mean(values)
    variance = sum((x - avg) ** 2 for x in values) / (len(values) - 1)
    return math.sqrt(variance)


def dataset_overview(rows, file_path):
    print("\nDATASET OVERVIEW")
    print("File:", file_path)
    print("Rows:", len(rows))

    if rows:
        print("Columns:", len(rows[0].keys()))
        print("Column Names:", list(rows[0].keys()))


def missing_values(rows):
    print("\nMISSING VALUES")

    columns = rows[0].keys()

    for col in columns:
        missing_count = sum(1 for row in rows if is_missing(row[col]))
        missing_percent = round((missing_count / len(rows)) * 100, 2)
        print(f"{col}: {missing_count} missing ({missing_percent}%)")


def data_types(rows):
    print("\nINFERRED DATA TYPES")

    columns = rows[0].keys()
    types = {}

    for col in columns:
        values = [row[col] for row in rows]
        col_type = infer_column_type(values)
        types[col] = col_type
        print(f"{col}: {col_type}")

    return types


def numeric_statistics(rows, column_types):
    print("\nNUMERIC STATISTICS")

    for col, col_type in column_types.items():
        if col_type == "numeric":
            values = [to_float(row[col]) for row in rows if to_float(row[col]) is not None]

            print(f"\nColumn: {col}")
            print("Count:", len(values))
            print("Mean:", mean(values))
            print("Min:", min(values) if values else None)
            print("Max:", max(values) if values else None)
            print("Standard Deviation:", std_dev(values))
            print("Median:", median(values))


def categorical_statistics(rows, column_types):
    print("\nCATEGORICAL STATISTICS")

    for col, col_type in column_types.items():
        if col_type == "categorical":
            values = [row[col] for row in rows if not is_missing(row[col])]
            counts = Counter(values)

            print(f"\nColumn: {col}")
            print("Count:", len(values))
            print("Unique Count:", len(counts))

            if counts:
                mode, frequency = counts.most_common(1)[0]
                print("Mode:", mode)
                print("Mode Frequency:", frequency)

            print("Top 5 Values:")
            print(counts.most_common(5))


def group_by(rows, group_cols):
    groups = defaultdict(list)

    for row in rows:
        key = tuple(row[col] for col in group_cols)
        groups[key].append(row)

    return groups


def grouped_analysis(rows):
    print("\nGROUPED ANALYSIS")

    columns = rows[0].keys()

    possible_single_groups = ["page_id", "account_id", "user_id", "author_id"]

    for group_col in possible_single_groups:
        if group_col in columns:
            print(f"\nGrouped by {group_col}")
            groups = group_by(rows, [group_col])

            sorted_groups = sorted(groups.items(), key=lambda x: len(x[1]), reverse=True)

            for key, group_rows in sorted_groups[:20]:
                print(key, "Row Count:", len(group_rows))

            break

    possible_double_groups = [
        ["page_id", "ad_id"],
        ["page_id", "post_id"],
        ["account_id", "post_id"],
        ["account_id", "tweet_id"],
        ["user_id", "tweet_id"]
    ]

    for group_cols in possible_double_groups:
        if all(col in columns for col in group_cols):
            print(f"\nGrouped by {group_cols}")
            groups = group_by(rows, group_cols)

            sorted_groups = sorted(groups.items(), key=lambda x: len(x[1]), reverse=True)

            for key, group_rows in sorted_groups[:20]:
                print(key, "Row Count:", len(group_rows))

            break


def analyze_dataset(file_path):
    rows = load_csv(file_path)

    if not rows:
        print("No rows found.")
        return

    dataset_overview(rows, file_path)
    missing_values(rows)
    column_types = data_types(rows)
    numeric_statistics(rows, column_types)
    categorical_statistics(rows, column_types)
    grouped_analysis(rows)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python pure_python_stats.py data/file_name.csv")
    else:
        analyze_dataset(sys.argv[1])