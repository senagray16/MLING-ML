import pandas as pd

#series: is a panda one dimensional array it is labeled.

data = [100,200,300]

dd = pd.Series(data, index=["a","b","c"])#index sets the label default is 1234...
print(dd)
print(dd.loc["a"])#returns by label
print(dd.iloc[0])#returns by index
print(dd[dd>200])#filtering

dik = {"a":100,"b":200,"c":300}
series2 = pd.Series(dik)
print(series2) #it uses the keys of the dictionary as the label and values as the vales
