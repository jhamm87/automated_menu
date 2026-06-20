#Automated Menu Order

print("Hello! Welcome to McDonalds!\n")
order_name = input("What will the name be for your order?\nName: ", )

#menu
print("\nMenu\n","1. Hamburger  $5.00\n 2. French Fries  $3.00\n 3. Soda $1.00")

#Logic for start of customer order
customer_order = []
first_item = input("What would you like to order? (Enter Item Number): ", )
if first_item == "1":
    customer_order.insert(0, "Hamburger")
elif first_item == "2":
    customer_order.insert(0, "French Fries")
elif first_item == "3":
    customer_order.insert(0, "Soda")
print("Your order (Enter Item Number): ", customer_order)
#Coninuing Order
continue_order = input("Would you like anything else? (Yes or No) ", ).upper()
while continue_order == "YES":
    next_item = input("What would you like to order anything else? (Enter Item Number): ", )
    if next_item == "1":
        customer_order.append("Hamburger")
    elif next_item == "2":
        customer_order.append("French Fries")
    elif next_item == "3":
        customer_order.append("Soda")
    print("Your Order: ", customer_order)
    continue_order = input("Would you like anything else? (Yes or No) ", ).upper()
    if continue_order != "YES":
        break
print(order_name, ", your order includes: ", customer_order)
print("Thank you! Have a nice day!")    
    
    

