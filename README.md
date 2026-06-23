# Task 03 – Generalized Descriptive Statistics System

## Project Overview

This project extends the descriptive statistics analysis developed in Task 02 into a reusable system capable of analyzing multiple datasets with different schemas. Three independent implementations were developed using Pure Python, Pandas, and Polars. Each implementation automatically detects the structure of the input dataset, performs descriptive statistical analysis, and generates grouped summaries without requiring any code modifications.

The project analyzes three datasets related to the 2024 U.S. Presidential Election:

* Facebook Political Ads
* Facebook Posts
* Twitter (X) Posts

---

## Project Structure

```text
Task_03_Descriptive_Stats/
│
├── data/
├── outputs/
├── pure_python_stats.py
├── pandas_stats.py
├── polars_stats.py
├── cross_dataset_analysis.py
├── README.md
├── REFLECTION.md
├── CROSS_DATASET.md
└── requirements.txt
```

---

## Features

Each implementation performs:

* Dataset overview
* Row and column counts
* Missing value analysis
* Automatic data type detection
* Numeric descriptive statistics
* Categorical descriptive statistics
* Dynamic grouped analysis
* Schema-independent processing

---

## Installation

Clone the repository and install the required packages.

```bash
pip install -r requirements.txt
```

---

## Running the Scripts

### Facebook Ads

```bash
python pure_python_stats.py data/facebook_ads.csv
python pandas_stats.py data/facebook_ads.csv
python polars_stats.py data/facebook_ads.csv
```

### Facebook Posts

```bash
python pure_python_stats.py data/facebook_posts.csv
python pandas_stats.py data/facebook_posts.csv
python polars_stats.py data/facebook_posts.csv
```

### Twitter (X) Posts

```bash
python pure_python_stats.py data/twitter_posts.csv
python pandas_stats.py data/twitter_posts.csv
python polars_stats.py data/twitter_posts.csv
```

### Cross Dataset Analysis

```bash
python cross_dataset_analysis.py
```

---

## Summary of Findings

### Facebook Ads

The Facebook Ads dataset primarily contains paid political advertisements. Grouping by `page_id` and `ad_id` identifies organizations that purchased the largest number of advertisements and highlights campaign-level advertising activity.

### Facebook Posts

The Facebook Posts dataset represents organic content shared by political organizations. Compared to advertisements, posts contain richer textual information and more diverse engagement patterns.

### Twitter (X) Posts

The Twitter dataset contains campaign-related public posts with platform-specific engagement metrics. User interaction patterns differ from Facebook because of differences in audience behavior and platform design.

---

## Cross Dataset Comparison

A detailed comparison of the three datasets is available in **CROSS_DATASET.md**.

---

## Reflection

A discussion of implementation challenges, tool comparison, code reuse, and lessons learned is available in **REFLECTION.md**.

---

## Dataset

The datasets are **not included** in this repository.

Download the datasets from the course Google Drive and place them inside the `data/` directory before running the scripts.

```text
https://drive.google.com/file/d/1Jq0fPb-tq76Ee_RtM58fT0_M3o-JDBwe/view

```

---

## Dependencies

See **requirements.txt**.

---

## Author

Karan Santosh Salunkhe

MS Information Systems

Syracuse University
