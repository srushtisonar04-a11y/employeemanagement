
# Weekly Wages to Monthly Salary Conversion

name = input("Enter Employee Name: ")

weekly_wages = float(input("Enter Weekly Wages: "))

monthly_salary = (weekly_wages * 52) / 12

print("\n----- Salary Details -----")
print("Employee Name:", name)
print("Weekly Wages: Rs.", weekly_wages)
print("Monthly Salary: Rs.", round(monthly_salary, 2))
