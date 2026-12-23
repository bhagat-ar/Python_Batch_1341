#WAP to cal Div and Mul of two numbers
n1= eval(input("Num1:"))
n2= eval(input("Num2:"))
try:
   Div= n1/n2
   print(f"The Div of {n1} and {n2} is {Div}")
except:
   print("we can't divide any number by 0")

mul= n1*n2
print(f' The Mul of{n1 }and{n2} is {mul}')
print("*******************************************")

# WAP to calculate percentage
try:
   obt_marks= float(input("Enter Obtained Marks :"))
   Total_marks= eval(input("Enter Total Marks :"))
   per = (obt_marks/ Total_marks)*100 
   print(f"Percentage: {per:0.2f}%")
except ZeroDivisionError:
   print("We can't divide any number by zero")
except ValueError:
   print("Please enter numeric value")
print("**********************************************")

age= int(input("Enter you age"))
if age<0 :
   raise ValueError("Invalid Age")
print("My age is ", age)
print("*************************************")

def div_num(n1,n2):
    try: 
      result= n1/n2
    except ZeroDivisionError:
       print("we can't divide by 0")
       n= float(input("enter number again:"))
       
       return div_num(n1,n)
    else:
       return result
print(div_num(30,0))
      