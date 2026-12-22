f = open("admission.txt","a")
data= f.write("Arti Bhagat - 3446\n")
print(data)

data= f.writelines("Anjali Pawar-213245\n")
data=f.writelines( "Rohan Pande-3456\n")
data= f.writelines("Pawan Palm-34567\n")
f.close()