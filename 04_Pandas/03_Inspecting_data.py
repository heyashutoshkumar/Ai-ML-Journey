import pandas as pd 
"""
We can create a data sample and we can inspect the data and know about the dataFrame.

                1. sample.head() : --> By defualt , It return the all the top rows.
                                   --> If we give the value inside the function then it will return that number of rows from starting.
                
                2. sample.tail() : --> It will return the last rows.
                                   --> If number is provided then , that number of last number of rows are printed.
                3. sample.shape  : --> It help to return the shape of the dataframe.
                                   --> It is a attribute not a function.
                                   --> If we want only the no. of rows / columns then we need to do:
                                                    1. sample.shape[0] --> Gives No of the row.
                                                    2. sample.shape[1] --> Gives No of the column.
                4. sample.columns: --> It helps in providing the  The information about the name and the dtype of the each column head.
                                   --> Eg : Index(['Name', 'Age', 'Marks', 'City'], dtype='object') contains the  list of  the column head names and dtype,

                5. sample.columns.tolist() : --> It returns the list of the column name .
                
                6. sample.dtypes   : --> It help in knowing the dtype of the each column name.
                                    --> Object storing the string are objects whereas for int dtype is int64/int32.
                                    eg: Name     object
                                        Roll     int64
                                        city     object
                7. sample.info()  : --> It provide the complete dataframe overview.
                                    --> It provide the no. of colm , no of rows, no. of empty field ,dtype , no. of entries (means no. of rows).
                                    --> We can find the no of null values as we have no of entries and we also have non- values . So , null = total - non null
                    
                8. sample.describe(): --> It provide the statical summary of the data frame.
                                      --> It provide the mean , standar deviation , variance , min , max , 25% ,50 % ,75%,etc.
                                          Age      Marks
                                count   5.000000   5.000000
                                mean   20.200000  83.400000
                                std     1.303840  11.304866
                                min    19.000000  67.000000
                                25%    19.000000  78.000000
                                50%    20.000000  85.000000
                                75%    21.000000  92.000000
                                max    22.000000  95.000000
"""
data={
    "Name" : ["Ashutosh","Ambar","Ram"],
    "Roll" : [19,18,1000],
    "City" : ["Bareilly","Bareilly","Ayodhya"]
}
df=pd.DataFrame(data)
print(df.head(2))
print(df.shape[1])
print(df.describe())