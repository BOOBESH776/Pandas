import pandas as pd 

# Read csv file
df =pd.read_csv("data.csv")
print(df.to_string())

# read json file
df = pd.read_json("customer.json")
print(df.to_string())