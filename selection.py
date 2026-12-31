import pandas as pd

# df = pd.read_csv("non_coding_hobbies.csv")
# print(df.to_string())

# single column
# print(df[["hobby_name"]])

# multiple column
# print(df[["hobby_name","category","setting"]])

# selecting by row
# print(df.loc[0])

# By integer range
# print(df.iloc[0:3])

df = pd.read_csv("non_coding_hobbies.csv", index_col="hobby_name")
hobby = input("Enter Your Hobby name : ")

try:
    print(df.loc[hobby])
except KeyError:
    print(f"{hobby} not found")