'''open(file, mode)
'''
f = open("students_record.txt","r")
#read
'''read
   readline
   readlines
'''
# 1. using read(0)---> reads the first 3 characters
all_data= f.read(3)
print("using read():")
print(all_data)

f.seek(0)
# 2. using readline()-->reads one line at a time
student1= f.readline()
print(student1)

student2= f.readline()
print(student2)

student3= f.readline()
print(student3)


all= f.readlines(4)
print(all)

f.close()