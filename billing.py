def calculate_bill(order_items, menu):

    """Calculates the total bill and returns itemized bill"""

    total = 0
    itemized_bill = []
    
    for item_name, quantity in order_items:
        item_found = False
        for category, items in menu.items():
            if item_name in items:
                price = items[item_name]
                item_total = price * quantity
                total += item_total
                itemized_bill.append({
                    'item': item_name,
                    'quantity': quantity,
                    'price': price,
                    'total': item_total
                })
                item_found = True
                break
        
        if not item_found:
            print(f"Item '{item_name}' not found in menu!")
    
    return itemized_bill, total


def display_bill(itemized_bill, total):

    """Displays the bill"""

    print("\n" + "=" * 60)
    print(" " * 25 + "BILL")
    print("=" * 60)
    print(f"\n{'Item':40} {'Qty':5} {'Price':8} {'Total':8}")
    print("-" * 60)
    
    for item in itemized_bill:
        print(f"{item['item']:40} {item['quantity']:5} {item['price']:7}$ {item['total']:7}$")
    
    print("-" * 60)
    print(f"{'TOTAL AMOUNT:':55} {total:7}$")
    print("=" * 60)