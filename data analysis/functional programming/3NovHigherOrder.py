# ticket booking

# global variable
available_seats= 100
price= 350

def booking(name, seats):
    global available_seats
    if seats <= available_seats:
        amount= seats*price
        available_seats = available_seats - seats
        return f'''
            Name: {name}
            No. of seats : {seats}
            Price per seats: {price}
            Total Amount :{amount}'''
    else:
        return "Seats are not available"

print(booking("Arti Bhagat", 5))
print(booking("Ketan Bhagat", 50))
print(booking("Vijay Yadav", 35))
print(available_seats)

# Higher Order Function:


# Lambda Function: 
# - single line function used to perform simple operations.
# syntax: lambda parameter : experssion
# it is nameless. anonymous funtion
#it return result automatically.
print("********************************")
print((lambda n1, n2 : n1+n2)(5,6))
print("********************************")

print((lambda num: num**2)(4))
print("*********************************")

# create a lambda function to cal area of rectangle
Area_of_Rectangle= lambda length, width: length*width
print("Area of Rectangle :", Area_of_Rectangle(12, 45))
print("*********************************")

# create a lambda function to simple interest
simple_interest= lambda amount, rate, time: (amount*rate*time)/100
print("Simple Interest : ",simple_interest(1000, 5,2))
print("*********************************")

# create a lambda function to cal profit in percentage
profit= lambda mrp, cp : ((mrp-cp)/cp) *100
print("Profit  :",profit( 20000, 10000),"%")
print("*********************************")

# create a function to cal sum, sub, mul and div of two numbers
calculate= lambda n1, n2: (n1+n2, n1-n2,n1*n2, n1/n2)
print(calculate(20, 30))
print("******************************************")

# without lambda function 
numbers= [10,20,30,40,50,60,70,80,90,100]
def gt(num):
    if num >= 50:
        return True
    else:
        return False
print(filter(gt, numbers))             #<filter object at 0x000001D0E4786F50>
print(list(filter(gt, numbers))) 
print("**********************************")

numbers= [10,20,93,30,40,50,87,60,70,80,90,100, 33, 45, 65]
print(list(filter(lambda num: num % 2==0, numbers)))
print("**********************************")

numbers= [-1,2,-3,-4,5,-6,7,-8]
print(list(filter(lambda num: num > 0, numbers )))
print(list(filter(lambda num: num < 0, numbers )))
print("**************************************")

students= ["vijay","arun","vikas","varun",""]
