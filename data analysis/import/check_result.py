def cal_percentage(obt, total):
    percentage= obt/total*100
    return percentage

def check_result(marks):
    if marks > 35:
        return "Pass"
    else:
        return "Fail"

def grade(marks):
    if marks >= 80:
        return "A"
    elif marks >= 60:
        return "B"
    else:
        return "C"
