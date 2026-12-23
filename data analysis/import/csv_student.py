import csv
file= open("import/students_fee_record.csv","r")
reader_obj= csv.reader(file)
for data in reader_obj:
    #print(data)
    course= data[2]
    if course =="Web Development":
        print(data)
print("*******************************")

    # the student who paid all fees print that record
import csv
file1= open("import/students_fee_record.csv","r")
reader_obj= csv.reader(file1)
all_data= list(reader_obj)
for data in all_data[1:]:
    if int(data[-1])== 0:
        print(data)
print("*******************************************************")

# data science ts whose remaining fees is 25000
import csv
file1= open("import/students_fee_record.csv","r")
reader_obj= csv.reader(file1)
all_data= list(reader_obj)

for data in all_data[1:]:
    name= data[1]
    rfees= data[-1]
    course= data[2]
    if course== "Data Science" and int(data[-1]) >=20000:
        print(data)
print("****************************************************")
# all spaid fees 
import csv
file= open("import/students_fee_record.csv","r")
reader_obj= csv.reader(file)

for data in list(reader_obj)[1:]:
    total_revenue= 0
    paidfee= int(data[4])
    total_revenue+=(paidfee)

print( total_revenue)
print("*********************************************************")

# use dictreader to display the elemnt
file= open("import/students_fee_record.csv","r")
reader_obj= csv.DictReader(file)
for data in reader_obj:
    print(data["studentname"])
print("*******************************************")

#ount total admission of all course
file= open("import/students_fee_record.csv","r")
reader_obj= csv.DictReader(file)
for data in reader_obj:
    d_count=0
    a_count=0
    w_count=0
    if data["course"]=="Data Science" and d_count >1:
        d_count+=1
    elif  data["course"]=="Data Analytics":
        a_count+=1
    else:
        w_count+=1
  
print("Data Science", d_count)
print("web development", w_count)
print("Data Analytics", a_count)
