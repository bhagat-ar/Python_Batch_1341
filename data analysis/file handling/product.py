file= open("products_mrp.txt","r")
sp_file= open("products_sp.txt","a")
all_products= file.readlines()
for product in all_products:
    product= product.strip("\n")
    list1= product.split("-")
    pname= list1[0]
    mrp= int(list1[1])
    sp= mrp- mrp * 12/100