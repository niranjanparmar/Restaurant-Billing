from menu import display_menu, restaurant_menu 
from billing import calculate_bill, display_bill

def main():
    """Restaurant billing system - Simplified without Quantity"""

    print("\n" + "=" * 60)
    print("            WELCOME TO RESTAURANT BILLING SYSTEM")
    
    # Display the menu
    display_menu()
    
    # Get menu data
    menu = restaurant_menu()
    
    # Take order from user
    order_items = []
    print("\n" + "-" * 60)
    print("                    ORDER YOUR FOOD")
    print("-" * 60)
    
    while True:
        print("\nEnter item name (type 'done' to finish):")
        item_name = input("Please enter an item name: ").strip()
        
        if item_name.lower() == 'done':
            break
        
        # Check item exists and get its price
        item_price = None
        for category, items in menu.items():
            if item_name in items:
                item_price = items[item_name]
                break
        
        if item_price is None:
            print(f"'{item_name}' not found! Please check the spelling.")
            continue

        #Ask for Quantity
        try:
            qty_input = input(f"How many {item_name}s would you like? ").strip()
            quantity = int(qty_input)
            if quantity <= 0:
                print("Quantity must be at least 1.")
                continue
        except ValueError:
            print("Invalid input. Please enter a number for quantity.")
            continue
        
        # Add item and quantity to list
        order_items.append((item_name, quantity))
        print(f"✓ Added {quantity} x {item_name}")

    # Calculate and display bill
    if order_items:
        itemized_bill, total = calculate_bill(order_items, menu)
        display_bill(itemized_bill, total)
        print("\nThanks for Dining!")
        print("\n" + "-" * 60)

    else:
        print("\nNo items were ordered.")

main()