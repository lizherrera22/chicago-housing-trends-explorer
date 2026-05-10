import pandas as pd

df = pd.read_csv("data/raw/inside_airbnb_listings.csv")

print("Dataset loaded successfully")
print(df.head())

print("\nColumns:")
print(df.columns)

print("\nDataset info:")
print(df.info())

# important columns to explore
important_columns = [
    "neighbourhood",
    "price",
    "room_type",
    "availability_365",
    "number_of_reviews",
    "reviews_per_month"
]

print("\n Summary statistics for important columns:")
print(df[important_columns].head())

