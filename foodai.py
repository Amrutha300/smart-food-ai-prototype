from datetime import datetime

food_items = []

def ai_expiry_check(expiry_date):
    today = datetime.today()
    expiry = datetime.strptime(expiry_date, "%d-%m-%Y")
    
    days_left = (expiry - today).days
    
    if days_left < 0:
        return "❌ EXPIRED"
    elif days_left <= 2:
        return "⚠ NEAR EXPIRY"
    else:
        return "✅ SAFE"

def add_food():
    name = input("Enter food name: ")
    expiry = input("Enter expiry date (DD-MM-YYYY): ")
    
    status = ai_expiry_check(expiry)
    
    food = {
        "Name": name,
        "Expiry": expiry,
        "Status": status
    }
    
    food_items.append(food)
    print(f"AI Status: {status}\n")

def view_food():
    if not food_items:
        print("No food items stored.\n")
        return
    
    print("\n---- Food Storage ----")
    for i, item in enumerate(food_items, start=1):
        print(f"{i}. {item['Name']} | Expiry: {item['Expiry']} | Status: {item['Status']}")
    print()

def menu():
    while True:
        print("==== AI Smart Food Monitor ====")
        print("1. Add Food")
        print("2. View Food")
        print("3. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == "1":
            add_food()
        elif choice == "2":
            view_food()
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice!\n")

menu()
