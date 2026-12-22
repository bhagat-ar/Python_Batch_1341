#student=[]
#for i in range(10):
##    student.append(name)
#print(student)
#print("********************************")

students=[]
add="yes"
while add=="yes":
    name= input("enter name:")
    students.append(name)
    add= input("do you want to add:")
print(students)
print("**********************************************")


import csv
file= open("import/student_marks.csv","w")
field_name=["Roll","Test1","Test2","Test3"]
writer_obj= csv.DictWriter(file, field_name)
writer_obj.writeheader()
add="yes"
while add=="yes":
    roll= input("Enter roll no :")
    test1= input("enter test1 marks:")
    test2= input("enter test2 marks:")
    test3= input("enter test3 marks:")
    writer_obj.writerow({"Roll":roll,"Test1":test1,"Test2":test2,"Test3":test3})
    add= input("do you want to add:")
    if add=="n":
        break
print(writer_obj)