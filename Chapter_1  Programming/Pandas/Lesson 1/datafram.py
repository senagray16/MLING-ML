import pandas as pd

#dataframes: They tabular like datas used to repsent things tebularly

dik = {"Name":["Abebe","Kebede","Ayelu"],"Age":[20,21,22]}

df = pd.DataFrame(dik,index=[1,2,3])#index changes the labe or the row discription default is 0 1 2 3
print(df)

#To add a new column
df["Job"]=["Teacher","Engineer","Schientist"]
print(df)

#to add a new row
new_row = pd.DataFrame([{"Name":"Zeleke","Age":33,"Job":"Teacher"}],index=[4])
df = pd.concat([df,new_row])
print(df)