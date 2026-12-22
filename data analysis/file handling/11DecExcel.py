from openpyxl import Workbook
import openpyxl

# wb = openpyxl.load_workbook("student_records.xlsx")

# # Select worksheet
# ws = wb["Students"]

# print("Excel Connected Successfully!")
wb= Workbook()
ws= wb.active
ws.title="student_records"
print(wb.active)
print(wb.sheetnames)

srecord= wb['student_records']
srecord.append(["Registr No","Student Name","Course Name"])
srecord.append([1021,"Jay","Data Analytics"])
wb.save("data.xlsx")
print("excel create successfully")