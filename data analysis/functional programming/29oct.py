# create a function to calculate a area of rectangle
def cal_area(length,width):
    area= length*width
    print(area)
cal_area(100,50)
print("*************************************")

# create a function to calculate percentage
def cal_percentage(obt, total):# input parameter
    per= (obt/ total)* 100
    print(per) 
cal_percentage(24, 50)
cal_percentage(45, 50)# argument

# create a function to count total number of alphabet in given word
def count_character(word):
    count= 0
    for char in word:
        if char.isalpha():
            count+=1
    print(count)
count_character("ananya")
print("*****************************")

# create a function to count total number of spaces in given sentence
def count_space(sentence):
    count=0
    for ch in sentence:
        # if ch==""
        if ch.isspace():
            count+=1
    print(count)
count_space("python is programming language")
print("***********************************************")

# create a function to count total number of words in given sentence
def count_word(sentence):
    count=0
    all_words= sentence.split()
    for ch in all_words:   
        count+=1
    print(count) 
count_word("python is programming language")
print("***********************************************")

# create a fnction repeating of word in sentence
def count_word(sentence,word):
    count=0
    all_words= sentence.split()
    for ch in all_words:   
        
        if ch== word:
            count= count +1

    print(f"{word} is appearing: {count}") 
count_word("python is programming language python is simple language ","python")
count_word("python is programming language python is simple language ","language")

print("***********************************************")