import pandas as pd

df = pd.read_csv("data.csv")

print(df["date"])#only the date column
print(df[["attempts","date"]])#two column

#selection by row
print(df.loc[0])


print(df.loc[0:2,"date"])

local = df[df["date"]=="2026-12-01"]

#aggrigate function
print(df.mean(numeric_only=True))
print(df.sum(numeric_only=True))
print(df.count())

print(df["solved"].mean())

#grouping elements by something they have in common
print(df)
group = df.groupby("rating")
print(group["rating"].mean())

#data cleaning
#a. droping a column

droped = df.drop(columns=["date","solved"])
print(droped)
#b. dropal of incomplete rowns
droped2 = df.dropna(subset=["solved"])
print(droped2)
#c. fill not available values

droped3 = df["solved"].replace({False:True,True:False})
print(droped3)
#d. standardize a text
droped4 = df["problem_name"].str.lower()
print(droped4)

#e. fix data types
droped5 = df["solved"].astype(int)
print(droped5)