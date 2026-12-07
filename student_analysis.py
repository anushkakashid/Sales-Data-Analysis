import pandas as pd 
import numpy as np 
#student information 
data = {
    "Name":["Aarya","Poonam","Sachin","Swara","Shorya"],
    "Python":[90,66,76,45,92],
    "Statistics":[80,65,90,59,70],
    "SQL":[72,80,87,67,45]

}

#create data frame
df=pd.DataFrame(data)

#Display student data
print("Student Marks Data")
print(df)



# CALCULATED TOTAL AND AVERAGE MARKS

# first calculate total marks  
df["Total"] = df["Python"] + df["Statistics"] + df["SQL"]
# second calculate average marks
df["Average"] = df[["Python","Statistics","SQL"]].mean(axis=1)
# display updated data
print("\nStudent Performance Analysis")
print(df)


# HIGHEST AND LOWEST MARKS 

# highest marks 
highest = df.loc[df["Total"].idxmax()]
# lowest marks 
lowest = df.loc[df["Total"].idxmin()]

print("\nhighest marks of student")
print(highest["Name"])
print("Total Marks:",highest["Total"])

print(lowest["Name"])
print("Total Marks:",lowest["Total"])


# PASS AND FAIL ANALYSIS

# check pass or fail
df["Result"] = np.where(df["Average"] >= 40,"Pass","Fail")
print("\nstudent Pass/Fail Result")
print(df[["Name","Average","Result"]])


# COUNT PASSED AND FAILED 

# count passed student 
passed = (df["Result"] == "Pass").sum()
# count failed student
failed = (df["Result"] == "Fail").sum()

print("\nClass Performance")
print("Total Students:",len(df))
print("Passed Students:",passed)
print("Failed Students:",failed)


import matplotlib.pyplot as plt

plt.bar(df["Name"],df["Total"])
plt.title("Student Total Marks ")
plt.xlabel("Student Name")
plt.ylabel("Total Marks")
plt.show()C