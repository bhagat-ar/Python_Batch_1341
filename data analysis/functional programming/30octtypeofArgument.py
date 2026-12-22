def fullname(fn,mn,ln):
    fname= f"{fn} {mn} {ln}".title()
    print(fname)

# positional Argument
print("*******************positional Argument*****************")
fullname("arti","rajendra","  bhagat")
fullname("kriti","vijay","  kakade")
fullname("priti","rajendra"," yadav")

# keyword Argument
print("*******************Keyword Argument*****************")
fullname("arti","rajendra","  bhagat")
fullname(fn="nikita",mn="rajendra",ln="bhagat")
fullname(fn="vijay",mn="suresh",ln="yadav")

#mix Argument
print("*******************mix Argument*****************")
fullname("ketan",mn="rajendra",ln="bhagat")

#default
print("*******************defaultArgument*****************")
fullname("shivam","vijay","bhagat")
print("***************************************")


# Create a funtion to print account details
def account_detils(nm,acc,bal,bank="state bank of india"):
    
    bank= bank,
    Name= nm,
    Account_No= acc,
    Balance= bal,   
    print(bank)
account_detils("arti",132568, 3400000, "sbi")
account_detils("arti",132568,  "sbi")
account_detils("arti",132568, 3400000 )
print("***************************************")
# NOTE: RWWRITE THE CODE AGAIN
    
# 
python_fees=40000
def discount(dis):
    python_fees =1000
    print(python_fees)
    python_fees=  python_fees- python_fees*dis/100
    print(python_fees)

discount(12)
print("***************************************************")
# total summation of all variable
total=0
def sumNumbes(n1,n2):
    global total
    sum = n1+n2
    total += sum
    print(sum)
sumNumbes(10,20)
sumNumbes(30,40)    
sumNumbes(-10,60)    
print("*********************************************************")
# 
def total_obt_marks(t1,t2,t3):
    obt= t1+t2+t3
    return obt
obt= total_obt_marks(12,23,34)
percentage = obt/300* 100
print(percentage)

# WAP to display cuberoot
def cube(num):
    cu= num**3
    return cu
cu= cube(3)
print(cu)


