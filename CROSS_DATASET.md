# Cross Dataset Analysis

## Overview

This report compares the three datasets used in Task 03:

* Facebook Political Ads
* Facebook Posts
* Twitter (X) Posts

Although all three datasets relate to political activity during the 2024 U.S. Presidential Election, each represents a different communication channel and therefore exhibits different structural characteristics.

---

## Common Columns

Several columns are shared across multiple datasets, including identifiers, timestamps, and engagement-related fields. These common columns enable comparisons across platforms while preserving each dataset's unique characteristics.

Examples of commonly shared fields include:

* Page or Account Identifier
* Date or Timestamp
* Engagement Metrics
* Platform Metadata

---

## Facebook Ads

### Characteristics

* Paid political advertisements
* Advertisement-specific identifiers
* Campaign spending information
* Sponsoring organizations

### Key Observations

* Multiple advertisements originate from the same pages.
* Grouping by page identifies organizations with the highest advertising activity.
* Advertisement-level analysis reveals campaign distribution across pages.

---

## Facebook Posts

### Characteristics

* Organic content published by political organizations
* Rich textual information
* User engagement through reactions, comments, and shares

### Key Observations

* Engagement varies considerably across pages.
* Posts contain longer text fields compared with advertisements.
* Missing values are primarily associated with optional metadata fields.

---

## Twitter (X) Posts

### Characteristics

* Public campaign-related posts
* Account-level engagement
* Platform-specific metadata

### Key Observations

* Engagement metrics differ noticeably from Facebook.
* Twitter interactions are generally more frequent but shorter in textual content.
* Platform-specific identifiers required dynamic grouping logic.

---

## Comparison

| Feature                   | Facebook Ads     | Facebook Posts | Twitter Posts |
| ------------------------- | ---------------- | -------------- | ------------- |
| Primary Purpose           | Paid Advertising | Organic Posts  | Organic Posts |
| Rich Text Content         | Limited          | High           | Medium        |
| Campaign Information      | Yes              | Limited        | Limited       |
| Engagement Metrics        | Available        | Available      | Available     |
| Platform-Specific Columns | Many             | Moderate       | Many          |

---

## Overall Findings

The three datasets complement one another by representing different aspects of political communication during the election cycle.

Facebook Ads provide insight into paid campaign strategies, while Facebook Posts and Twitter Posts capture organic communication and audience engagement. Despite schema differences, dynamic data type detection and reusable grouped analysis enabled all three datasets to be analyzed using the same generalized scripts.

The comparison demonstrates the value of building dataset-independent analytical systems capable of adapting to different schemas while producing consistent descriptive statistics.
