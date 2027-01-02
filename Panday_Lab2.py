from operator import index

import pandas as pd

df = pd.read_csv("students_messy.csv")

#print(df.to_string())

#df["name"]
#print(df.duplicated(["name"]).to_string()) # there is only one duplicate in row 123 shows True.
#df.iloc[df.duplicated(["name"])] # to get the index of the duplicate row.
#df.shape # there are 125 rows and 12 columns in the dataset.
#df.columns.to_series()
#df.columns.tolist() # to get the list of columns in the list format.
#df.info() # to get the infromation about the csv like rows, colums, dtypes and memory usage.
#df[["name", "grade", "section"]] # to get the statistical information about the dataset.

#clean_tutoring = df.replace({"tutoring": {"Y": "Yes", "N": "No"}})
#print(clean_tutoring.to_string()) # replace the Y and N values in to 

#clean_math = df["math"].fillna(40) # to fill the missing values in the math column with 40..
#print(clean_math.to_string())

#filter = df["math"].isnull() # to get the missing values in the math column.
#print(filter.to_string())
#print(df["math"].min()) # to get the minimum value in the math column.
#print(df["math"].max()) # to get the maximum value in the math column.
#print(df["grade"].value_counts())
#print(df.loc[df['grade'] == '9', ['name', 'math', 'science', 'english']]) #this is not working
#print(df.to_string(columns=["grade"])) # dtype shows int64
df.to