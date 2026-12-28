item_name = "Laptop"
price = 45000.50
quantity = 2
discount = 10.0

total = price * quantity
final_amount = total - (total * discount / 100)

print("===== SHOPPING BILL =====")
print("Item Name:", item_name)
print("Price:", price)
print("Quantity:", quantity)
print("Total Amount:", total)
print("Discount:", discount, "%")
print("Final Amount:", final_amount)

print("Item Type:", type(item_name))
print("Price Type:", type(price))
print("Quantity Type:", type(quantity))