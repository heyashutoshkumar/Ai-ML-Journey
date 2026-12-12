import pandas as pd 
threshold=90
df=pd.read_csv("Students.csv")
result=df[df["marks"]>threshold]
print("Marks greater than 90 :")
print(result)