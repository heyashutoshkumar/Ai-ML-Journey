import pandas as pd 
"""
PANDAS : --> It is the python library used to manipulate , organize , clean and label the data efficiently.
         --> It plays an important role in training model and providing the labeled and organize dataset.
         
Pandas help in provding two type type of data structure :
                --> Series : 	One-dimensional labeled data
                --> DataFrame:  Two-dimensionla labeled data.

Series : It help in providing the column of 1-d labeled column.
         for ex : marks=dp.Series([10,20,20,30])
                  print(marks)
                  0    85
                  1    92
                  2    76
                  3    88
                  dtype: int64
                  print(marks[0])
                  85
        Pandas by default assign the index starting with 0  we don't assign the index.

DataFrame : A DataFrame is a two-dimensional tabular data structure with labeled rows and columns..
            We provide the input as the dictionary .
            Key will act as a column name .
            value under the which will be list will be the value under the particular colm name.
            It is important that the all list should have equal no of elements.

            For eg:
                    data=pd.DataFrame({
                        "Name" : ["Ashutosh","Ambar"]
                        "Marks": [70,100]
                    })
                    print(data)

                        Name    Marks
                    0   Ashutosh 70
                    1   Ambar    100
"""
# Q: Create a temperature series , and add temperature [28, 32, 30, 35, 27]
temperature=pd.Series([28,32,30,35,27])
print(temperature)
# Q: Print the third temperature value.
print("3rd value of Temperature :",temperature[2])

#Q: Create a data frame containing Product:
#Product : Pen, Book, Bag, Bottle
#Price: 10, 50, 400, 150
#Stock: 100, 40, 15, 25

data = {
    "Product":["Pen","Book" ,"Bag","Bottle"],
    "Price":[10,50,400,150],
    "Stock":[100,40,15,25]
}
shop = pd.DataFrame(data)
print(shop)
                
                