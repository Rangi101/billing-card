# Simple Billing Card Program

print("===== BILLING CARD =====")

# Get customer name
customer_name = input("Enter customer name: ")

# Get number of items
num_items = int(input("Enter number of items: "))

total = 0

# Loop through items
for i in range(num_items):
    print(f"\nItem {i+1}")
    item_name = input("Enter item name: ")
    price = float(input("Enter price: "))
    quantity = int(input("Enter quantity: "))
    
    item_total = price * quantity
    total += item_total

    print(f"{item_name} total = {item_total}")

# Display final bill
print("\n===== FINAL BILL =====")
print("Customer:", customer_name)
print("Total Amount:", total)

# Optional discount
if total > 1000:
    discount = total * 0.1
    final_amount = total - discount
    print("Discount (10%):", discount)
    print("Amount to Pay:", final_amount)
else:
    print("No discount applied")