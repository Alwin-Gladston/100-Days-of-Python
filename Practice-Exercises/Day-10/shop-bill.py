price1=int(input("Enter the price of product 1:"))
price2=int(input("Enter the price of product 2:"))
price3=int(input("Enter the price of product 3:"))
subtotal=price1+price2+price3
tax=subtotal*18/100
total=subtotal+tax
print("=====BILL=====\nProduct 1:",price1,"\nProduct 2:",price2,"\nProduct 3:",price3,"\n==============")
print("Subtotal:",subtotal,"\nTax Rate: 18%\nTax:",tax,"\nTotal:",total)