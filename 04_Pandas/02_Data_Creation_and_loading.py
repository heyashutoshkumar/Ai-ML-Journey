import pandas as pd 
"""
Till now we know that , We can create the dataframe with the help of the dictionary of list, Now we will understand the list of dictionary.

1. Dictionary of List : In this we create many list inside a disctionary  In this each key plays as the colmn name and the value andar the key is colmn values.
2. List of Dictionary : In this many dictionary are created inside the a list, each disctionary create act a a individual row.

DATA LOADING :
--> We can use a csv , excel file in our .py file by loading them inside the file.
--> We can also create dataframe in the file can then put that dataframe to a csv or excel file and accordingling the data is converted to that form.

                                1. df=pd.read_csv(file.csv)  --> It is used to fetch the data i the csv file in the current file make it dataframe.
                                
                                2. df.to_csv(filename.csv,index=false/true) --> It is used to put the dataframe in the csv file and convert it to csv format , also index paramter help to store the data wit the default index colm or not.

                                3.df=pd.read_excel(file.xlsl) --> It is used to read excel file and form dataframe.

                                4.df=pd.to_excel(file.xlsl,index=true/false) --> Same store the dataframe in excel file in the excel format.

                                * we may need to install : pip install openpyxl to supprot excel formal in our environment.

"""
# Q: Create a list of dictionary 
data=[
    {"name" : "Ashutosh","marks":85},
    {"name":"Ambar","marks":100},
    {"name":"Mahii","marks":100}
]
df=pd.DataFrame(data)
print(df)
# Q : Store dataframe in csv file
df.to_csv("Students.csv",index=False)

# Q : Read the content of the csv file students.csv in the this file
student = pd.read_csv("Students.csv")
print(student)

