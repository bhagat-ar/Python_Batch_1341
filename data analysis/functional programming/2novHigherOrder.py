# WAP to calculate profit
def cal_profit(mrp,cp):
    profit= mrp-cp
    return profit

profit= cal_profit(60000,40000)
print(profit)
print("*******************************************")

# WAP to create function check ----------> profit / loss
def cal_profit(mrp,cp):
    profit= mrp-cp

    if mrp > cp:
        print("the profit is :",profit)
    else:
        print("the loss is :",profit)

profit= cal_profit(60000,40000)
profit= cal_profit(20000,40000)
print("**********************************")

# Positional Arbitary Argument
def add(*arg):
    sum=0
    for num in arg:
        sum = sum +num
    return sum
print(add(12,34,45))
print(add(10,20,30,40))
print("***************************************")


def test_report(python, mysql):
    print(f''' 
       -: Test Marks Report :
    Python : {python}
    MySQL  : {mysql}

    ''')
test_report(python=70, mysql=89)
print("*******************************")


# keyword Arbitary Argument
def test_report(**kwargs):
    print("-: Test Marks Report :")
    print("Sub: marks")
    result=""
    for sub, marks in kwargs.items():

        result= result+ f'{sub}: {marks}\n'
    return result
print(test_report(python=70, mysql=89))

# create afuntion to cal mean of number by using positional arbitary

def cal_mean(*arg):
    sum= 0
    for num in arg:
        sum = sum+num
        average= sum / len(arg)
    return f"the average is :{average}"
print(cal_mean(10,20,30,40))
print("*****************************")

# create afuntion to cal percentage (of number of test marks) by using keyword arbitary
def cal_per(**kwargs):
    sum= 0
    total = 100
    for sub,marks in kwargs.items():
        result= result+ f'{sub}: {marks}\n'
        sum = sum+marks
        percentage= (sum/ len(kwargs)*total)* 100
    return result, percentage
print(test_report(python=70, mysql=89))   
print("**********************************")

# create a  function to cal discount in percentage?
def cal_dis(mrp,cp):
    discount = mrp-cp
    per= (discount/ mrp)*100
    return f"the discount percentage is :{per}"
print(cal_dis(90000, 40000))


    
