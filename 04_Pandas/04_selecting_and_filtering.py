import pandas as pd 
"""
Selecting :
We can select the data from the dataframe in different ways:

            1. sample["Clm_Name"] --> We can select any particular column data .
            2. sample[["Clm_Name","Clm_Name2"]] --> Select Multiple column data.
            3. sample.loc[label of row/clm] --> We can select any particular row by giving the lable of the dataframe.
                                            --> It is very important that if we provide the range of the labels then both the border valeu are inclusive.
            4. sample.loc[label,["colm_name"]] --> We can select any particular colm of the label.
            5. sample.loc[label,[["Colm1","Colm2"]]] --> We can select multiple colms.
            6. sample.iloc[position] --> In this the data is selected on the basis of the position of the data.
            7. sample.iloc[x:y,["colm"]] --> Here the y position is not included , and here we are selecting the particular colm for the different rows.

BOOLEAN FILTERING : 
            
            1. print(df[df["marks"]>80]) --> This is a kind of boolean masking we are printing all the rows whose marks are greater than 80.and
            2. print(df[marks]>80 )  --> This not printing the row data , It will print only the true and false for that colm measn where condition is satisfied than true else false.
            3. print(df[(df[marks]>60) & (df[marks]<90)]) --> Multiple condition .
            4. print(df[df[marks]==90]) -->Print all the rows in which the marks are 90.
"""
data= {
    "Name" :["Ashutosh" , "Ambar" ,"Mahii" ,"RAM"],
    "Age" :[20,18,19,100],
    "Marks" : [99,100,98,100]
}
df=pd.DataFrame(data)

#Q Print Name colm only

print(df["Name"])

# Q2 Print the name and column name only 

print(df[["Name","Age"]])

# Q3 Use lable which is index 2 for printing entire row

print(df.loc[2])

# Q4 Print the first row and third clm value

print(df.iloc[0,2])

# Q5 Print those student marks whose marks are greater than 80

print(df[df["Marks"]>80])

# Q6 Print those student which have age less than 20 and marks greater than 80
print(df[(df["Marks"]>80) & (df["Age"]<20)])