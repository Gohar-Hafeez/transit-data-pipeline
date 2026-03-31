# 🏢 National Transit Asset Management - ETL Pipeline

## 📌 Project Overview
This project is an automated Data Engineering (ETL) pipeline built for the "National Transit & Infrastructure Board" (Simulated Client). It processes messy, human-entered survey data from field engineers, cleans it, validates the existence of physical image assets on the local drive, and generates a production-ready Master CSV Report.

## 🛠️ The Problem Solved
Field engineers often submit data with inconsistent casing, missing values, and sometimes forget to upload the actual site images. This script completely automates the Quality Assurance (QA) and cleaning process, reducing hours of manual data entry to a few seconds.

## ⚙️ Pipeline Architecture (How It Works)
1. **Data Ingestion:** Loads raw, unstructured survey data using `Pandas`.
2. **Data Transformation (Cleaning):**
   * **Imputation:** Automatically fills missing values (e.g., empty `Area_sqft` becomes `0`).
   * **Standardization:** Converts chaotic text entries (like `lAhoRe` or `karachi`) into standard Title Case (`Lahore`).
   * **Filtering:** Removes obsolete records (e.g., properties marked as 'Abandoned').
3. **Data Enrichment (Validation):** Uses the Python `os` module to scan the local `site_images/` directory. It cross-references the dataset to verify if the physical image exists and calculates its file size in KB. Flags missing images.
4. **Data Loading:** Exports the final, pristine dataset as `Clean_Asset_Report.csv` for the management dashboard.

## 💻 Tech Stack
* **Python 3.x**
* **Pandas:** For vectorized data manipulation and cleaning.
* **OS Module:** For file system interaction and binary size extraction.