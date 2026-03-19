import pandas as pd

data = {
    "name":["sumay", "dean", "john", "roman", "kane","undertaker","usos","randy"],
    "age":[20,30,40,50,60,70,80,90],
    "salary":[60000,20000,30000,80000,10000,40000,90000,80000],
    "city":["cpur", "npur", "pune", "mumbai", "goa", "delhi", "usa", "uk"]
}
df = pd.DataFrame(data)

# print("sample dataframe")
# print(df) 
# print(df.info()) #information of the data
# print(df.describe()) #describtive statistic
 
# print("shape", df.shape) #output: (rows, columns)
# print("column name", df.columns) #column name
  
# print(df['name']) #single column return series
# print(df[["name","city"]]) #return multiple column

# print(df[df["salary"] > 50000]) #return rows using condition 
# print(df[(df["age"]>30) & (df["salary"]>50000)]) #return rows using with multiple AND conditions

# ---------- x ---------- advanced pandas ---------- x ----------
# df["bonus"] = df["salary"] * 0.1 #inserting column at last
# df.insert(0, "id", [1,2,3,4,5,6,7,8] ) #inserting column at any index (0 indexing)  (index of column, "name of the column", []element to add)

# df.loc[5, "salary"] = 55000 #update single element of the table (index of element, name of the column)
# df["salary"] = df["salary"] * 1.05 #update all element of the column at once

# df.drop(columns=["city", 'salary'], inplace=True) #remove single or multiple column from the table

data1 = {
    "name":["john", "dean", "roman", "undertaker", "kane","steve","khali","randy"],
    "age":[20,30,None,50,60,70,80,90],
    "salary":[10000,20000,None,40000,50000,60000,70000,80000],
    "city":["cpur", "npur", None, "mumbai", "goa", "delhi", "usa", "uk"]
}
df1 = pd.DataFrame(data1)
# print(df1.isnull()) #return true where value is null and false where value is not null
# print(df1.isnull().sum()) #return the sum of null values in each column
# df1.dropna(inplace=True) #remove rows with null values, axis=1 means column and axis=0 means rows

# df1.fillna(value=0, inplace=True) #fill null values with 0
# df1['age'].fillna(df['age'].mean(), inplace=True) #fill null values with mean of the age column
# df1['salary'].fillna(df['salary'].mean(), inplace=True) #fill null values with mean of the salary column
# df1.interpolate(method="linear", axis=0, inplace=True) #fill null values with linear interpolation mean it will fill the null value with estinated value(linear, polymonial, time)

# df.sort_values(by="salary", ascending=True, inplace=True) #it will return the sorted dataframe based on the salary column in ascending order (ascending=True means ascending order and ascending=False means descending order)

# print("mean",df["salary"].mean()) #return the mean of the salary column
# print("median",df["salary"].median()) #return the median of the salary column
# print("mode",df["salary"].mode()) #return the mode of the salary column
# print("standard deviation",df["salary"].std()) #return the standard deviation of the salary column
# print("variance",df["salary"].var()) #return the variance of the salary column
# print("minimum",df["salary"].min()) #return the minimum of the salary column
# print("maximum",df["salary"].max()) #return the maximum of the salary column
# print("sum",df["salary"].sum()) #return the sum of the salary column
# print("count",df["salary"].count()) #return the count of the salary column
# print("descriptive statistics",df["salary"].describe()) #return the descriptive statistics of the salary column
# print("information",df["salary"].info()) #return the information of the salary column
# print("shape",df["salary"].shape) #return the shape of the salary column
# print("index",df["salary"].index) #return the index of the salary column
# print("values",df["salary"].values) #return the values of the salary column
# print("data type",df["salary"].dtype) #return the data type of the salary column
# print("unique values",df["salary"].unique()) #return the unique values of the salary column
# print("number of unique values",df["salary"].nunique()) #return the number of unique values of the salary column

# print(df.groupby("age")["salary"].sum()) #it will return total sum of salary of same ages

df_order=pd.DataFrame({
    "customer_id":[1,2,3],
    "order_amount":[123,456,789]
})

df_customer=pd.DataFrame({
    "customer_id":[1,2,4],
    "name":["sum", "sam", "sim"]
})

# df_merger = pd.merge(df_customer, df_order, on="customer_id", how="right") 
#"inner" returns only rows that have matching values in both tables
#"outer" returns all the records from both tables, including matching and non matching records

print(df_merger)
