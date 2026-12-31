import pandas as pd

df = pd.read_csv("data.csv")

# tall_pokemon = df[df["Height"] < 2]
# heavy_pokeman = df[df["Weight"]> 100]
water_pokeman = df[(df["Type1"]=="Water")|(df["Type2"]=="Water")]

print(water_pokeman)