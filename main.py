import pandas as pd

data = {
    "Id": [1, 2, 3],
    "Name": ["Pankaj", "Meghna", "David"],
    "Role": ["CEO", "Manager", "Developer"],
    "Salary": [100, 200, 150]
}

df = pd.DataFrame(data)

print("Employee Table:")
print(df)

high_salary = df[df["Salary"] > 150]
print("\nEmployees with Salary > 150:")
print(high_salary)

avg_salary = df["Salary"].mean()
print("\nAverage Salary:", avg_salary)

sorted_df = df.sort_values(by="Salary", ascending=False)
print("\nEmployees sorted by Salary (Descending):")
print(sorted_df)

df["Bonus"] = df["Salary"] * 0.10
print("\nDataFrame with Bonus column:")
print(df)