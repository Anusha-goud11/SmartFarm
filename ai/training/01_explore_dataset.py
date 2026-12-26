import pandas as pd

# Dataset location
file_path = "ai/datasets/crop_recommendation.csv"

# Load dataset
df = pd.read_csv(file_path)

print("\n========== DATASET INFORMATION ==========\n")

print("Dataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:")
print(df.duplicated().sum())

print("\nCrop distribution:")
print(df["label"].value_counts())

print("\nBasic statistics:")
print(df.describe())