import pandas as pd
data = {
    "age": [19, 25, 32, 45, 52, 28, 36, 41, 23, 30],
    "sex": ["female", "male", "male", "female", "male", "female", "male", "female", "male", "female"],
    "bmi": [27.9, 22.4, 30.5, 25.8, 31.2, 24.6, 29.1, 26.5, 21.8, 28.3],
    "children": [0, 1, 2, 3, 1, 0, 2, 1, 0, 2],
    "smoker": ["yes", "no", "no", "yes", "yes", "no", "no", "yes", "no", "yes"],
    "region": ["southwest", "southeast", "northwest", "northeast", "southwest", "southeast", "northwest", "northeast", "southwest", "southeast"],
    "charges": [12000,15000,18000,24000,27000,30000,33000,36000,40000,43000]
}
df=pd.DataFrame(data)
print(df)
df.to_csv("insurance.csv", index=False)
print("csv file created successfully")