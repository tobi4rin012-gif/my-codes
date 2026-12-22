import pandas as pd
pf = pd.read_csv("pandas.eg.csv")

print("Student Data:")
print(pf)

pf["Total Marks"] = pf[["Math", "Science", "English"]].sum(axis=1)
pf["average"] = pf["Total Marks"]/3

pf["Maximum Marks"] = pf[["Math", "Science", "English"]].max(axis=1)
pf["Minimum Marks"] = pf[["Math", "Science", "English"]].min(axis=1)

print("\nUpdated Student Data with Total, Average, Maximum and Minimum Marks:")
print(pf)