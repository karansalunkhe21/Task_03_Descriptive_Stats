# Reflection – Task 03

## 1. Code Reusability

Most of the logic developed in Task 02 could be reused for this project. The primary changes involved removing dataset-specific assumptions and making the scripts flexible enough to process multiple CSV files. Functions for computing descriptive statistics required only minor modifications, while grouping operations needed to dynamically determine appropriate grouping columns.

---

## 2. Building a Dataset-Agnostic System

The largest design improvement was making the scripts independent of any particular dataset. Instead of hardcoding column names or file paths, each script accepts a CSV file as a command-line argument and automatically detects column types.

Grouping operations were also generalized by checking whether expected grouping columns exist before performing aggregation. This allows the same script to analyze Facebook Ads, Facebook Posts, and Twitter Posts without modification.

---

## 3. Cross-Platform Observations

Although all three datasets relate to the 2024 U.S. Presidential Election, each platform represents different types of activity.

The Facebook Ads dataset focuses on paid advertising campaigns, whereas Facebook Posts and Twitter Posts capture organic social media activity. The engagement metrics and distributions differ across platforms, reflecting different user behaviors and communication strategies.

Shared columns provide opportunities for comparison, while platform-specific fields capture unique characteristics of each dataset.

---

## 4. Generalizing the Analysis

Designing a reusable system required careful handling of varying schemas, missing values, and mixed data types. Automatic type inference, dynamic column detection, and reusable functions significantly reduced code duplication.

These improvements make the scripts applicable to many CSV datasets beyond the three provided for this assignment.

---

## 5. Comparison of the Three Approaches

### Pure Python

Developing the Pure Python implementation provided a deeper understanding of how descriptive statistics are calculated internally. However, implementing grouping, aggregation, and missing value handling manually required substantially more code.

### Pandas

Pandas offered the most straightforward development experience. Built-in functions for grouping, aggregation, descriptive statistics, and missing value handling significantly reduced implementation complexity.

### Polars

Polars introduced an expression-based programming model with strict typing and excellent performance. Although its syntax differs from Pandas, it scales efficiently for larger datasets and encourages more explicit data transformations.

---

## 6. AI-Assisted Development

AI tools such as ChatGPT were valuable for generating project structure, explaining unfamiliar APIs, and providing template implementations. However, the generated code required validation to ensure consistent statistical results across all three implementations.

The experience reinforced that AI is most effective as a development assistant rather than a replacement for testing and debugging.

---

## Overall Reflection

Task 03 shifted the focus from writing scripts for a single dataset to designing a reusable analytical system. Generalizing the code improved maintainability and reduced duplication while reinforcing software engineering principles such as modularity, parameterization, and reusable function design.

Among the three approaches, Pandas provided the best balance between usability and functionality, while Polars demonstrated superior scalability. Pure Python remained the most educational implementation because it exposed the underlying mechanics of descriptive statistical analysis.
