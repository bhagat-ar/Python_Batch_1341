total_marks=0
s_count=0

file = open("file handling/test1.txt","r")

for line in file:
    if line.strip():
        parts= line.split("-")
        marks= int(parts[1].strip())

        total_marks+= marks
        s_count+= 1

if s_count > 0:
    average= total_marks/ s_count
    
    print(f"Total Students :{s_count}")
    print(f"Total Marks: {total_marks}")
    print(f"Average Marks: {average}")
else:
    print("The file is empty.")
file.close()
print("************************************************************")

# find fail student from file tes1.txt 
mark_file= open("file handling/test1.txt","r")
for details in mark_file:
    if details.strip():
        parts= details.split("-")
        marks= int(parts[1].strip())# tyep casting str into int
        name= parts[0]

    if marks < 40:
       print(f"{name} :fail")
   
mark_file.close()
print("********************************")

# passed student data
pass_file= open("file handling/test1.txt","r")
new_file= open("file handling/ pass_student.txt", "w")
for data in pass_file:
    if data.strip():
        parts= data.split("-")
        marks= int(parts[1].strip())# tyep casting str into int
        name= parts[0]

    if marks >= 40:
       new_file.write(name +"-"+ str(marks)+ "\n")
new_file.close()
pass_file.close()
print("file is successfully completed!!!")