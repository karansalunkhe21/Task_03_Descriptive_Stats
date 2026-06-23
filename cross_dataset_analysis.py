import pandas as pd


DATASETS = {
    "Facebook Ads": "data/2024_fb_ads_president_scored_anon.csv",
    "Facebook Posts": "data/2024_fb_posts_president_scored_anon.csv",
    "Twitter Posts": "data/2024_tw_posts_president_scored_anon.csv"
}


def load_datasets():
    datasets = {}

    for name, path in DATASETS.items():
        datasets[name] = pd.read_csv(path)

    return datasets


def find_common_columns(datasets):
    column_sets = [set(df.columns) for df in datasets.values()]
    common_columns = set.intersection(*column_sets)
    return sorted(common_columns)


def compare_common_columns(datasets, common_columns):
    report_lines = []

    report_lines.append("# Cross Dataset Analysis\n")
    report_lines.append("## Common Columns Across All Datasets\n")

    for col in common_columns:
        report_lines.append(f"- {col}")

    report_lines.append("\n## Summary Statistics for Shared Numeric Columns\n")

    for col in common_columns:
        numeric_available = True

        for df in datasets.values():
            if not pd.api.types.is_numeric_dtype(df[col]):
                numeric_available = False
                break

        if numeric_available:
            report_lines.append(f"\n### {col}\n")

            for name, df in datasets.items():
                report_lines.append(f"**{name}**")
                report_lines.append(f"- Count: {df[col].count()}")
                report_lines.append(f"- Mean: {df[col].mean()}")
                report_lines.append(f"- Min: {df[col].min()}")
                report_lines.append(f"- Max: {df[col].max()}")
                report_lines.append(f"- Median: {df[col].median()}\n")

    report_lines.append("\n## Observations\n")
    report_lines.append(
        "The shared columns allow comparison across Facebook Ads, Facebook Posts, "
        "and Twitter/X Posts. Numeric engagement-related columns can reveal how "
        "activity differs across platforms. Differences may be caused by platform "
        "design, audience behavior, campaign strategy, or data collection methods."
    )

    return "\n".join(report_lines)


def save_report(report, output_file="CROSS_DATASET.md"):
    with open(output_file, "w", encoding="utf-8") as file:
        file.write(report)


def main():
    datasets = load_datasets()
    common_columns = find_common_columns(datasets)
    report = compare_common_columns(datasets, common_columns)

    print(report)
    save_report(report)

    print("\nCROSS_DATASET.md has been created successfully.")


if __name__ == "__main__":
    main()