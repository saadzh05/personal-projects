# 🛒 PySpark E-commerce Analysis TP

A practical lab (TP) for analyzing e-commerce data using **Apache PySpark** on Google Colab. This project covers the full data analysis pipeline from raw data ingestion to actionable insights.

## 📋 Overview

This TP uses the **RetailRocket** e-commerce dataset and performs:

- **Exploratory Data Analysis (EDA)** — understanding the dataset structure
- **Data Cleaning** — handling nulls, type casting, deduplication
- **Feature Engineering** — creating user-level behavioral features
- **User Metrics Calculation** — views, add-to-carts, purchases, conversion rates
- **RFM Segmentation** — Recency, Frequency, Monetary customer segmentation
- **Temporal Analysis** — hourly and daily event trends
- **Conversion Funnel** — visualizing the customer purchase journey

## 📁 Project Structure

```
pyspark-ecommerce-tp/
├── TP_PySpark_BigData_Colab_FINAL.ipynb  # Main notebook (complete solution)
├── TP_PySpark_BigData_Fixed.ipynb        # Fixed/cleaned version
├── FIX_division_by_zero.py               # Utility: fix division errors
├── FIX_main_category.py                  # Utility: fix category mapping
├── conclusion_et_nettoyage.py            # Cleanup script
├── EXECUTION_ORDER.md                    # Step-by-step guide to run the TP
└── README.md
```

## 🚀 Getting Started

### Option 1: Google Colab (Recommended)

1. Upload `TP_PySpark_BigData_Colab_FINAL.ipynb` to [Google Colab](https://colab.research.google.com)
2. The notebook installs PySpark automatically
3. Upload your Kaggle API key (`kaggle.json`) to download the dataset
4. Run all cells in order

### Option 2: Local (Jupyter)

```bash
pip install pyspark pandas matplotlib seaborn kaggle
jupyter notebook TP_PySpark_BigData_Colab_FINAL.ipynb
```

## 📊 Dataset

**Source:** [RetailRocket Recommender System Dataset](https://www.kaggle.com/datasets/retailrocket/ecommerce-dataset) (Kaggle)

| File | Description |
|------|-------------|
| `events.csv` | User interaction logs (view, addtocart, transaction) |
| `category_tree.csv` | Product category hierarchy |
| `item_properties_part1/2.csv` | Item metadata |

> **Note:** Dataset is not included in the repo due to size. See `EXECUTION_ORDER.md` for how to download it.

## 🔧 Requirements

- Python 3.8+
- PySpark 3.x
- pandas, matplotlib, seaborn
- kaggle (for dataset download)

## 📈 Key Results

- Analyzed millions of e-commerce interaction events
- Built RFM segmentation identifying high-value vs. at-risk customers
- Identified peak shopping hours and conversion bottlenecks
- Visualized complete purchase funnel from view → purchase

## 📝 Notes

- The `FIX_*.py` scripts address common runtime errors (division by zero, category parsing)
- See `EXECUTION_ORDER.md` for the recommended order to run notebooks and scripts

---

*Part of the Big Data curriculum — ISTA OFPPT*
