import math
pi= 3.14
def degree(radian):
    '''convert radian to degree '''
    Degree= radian * 180/pi
    return Degree
print(degree(1.3083333333333333))
print("***********************")

def radian(degree):
    '''convert degree to radian '''
    Radian = degree * pi/ 180
    return Radian
print(radian(75))
print("******************************")

# use any 5 function from math module
print(math.factorial(5))
print("******************************")

print(math.isqrt(25))
print("******************************")

print(math.sqrt(6))
print("******************************")

print(math.remainder(25, 50))
print("******************************")

print(math.log2(8))
print("******************************")

print(math.asin(0.25))
print("******************************")

print(math.exp(4))