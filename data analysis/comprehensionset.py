'''
Comprehension Set Syntax:

new_set= {exp for i in var}
new_set= {exp for i in var if condition}
new_set= {exp if condition else condition  for i in var}


'''

emp_salary={"harish jadhav":20000, "vijay patil":40000, "arun kumar":90000, "viraj mirge":65000,"tushar bhosale":30000}
emp= {name.upper() if sal>= 50000 else name.lower() for name,sal in emp_salary.items() }
print(emp)
print("*************************************************")

numbers= {1,2,3,4,5,6,7,8,9,10}
square= { num if num %2==0 else num **3 for num in numbers}
print(square)
print("*************************************************")

vowels= {"a","E","I","o","U"}
l= {ch.upper() if ch== ch.lower() else ch for ch in vowels} 
print(l)
print("*************************************************")

obt_marks={"harish jadhav":200, "vijay patil":400, "arun kumar":250, "viraj mirge":500,"tushar bhosale":300}
percentage={(obt/500)*100 for obt in obt_marks.values()}
print("percentage of student:",percentage)
print("*************************************************")

topper_student= {name for name,obt in obt_marks.items() if ((obt/500)*100) >50 }
print("Topper student:",topper_student)
print("*************************************************")

result= {f"{name}-p" if ((obt/500)*100) > 40 else f"{name}-f" for name,obt in obt_marks.items() }
print(result)
print("*************************************************")
