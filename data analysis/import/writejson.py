import json
file= open("import/students_marks.json","w")
writer_obj= json.dump("Arti Bhagat",file)
print(writer_obj)

