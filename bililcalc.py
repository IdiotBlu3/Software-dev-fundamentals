item=input("Enter the item name: ") #item name
price=float(input("Enter the item price: "))#price 
quantity=int(input("How many: "))#quantity

grossPrice=price+price*15/100 #calculating the price of a unit with gst added
netPrice=grossPrice*quantity #calculating the total price of the quanity with gst added. 

print(f"Item name: {item}\nQuantity:{quantity}\nTotal with GST added:{netPrice}") #printing the results.