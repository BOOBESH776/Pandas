import pandas as pd

data_1 = [100,200,300]
series_1 = pd.Series(data_1)
series_1["0"] = 200
print(series_1.loc[0])


# task
data_2 =  ["Bulbasaur", "lvysaur", "Vanusaur", "Charmander", "Charmeleon", "Charlisard"]
series_2 = pd.Series(data_2, index=[1,2,3,4,5,6])
print(series_2)


data_3 = {"day 1" : 1000,"day 2":2000,"day 3": 3000}
print(pd.Series(data_3))