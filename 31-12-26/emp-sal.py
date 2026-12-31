# emp_names = ["Arun", "Priya", "Rahul", "Sneha"]
# salary = [25000, 45000, 30000, 50000]

emp_names = ["Kiran", "Meena", "John", "Divya", "Sam"]
salary = [60000, 85000, 75000, 90000, 50000]
result = salary[0]
j = 0
for i in range(1,len(salary)):
    if salary[i] > result:
        result = salary[i]
        j = i
print(emp_names[j])