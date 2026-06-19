# Thiranex-Task-3
Exploratory Data Analysis (EDA) Project
# Laptop Price Analysis - Exploratory Data Analysis (EDA)

## Overview

This project performs Exploratory Data Analysis (EDA) on a laptop dataset to identify the factors that influence laptop prices. The analysis includes data cleaning, feature engineering, statistical summaries, correlation analysis, and visualization of key trends.

## Dataset

The project uses the file:

- `laptop_data.csv`

The dataset contains information about laptops such as:

- Company
- Type
- Screen Resolution
- CPU
- RAM
- Storage
- GPU
- Weight
- Price

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Regular Expressions (re)

## Features Implemented

### Data Cleaning

- Removes unnecessary index columns.
- Converts RAM values from strings to integers.
- Converts weight values from strings to float.

### Feature Engineering

#### Display Features

- Extracts:
  - Touchscreen availability
  - IPS panel availability
  - Screen width resolution
  - Screen height resolution

#### CPU Categorization

Groups processors into:

- Intel Core i7
- Intel Core i5
- Intel Core i3
- Other Intel Processors
- AMD Processors

#### Storage Extraction

Separates storage into:

- SSD Capacity (GB)
- HDD Capacity (GB)

#### GPU Categorization

Extracts GPU brand:

- Intel
- Nvidia
- AMD

### Statistical Analysis

Generates:

- Dataset information summary
- Descriptive statistics
- Correlation analysis between numerical features and price

## Visualizations Generated

### 1. Price Distribution

File:
```
price_distribution.png
```

Shows the distribution of laptop prices.

### 2. Correlation Heatmap

File:
```
correlation_heatmap.png
```

Displays relationships between numerical features.

### 3. Average Price by Categories

File:
```
price_by_categories.png
```

Includes:

- Average Price by Company
- Average Price by Laptop Type
- Average Price by CPU Brand

### 4. Price vs RAM and SSD

File:
```
price_vs_ram_ssd.png
```

Shows how RAM and SSD capacity influence laptop prices.

## Project Structure

```text
├── laptop_data.csv
├── eda_analysis.py
├── price_distribution.png
├── correlation_heatmap.png
├── price_by_categories.png
├── price_vs_ram_ssd.png
└── README.md
```

The script will:

1. Load and clean the dataset.
2. Engineer new features.
3. Generate statistical summaries.
4. Create visualizations.
5. Save charts to the project directory.

## Key Insights

The analysis helps identify:

- Impact of RAM on laptop pricing
- Effect of SSD storage on price
- Influence of CPU category
- Brand-wise pricing trends
- Relationship between hardware specifications and cost
