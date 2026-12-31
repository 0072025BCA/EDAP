import  numpy as np
salary = np.array([25000,30000,40000,45000])
avarage_salary = np.mean(salary)
print("Average salary:", avarage_salary)
highest_salary = np.max(salary)
print("Highest salary:", highest_salary)
lowest_salary = np.min(salary)
print("Lowest salary:", lowest_salary)
print("salary increased by 10%:", salary * 1.10)