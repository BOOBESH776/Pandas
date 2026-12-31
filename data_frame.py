import pandas as pd
# index      Name  Age    Position
# Emp-1    Luffy   19     Captain
# Emp-2     Zoro   21  Right-Hand
# Emp-3    Sanji   21   Left-Hand
# Emp-4     Nami   20   Navigator
# Emp-5    Usopp   19      Sniper
# Emp-6  Chopper   17      Doctor

data = {"Name": ["Lufffy", "Zoro", "Sanji", "Nami", "Usopp", "Chopper"],
        "Age":[19,21,21,20,19,17],
        "Position":["Captain","Right-Hand","Left-hand","Navigator","Sniper","Docter"]
        }

# add new column
data["gender"] = ["f","m","m","f","m","m"]

df = pd.DataFrame(data)
# print(df)
# add a new Row
new_row = pd.DataFrame([{"Name":"kishore","Age":19,"Position":"Sniper","gender":"m"}],index=["6"])
df = pd.concat([df,new_row])

# #print the data
print(df)