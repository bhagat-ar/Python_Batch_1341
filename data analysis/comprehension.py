salary=[10000,20000,30000,40000,50000]
new_salary=[]
for sal in salary:
    inc= sal+sal* 10/100
    new_salary.append(inc)
print("updated salary:", new_salary)
print("*************************************************")

# BY USING COMPREHENSION LIST METHOD
'''
Syntax: 
      new_list= [Expression For Var in iterable]
      new_list= [Expression For Var in iterable If  Codition]
      new_list= [Expression  else condition For Var in iterable ]


'''
# 
salary= [10000,20000,30000,40000,50000]
new_salary= [sal+ sal*10/100 for sal in salary]
print("new_salary:", new_salary)
print("*************************************************")

# Syntax: new_list= [Expression For Var in iterable If  Codition]
mrp= [2000,5000,34000,360,7894,12000]
sp=[ price- price* 15/100 for price in mrp]
print("selling Price :", sp)
print("*************************************************")

# WITHOUT COMPREHENSION
marks= [34,89,67,32,90,51,35,37,21,75]
fail_marks=[]
for mk in marks:
    if mk <=40:
        mk+= 2
        fail_marks.append(mk)
print(fail_marks)
print("*************************************************")

# WITH COMPREHENSION
# Syntax: new_list= [Expression For Var in iterable If  Codition]
marks= [34,89,67,32,90,51,35,37,21,75]
fail_marks= [ mk+2 for mk in marks if mk<=40]
print(fail_marks)
print("*************************************************")

emp_salary={"harish jadhav":20000, "vijay patil":40000, "arun kumar":90000, "viraj mirge":65000,"tushar bhosale":30000}
emp= [name for name,sal in emp_salary.items() if sal<50000]
print(emp)
print("*************************************************")

#wap to print list of square of even numbers and cube of odd numbers
numbers=[1,2,3,4,5,6,7,8,9,10]
l= [num**2 if num%2==0 else num**3 for num in numbers]
print("new list:", l)
print("*************************************************")

emp_salary={"harish jadhav":20000, "vijay patil":40000, "arun kumar":90000, "viraj mirge":65000,"tushar bhosale":30000}
emp= [name.upper() if sal>= 50000 else name.lower() for name,sal in emp_salary.items() ]
print(emp)