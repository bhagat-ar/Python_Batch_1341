import csv

file= open("import/write.csv","w")
writer_obj= csv.writer(file)
writer_obj.writerow(["Emp_id","Emp_Name","Department","Salary"])
writer_obj.writerow([1,"Nayan Pande", "HR",45000])

# write multiple rows at a time
writer_obj.writerows([[2,"Arti Bhagat","IT",56000],[3,"Ketan Bhagat","Sales",67000],[4,"Sahil Bhosale","Sales", 45000]])
print(writer_obj)
print("******************************")


# by using DictWriter
file= open("import/write.csv","w")
field_name= ["Emp_id","Emp_Name","Department","Salary"]
writer_obj= csv.DictWriter(file, field_name)

writer_obj.writeheader()

writer_obj.writerow({"Emp_id":1,"Emp_Name":"Nayan Pande", "Department":"HR","Salary":45000})

# write multiple rows at a time
writer_obj.writerow({"Emp_id":2,"Emp_Name":"Arti Bhagat","Department":"IT","Salary":56000}) 
writer_obj.writerow({"Emp_id":3,"Emp_Name":"Ketan Bhagat","Department":"Sales","Salary":67000})
writer_obj.writerow( {"Emp_id":4,"Emp_Name":"Sahil Bhosale","Department":"Sales", "Salary":45000})                     
print(writer_obj)
