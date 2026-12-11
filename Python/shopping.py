# ============= Billing Counter ============= 

total_amount = 0.00

for items in range(5): #total limit is 5
    item_name=str(input("Enter the name of the item: "))
    item_price=float(input("Enter the price of the item: ")) 
    total_amount += item_price # total (0) + every loop adds price onto it

print(f"Your final billing amount is: $ {total_amount}")