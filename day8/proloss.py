#this program will calculate profit and loss of a product
sprice=float(input("Enter sale price of a product "))
cprice=float(input("Enter cost price of a product "))
profit=0
loss=0
if sprice > cprice :
    loss=sprice-cprice
else :
    profit=cprice-sprice    
if profit > 0 :
    print(f"The owner has got {profit} profit ")    
elif loss > 0  :
    print(f"The owner has got {loss} loss ")      
else :
    print(f"The owner has got no loss and no profit")