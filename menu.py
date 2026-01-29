#Reastuarant Menu 

def restaurant_menu():
    restaurant_menu = {
        "Pizzas": {
            "Paneer Tikka Pizza"        : 300,
            "Veggie Supreme"            : 250,
            "Veg Loaded"                : 250,
            "Classic cheese & tomato"   : 200,
            "Peppy Paneer"              : 200,
            "Classic Pizza"             : 150
        },
        "Fast Food": {
            "Veg Hakka Noodles"         : 150,
            "Manchurian Dry"            : 140,
            "Veg Maharaja Mac"          : 120,
            "Paneer Tikka Sandwich"     : 110,
            "Peri Peri Fries"           : 110,
            "French Fries"              : 95,
            "Cheese Grilled Sandwich"   : 90,
            "Aloo Tikki Burger"         : 60
            
        },
        "Cold Drinks": {
            "Cold Coffee with Ice Cream": 120,
            "Chocolate Milkshake"       : 110,
            "Strawberry Shake"          : 100,
            "Iced Lemon Tea"            : 80,
            "Fresh Lime Soda"           : 60,
            "Coca Cola"                 : 45,
            "Pepsi"                     : 45,
            "Sprite"                    : 45,
            "Thums Up"                  : 45
        },
        "Ice Creams": {
            "Strawberry Cheesecake"     : 110,
            "Almond Fudge"              : 90,
            "Black Currant"             : 85,
            "Mango Sensation"           : 80,
            "Butterscotch"              : 75,
            "Premium Chocolate"         : 70,
            "Premium Chocolate"         : 70,
            "Tutti Frutti"              : 60,
            "Vanilla Delight"           : 50
        },
        "Desserts": {
            "Chocolate Brownie"         : 130,
            "Classic Cheesecake"        : 100,
            "Choco Lava Cake"           : 95,
            "Rasmalai"                  : 80,
            "Gulab Jamun"               : 50
        }
    }
    return restaurant_menu

def display_menu():

    """Displays the restaurant menu"""

    menu = restaurant_menu()
    print("*" * 60)
    print("                     RESTAURANT MENU")
    print("=" * 60)
    
    for category, items in menu.items():
        print(f"\n{category.upper()}:")
        print("-" * 60)
        for item, price in items.items():
            print(f"  {item:35} ${price:5}")