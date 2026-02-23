inventory = [
    {"item_id": 1, "name": "Espresso", "unit_price": 2.50, "stock": 40},
    {"item_id": 2, "name": "Latte", "unit_price": 4.25, "stock": 25},
    {"item_id": 3, "name": "Cold Brew", "unit_price": 3.75, "stock": 30},
    {"item_id": 4, "name": "Mocha", "unit_price": 4.50, "stock": 20},
    {"item_id": 5, "name": "Blueberry Muffin", "unit_price": 2.95, "stock": 18},
]

orders = [
    {"order_id": "Order_101", "item_id": 2, "quantity": 2, "status": "Placed", "total": 8.50},
    {"order_id": "Order_102", "item_id": 3, "quantity": 1, "status": "Placed", "total": 3.75}
]

## Query 0: View all items in the inventory with stock less than 20.

# Input:
threshold = 5

# Process:
low_stock_items = []
for item in inventory:
    if item["stock"] < threshold:
        low_stock_items.append(item)

# Output:
if len(low_stock_items) > 0:
    print("Low stock items found:")
    for item in low_stock_items:
        print(f"- {item['name']}: {item['stock']}")
else:
    print("No low stock items")

## Query 1 (Create): Placing a new order for an item and quantity

# Input:
item_id = int(input("\nEnter the Item ID to order: "))
quantity = int(input("Enter the quantity: "))

# Process: Validate and create order
selected_item = None

for item in inventory:
    if item["item_id"] == item_id:
       selected_item = item
       break

if selected_item is not None and quantity > 0:
    selected_item["stock"] -= quantity
    total_price = quantity * selected_item["unit_price"]

    new_order_id = f"Order_{100 + len(orders) + 1}"

    new_order = {
        "order_id":new_order_id,
        "item_id":item_id,
        "quantity":quantity,
        "status":"Placed",
        "total":total_price,
    }
    orders.append(new_order)

# Output:
    print("Order created successfully: {}".format(new_order_id))
    print("Remaining stock for {}: {}".format(selected_item['name'], selected_item['stock']))
else:
    print("Error: Item not found or Insufficient stock.")


## Query 2 (Read): View all orders placed for a particular item.

# Input:
search_item_name = input("Enter the item name to search (e.g. 'Latte'): ").strip()

# Process: Find orders for item by name
matching_item_id = None
for item in inventory:
    if item["name"].lower() == search_item_name.lower():
        matching_item_id = item['item_id']
        break

matching_orders = []
for order in orders:
    if order["item_id"] == matching_item_id:
        matching_orders.append(order)

# Output:
print("Orders Found!")
if matching_orders:
    for order in matching_orders:
        print(order)
else:
    print("No orders found for that item.")

## Query 3 (Analysis): Total number of orders placed for "Cold Brew".

# Input:
cold_brew_id = None
for item in inventory:
    if item['name'] == 'Cold Brew':
        cold_brew_id = item['item_id']
        break

# Process: Count orders
cold_brew_orders_count = 0
for order in orders:
    if order['item_id'] == cold_brew_id and order['status'] == "Placed":
        cold_brew_orders_count += 1

# Output:
print("Placed orders for cold brew: {}".format(cold_brew_orders_count))

## Query 4 (Update): Update item stock quantity by item id.

# Input:
updated_item_id = int(input("Enter Item ID to update: "))
new_stock = int(input("Enter new stock quantity: "))

# Process: Validate and update stock by item id
updated_item = False

for item in inventory:
    if item["item_id"] == updated_item_id:
        previous_stock = item["stock"]
        item["stock"] = new_stock
        updated_item = True
        updated_item_name = item['name']
        break

# Output:
if updated_item:
    print("Stock updated successfully: {}. New Stock: {}".format(updated_item_name, new_stock))
else:
    print("Item ID not found")

## Query 5 (Delete): Cancel an order and restore stock.

# Input:
cancel_order_id = input("Enter Order ID to cancel: ").strip()

# Process: [Name process here, e.g. "Cancel order"]
order_found = None

for order in orders:
    if order["order_id"] == cancel_order_id:
        order_found = order
        break

if order_found is None:
    print("Order {} not found.".format(cancel_order_id))
elif order_found['status'] == "Cancelled":
    print("Order {} is already cancelled")
else:
    order_found['status'] = "Cancelled"

    for item in inventory:
        if item["item_id"] == order_found["item_id"]:
            item["stock"] += order_found["quantity"]
            restored_item_name = item["name"]
            break

# Output:
    print(f"\nOrder {cancel_order_id} cancelled successfully.")
    print(f"Stock restored for {restored_item_name}.")