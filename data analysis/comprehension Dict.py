'''
Comprehension Dictionary Syntax:

1)new_Dict= {k:v for var in iterable}
2)new_set= {k:v for i in var if condition}
3)new_set= {k:v1 if condition else v2  for i in var}


'''
emp_salary={"harish jadhav":20000, "vijay patil":40000, "arun kumar":90000, "viraj mirge":65000,"tushar bhosale":30000}
print("old salry:",emp_salary)
print("***********************************************")
new_salary={name: sal+sal*20/100 for name,sal in emp_salary.items()}
print("New salary: ", new_salary)
print("***********************************************")

salary= {name:sal for name,sal in emp_salary.items() if sal>50000}
print(salary)
print("***********************************************")

salary1= {name:sal+sal*20/100 if sal>50000 else sal+sal*10/100  for name,sal in emp_salary.items() }
print(salary1)