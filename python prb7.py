'''Given list of items purchased in a file display the following: No of items puurchased,
No of free items, Amount to pay, Discount given, Final amount paid.'''

with open("items.txt","w") as f:
    print("enter item name and price")
    print("type'stop' to finish\n")
    while True:
        line=input("enter item & price:")
        if line.lower()=="stop":
            break
        f.write(line+"\n")

filename="items.txt"
items={}
with open(filename,"r") as file:
    for line in file:
        data=line.strip().split(",")
        item_name=data[0].strip()
        price=int(data[1].strip())
        items[item_name]=price 
num_items=len(items)
free_items=sum(1 for price in items.values() if price==0)
amount_to_pay=sum(price for price in items.values()if price !=0)

if amount_to_pay>500:
    discount=amount_to_pay*0.10
else:
    discount=int(input("discount:"))

final_amount=amount_to_pay-discount
print("purchase summary")
print("number of items purchased:",num_items)
print("number of free items purchased:",free_items)
print("amount before discount:₹",amount_to_pay)
print("discount given:₹",discount)
print("final amount to be paid:",final_amount)