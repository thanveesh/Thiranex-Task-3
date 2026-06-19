import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import re
sns.set_theme(style='whitegrid')
df = pd.read_csv('laptop_data.csv')
if df.columns[0] == 'Unnamed: 0' or df.columns[0] == '':
    df = df.iloc[:, 1:]
print("--- 1. Initial Data Info ---")
print(df.info())
print("\n--- 2. Cleaning Data & Engineering Features... ---")
df['Ram'] = df['Ram'].str.replace('GB', '').astype(int)
df['Weight'] = df['Weight'].str.replace('kg', '').astype(float)
df['Touchscreen'] = df['ScreenResolution'].apply(lambda x: 1 if 'Touchscreen' in x else 0)
df['IPS'] = df['ScreenResolution'].apply(lambda x: 1 if 'IPS' in x else 0)
def extract_res(res_str):
    matches = re.findall(r'(\d+)x(\d+)', res_str)
    if matches:
        return int(matches[0][0]), int(matches[0][1])
    return np.nan, np.nan
df['X_res'], df['Y_res'] = zip(*df['ScreenResolution'].apply(extract_res))
def fetch_cpu_brand(text):
    if 'Intel Core i7' in text:
        return 'Intel Core i7'
    elif 'Intel Core i5' in text:
        return 'Intel Core i5'
    elif 'Intel Core i3' in text:
        return 'Intel Core i3'
    elif 'Intel' in text:
        return 'Other Intel Processor'
    else:
        return 'AMD Processor'
df['Cpu_Brand'] = df['Cpu'].apply(fetch_cpu_brand)
def extract_storage_capacity(memory_str):
    memory_str = str(memory_str).replace('.0', '')
    ssd = 0
    hdd = 0
    parts = [p.strip() for p in memory_str.split('+')]
    for part in parts:
        val_match = re.search(r'(\d+)(GB|TB)', part)
        if val_match:
            val = int(val_match.group(1))
            unit = val_match.group(2)
            if unit == 'TB':
                val *= 1024
            
            if 'SSD' in part:
                ssd += val
            elif 'HDD' in part:
                hdd += val
    return ssd, hdd
df['SSD'], df['HDD'] = zip(*df['Memory'].apply(extract_storage_capacity))
df['Gpu_Brand'] = df['Gpu'].apply(lambda x: x.split()[0])
df = df[df['Gpu_Brand'].isin(['Intel', 'Nvidia', 'AMD'])]
print("\n--- 3. Numerical Data Summary Statistics ---")
numeric_cols = ['Price', 'Inches', 'Ram', 'Weight', 'Touchscreen', 'IPS', 'X_res', 'Y_res', 'SSD', 'HDD']
print(df[numeric_cols].describe())
print("\n--- 4. Feature Correlations with Price ---")
correlations = df[numeric_cols].corr()['Price'].sort_values(ascending=False)
print(correlations)
print("\n--- 5. Generating and Saving Charts... ---")
plt.figure(figsize=(8, 5))
sns.histplot(df['Price'], kde=True, color='teal')
plt.title('Distribution of Laptop Prices', fontsize=14, pad=15)
plt.xlabel('Price')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('price_distribution.png')
plt.close()
plt.figure(figsize=(9, 7))
corr_matrix = df[numeric_cols].corr()
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5)
plt.title('Correlation Heatmap of Laptop Features', fontsize=14, pad=15)
plt.tight_layout()
plt.savefig('correlation_heatmap.png')
plt.close()
fig, axes = plt.subplots(3, 1, figsize=(12, 16))
company_order = df.groupby('Company')['Price'].mean().sort_values(ascending=False).index
sns.barplot(x='Price', y='Company', data=df, order=company_order, ax=axes[0], palette='viridis', errorbar=None)
axes[0].set_title('Average Price by Company Brand', fontsize=13)
type_order = df.groupby('TypeName')['Price'].mean().sort_values(ascending=False).index
sns.barplot(x='Price', y='TypeName', data=df, order=type_order, ax=axes[1], palette='plasma', errorbar=None)
axes[1].set_title('Average Price by Laptop Form Factor Type', fontsize=13)
cpu_order = df.groupby('Cpu_Brand')['Price'].mean().sort_values(ascending=False).index
sns.barplot(x='Price', y='Cpu_Brand', data=df, order=cpu_order, ax=axes[2], palette='magma', errorbar=None)
axes[2].set_title('Average Price by CPU Tier', fontsize=13)
plt.tight_layout()
plt.savefig('price_by_categories.png')
plt.close()
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
sns.boxplot(x='Ram', y='Price', data=df, ax=axes[0], palette='Blues')
axes[0].set_title('Laptop Price Spread vs RAM Capacity', fontsize=13)
axes[0].set_xlabel('RAM (GB)')
sns.boxplot(x='SSD', y='Price', data=df, ax=axes[1], palette='Purples')
axes[1].set_title('Laptop Price Spread vs SSD Capacity', fontsize=13)
axes[1].set_xlabel('SSD Capacity (GB)')
plt.tight_layout()
plt.savefig('price_vs_ram_ssd.png')
plt.close()
print("\nEDA Completed successfully! Charts saved to your workspace directory.")