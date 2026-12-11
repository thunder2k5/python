item_name = []
item_price = []

for i in range(5): #maximum items is 5, this list creates the shopping list's details only - such as the two lists with just name and price
    name= input("Enter the name of the item: ")
    price= int(input("Enter the item's price: "))

    item_name.append(name) #adds new item names after 0th item (last)
    item_price.append(price) #adds new item prices after 0th item (last)
total = 0 # initial 0 rupees total amount on which Manually entered prices are supposed to be added
 
for j in range(5): #runs till range of 5 only and this is to print the output and this is where the operation happen
    print("Price of", item_name[j],"is", item_price[j])
    #order of operation is 

    #prints "price of"  item_name[j] = list of item name from Index 0 from original ist and same for item price

    #"Price of" > Item_Name for J in range 5 (so 0th item to last item) > "is" (placeholder), Item_Price for J in range 5 (J here is simply used to run the loop until range 5 is reached a.k.a "Run as long as J stays in range 5 so 5 items just like first for loop")

    total += item_price[j] #adds the price of all item_prices in range 5 on top of original 0 rs total amount until range 5

print(total)

#if you use a loop first and try to print more items than its range, error will occur