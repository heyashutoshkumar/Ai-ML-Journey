import pandas as pd
"""
NaN : It represnt a numerical missing value.
None : It represnt any missing value inside the dataframe.

There are many data cleaning methods are there :
            1. sample.isnull() --> It is used to finding the empty column in the dataframe.
                               --> It returns a data frame of the same shape in whoch only boolean value are presnt the place which is empty is true rest all are false.
                               --> It can also be obtain by sample.isna().
            2. sample.isnull.sum() -->It is use to find the no of vacant position colm-wise.

            3. sample.dropna() --> It is used to remove all those rows in which the empty place is present.
                               --> It do not modify the original dataframe.
                               --> If want to modify The original dataframe then there are two ways : by using inplace=True / df=df.dropna()
                               --> df.dropna(inplace=True)
            4. sample["Clm_Name"].fillna(value) --> It is very important we provide the clm name in which we want the value and what value.
                                                --> cf=df.copy() --> cf["Marks"]=cf["Marks"],fillna(1)
            5. sample.duplicate() --> Return the true and false . Return false if the same row above that row do not present .
                                  --> If present the false.
            6. sample.drop_duplicates() --> It is used to remove the duplicate rows from the data frame  .
                                        --> cf=df.drop_duplicate() --> print(cf)
                                        --> by default , duplicate identify exact same rows , we can provide any comln name in the function for particular.
            7. sample.astype()  --> It is used to covert the data .
                                --> For eg we want to covert the age into integer than but if it has the null values than it will show error.
                                --> For that we can convert it into int64 , which can allow integer and null values as <NAN>
                                converted_df=df.copy() --> coverted_df[marks]=converted_df[marks].astype("Int64").

"""
data = {
    "Name": ["Ashutosh", "Ambar", "Rahul", "Priya", "Ambar"],
    "Age": [19, 20, None, 21, 20],
    "Marks": [85, None, 67, 78, None],
    "City": ["Delhi", "Noida", "Delhi", None, "Noida"]
}

df = pd.DataFrame(data)

# Q1 Count missing value in each column.
print(df.isnull().sum())
# Q2 Remove the missing row and print
converted_df=df.copy()
converted_df=df.dropna()
print(converted_df)

# Q3 Fill every marks colm with 50 when null is there 
updated=df.copy()
updated["Marks"]=updated["Marks"].fillna(50)

# Q4 Duplicate row 
duplicates=df.copy()
print(duplicates.duplicated())

# Remove the duplicate row and primnt
updated_row=df.drop_duplicates()
print(updated_row)
