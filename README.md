# LASER-DATA-ANALYSIS-PROJECT

# CAD vs Client Data Validation System

## Overview

The CAD vs Client Data Validation System is a data validation tool designed to compare **Client Data** with **CAD Output** to ensure manufacturing accuracy.

The system extracts, processes, and validates:

* Part Number
* Thickness (MM)
* Quantity

It helps identify mismatches between design requirements and manufacturing output.

---

## Problem Statement

In manufacturing workflows, inconsistencies between Client Data and CAD Output can lead to:

* Production errors
* Material wastage
* Increased costs

Manual validation is time-consuming and error-prone. This system automates the comparison process.

---

## Features

* Automatic data extraction from Excel files
* Part Number parsing from CAD data
* Thickness (MM) extraction from:

  * Client Data (Description column)
  * CAD Output (Part Name)
* CAD-driven validation (only MM present in CAD is considered)
* Comparison based on:

  * Part Number
  * Thickness (MM)
  * Quantity
* Clear validation status:

  * MATCH
  * QUANTITY MISMATCH
  * MISSING IN CAD
  * EXTRA IN CAD
* Downloadable Excel report

---

## Input Files

### Client Data (Excel)

Required columns:

| Column Name | Description                                 |
| ----------- | ------------------------------------------- |
| Item No     | Unique identifier                           |
| Part Number | Engineering part ID                         |
| Description | Contains thickness (e.g., PLT 10 THK X ...) |
| Qty         | Required quantity                           |

---

### CAD Output (Excel)

Required columns:

| Column Name | Description                                               |
| ----------- | --------------------------------------------------------- |
| Part name   | Contains Part + Thickness (e.g., HT45H-MF-BPLT-11-8MM-Q1) |
| Amount:     | Quantity                                                  |

---

## Data Processing Logic

### Step 1: Data Extraction

Client Data:

* Extract Part Number
* Extract MM from Description using pattern matching

CAD Output:

* Extract Part Number using pattern:
  HT45H-MF-BPLT-11-8MM-Q1 → HT45H-MF-BPLT-11
* Extract MM from Part Name

---

### Step 2: CAD as Source of Truth

* Only thickness values present in CAD are considered
* Client Data is filtered accordingly

---

### Step 3: Comparison Logic

Matching is performed using:

Part Number + MM

Then quantity is validated.

---

## Output Screenshots

![Application Running](https://github.com/VSUBASHRAJ/LASER-DATA-ANALYSIS-PROJECT/blob/main/Output%201%20Screenshot.png)

![Application Running](https://github.com/VSUBASHRAJ/LASER-DATA-ANALYSIS-PROJECT/blob/main/Output%202%20Screenshot.png)

![Application Running](https://github.com/VSUBASHRAJ/LASER-DATA-ANALYSIS-PROJECT/blob/main/Output%203%20Screenshot.png)

![Application Running](https://github.com/VSUBASHRAJ/LASER-DATA-ANALYSIS-PROJECT/blob/main/Output%204%20Screenshot.png)

![Application Running](https://github.com/VSUBASHRAJ/LASER-DATA-ANALYSIS-PROJECT/blob/main/Quantity%20Miss%20Match%20Screenshot.png)

![Application Running](https://github.com/VSUBASHRAJ/LASER-DATA-ANALYSIS-PROJECT/blob/main/Report%20Download.png)

![Application Running](https://github.com/VSUBASHRAJ/LASER-DATA-ANALYSIS-PROJECT/blob/main/Report%20Downloaded%20Excel%20Screenshot.png)


### Final Comparison Table

| Item No | Part Number | MM | Quantity (Client Data) | Quantity (CAD) | Status |
| ------- | ----------- | -- | ---------------------- | -------------- | ------ |

---

### Status Meaning

| Status            | Meaning                               |
| ----------------- | ------------------------------------- |
| MATCH             | Perfect match                         |
| QUANTITY MISMATCH | Quantity differs                      |
| MISSING IN CAD    | Present in Client Data but not in CAD |
| EXTRA IN CAD      | Present in CAD but not in Client Data |

---

## Example

### Client Data

| Part Number      | Description     | Qty |
| ---------------- | --------------- | --- |
| HT45H-MF-BPLT-11 | PLT 8 THK X ... | 1   |

### CAD Output

| Part Name               | Qty |
| ----------------------- | --- |
| HT45H-MF-BPLT-11-8MM-Q1 | 1   |

### Output

| Part Number      | MM   | Status |
| ---------------- | ---- | ------ |
| HT45H-MF-BPLT-11 | 8 MM | MATCH  |

---

## Tech Stack

* Python
* Streamlit
* Pandas
* Regular Expressions (Regex)

---

## How to Run

Install dependencies:

pip install streamlit pandas openpyxl

Run the application:

streamlit run app.py

---

## Output Options

* Interactive table view
* Downloadable Excel report

---

## Use Cases

* Manufacturing validation
* Fabrication workflows
* ERP data verification
* Sheet metal production
* Engineering quality checks

---

## Future Enhancements

* Excel highlighting for mismatches
* Dashboard analytics
* Automated mismatch explanation
* Tolerance-based comparison
* PDF report generation

---

## Author

Subash Raj V
B.Tech Information Technology (2025)

---

## Conclusion

This system automates validation between Client Data and CAD Output, improving accuracy, reducing manual effort, and supporting efficient manufacturing workflows.
