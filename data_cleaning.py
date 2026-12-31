import pandas as pd

df = pd.read_csv("data.csv")

# drop column
# df = df.drop(columns=["No"])
# print(df.to_string())

# Missing Data / Removing Row if the row has a n/a value the row will be remove by using dropna
# df = df.dropna(subset=["Type2"])
# print(df.to_string())

# Replace a n/a value to validate data like n/a to None

# df = df.fillna({"Type2":"None"})
# print(df)

# Fix inconsistent Value using replace
# df["Type1"] = df["Type1"].replace({"Grass":"GRASS"})
# print(df)

# Standardize Text
# df["Name"] = df["Name"].str.upper()
# print(df)

# fix dataType
# df["Legendary"] = df["Legendary"].astype(bool)
# print(df.to_string())

#Remove Duplicate Value

# df = df.drop_duplicates()
# print(df)