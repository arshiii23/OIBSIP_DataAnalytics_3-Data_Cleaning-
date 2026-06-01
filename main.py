import pandas as pd
import os

print("Loading dataset...")

df = pd.read_csv("AB_NYC_2019.csv")

os.makedirs("outputs", exist_ok=True)

print("\nDataset Loaded Successfully!")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

duplicates = df.duplicated().sum()
print(f"\nDuplicate Rows: {duplicates}")

df = df.drop_duplicates()

if "name" in df.columns:
    df["name"] = df["name"].fillna("Unknown")

if "host_name" in df.columns:
    df["host_name"] = df["host_name"].fillna("Unknown")

for col in df.columns:
    if df[col].dtype in ["int64", "float64"]:
        df[col] = df[col].fillna(df[col].median())

for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].astype(str).str.strip()

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

df.to_csv(
    "outputs/cleaned_airbnb_data.csv",
    index=False
)

with open(
    "outputs/cleaning_report.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("DATA CLEANING REPORT\n")
    file.write("=" * 50 + "\n\n")
    file.write(f"Original Rows: {df.shape[0]}\n")
    file.write(f"Original Columns: {df.shape[1]}\n")
    file.write(f"Duplicate Rows Removed: {duplicates}\n\n")
    file.write("Missing Values After Cleaning:\n")
    file.write(str(df.isnull().sum()))

print("\nCleaning Completed Successfully!")
print("Cleaned dataset saved in outputs folder.")
print("Report generated successfully.")