import pandas as pd

#mydict = {"Name":["Ashok", "Manju", "Diya"], "Age":[44, 40, 12], "City": ["Chennai", "Mumbai", "London"]}
#df = pd.DataFrame(mydict)
#new_df = pd.DataFrame({"Name": ["Nehal", "Kuppammal"], "Age": [15, 70], "City": ["Vettuvankeni", "Nadukuppam"]}, index=[3, 4])

#print(df)
#print(new_df)
#df1 = pd.concat([df,new_df])
#print(df1)

df = pd.read_csv("employees_messy.csv")

# Agreegation function.
#print (df.sum(numeric_only=True))
#print(df.dtypes ["age"])
#print (df.columns == "age")
#print (df[["name", "age", "employee_id"]])
#print (df.sum[["age"]]) - wrong its not working
#df.max(numeric_only= "Ture")
#df.min(numeric_only="ture")
#print (df["age"] >= 30)
#print (df["age"].max())
#print df["age"].min()
#print (df[["salary_usd", "age"]].max())

# Group the data like using Departments.

#print (df.groupby("department")["experience_years"].max() <=30 )

# Cleaning the data

#clear_data = df.drop(columns=["remote", "join_date"])

#clear_data = df.pop("name")

#print (len(clear_data))

#clear_data = df.dropna (subset=["name", "age"] )

#clear_data = df.drop_duplicates(subset=["name", "age"])

#print (len(clear_data))

#print (clear_data.to_string)

#print (df["age"].dtype)

#output = df.fillna({"age": "34"})
#print(output[["name","age"]])
#correct_data = df.replace({"department": {"engineering": "ENGINEERING", "data": "DATA"}})
#print (correct_data.to_string)







