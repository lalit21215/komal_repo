#this program will calculate discount of product
mrp=float(input("Enter mrp of book:"))
dis=0
net=0
if mrp>=500 :
    dis=mrp*10/100
    net=mrp-dis
else :
    dis=mrp*5/100
    net=mrp-dis
print(f"mrp={mrp},dis{dis},net={net}")    