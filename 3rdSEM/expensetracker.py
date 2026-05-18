# Expense Tracker Project

expenses = [] #To store inside list

print("EXPENSE TRACKER ")

# Step 1: Get the initial budget
while True:
    try:
        budget = float(input("Enter your monthly budget? Rs. "))
        break
    except ValueError:
        print("Please enter a number for the budget.")

# Main Program Loop
while True:
    print("\n--- MENU ---")
    print("1. Add a New Expense")
    print("2. View All Expenses")
    print("3. Check Total & Summary")
    print("4. Filter by Category")
    print("5. Exit")
    
    choice = input("Choose an option (1-5): ")

    # OPTION 1: ADD EXPENSE
    if choice == "1":
        item = input("What did you buy? ")
        
        # Validation for the price
        while True:
            try:
                amount = float(input(f"How much did '{item}' cost? Rs. "))
                break
            except ValueError:
                print("Invalid price. Please enter a number.")
        
        category = input("Enter category (e.g. Food, Travel, Bills): ")

        # Creating the dictionary and adding it to our list
        entry = {
            "item": item,
            "amount": amount,
            "category": category
        }
        expenses.append(entry)
        print("Saved!")

    # OPTION 2: VIEW ALL
    elif choice == "2":
        if len(expenses) == 0:
            print("\nYour list is empty!")
        else:
            print("\n--- ALL EXPENSES ---")
            for i in range(len(expenses)):
                e = expenses[i]
                print(f"{i+1}. {e['item']} - Rs. {e['amount']:.2f} [{e['category']}]")

    # OPTION 3: SUMMARY & BUDGET ALERT
    elif choice == "3":
        total = 0
        for e in expenses:
            total += e["amount"]
        
        print(f"\nTotal Spent: Rs. {total:.2f}")
        print(f"Remaining Budget: Rs. {budget - total:.2f}")

        # Budget Warning
        if total > budget:
            print("ALERT: You have gone over your budget!")
        
        #Progress Bar
        percent = (total / budget) * 100
        # Creating a bar with 20 slots
        bar_size = 20
        # Calculating bar fill based on percentage
        filled = int((total / budget) * bar_size)
        if filled > bar_size:
            filled = bar_size 
        
        bar = "#" * filled + "-" * (bar_size - filled)
        print(f"Budget Usage: [{bar}] {percent:.1f}%")

    # OPTION 4: CATEGORY FILTER
    elif choice == "4":
        search = input("Enter the category you want to see: ").lower()
        print(f"\n--- Showing: {search} ---")
        found = False
        for e in expenses:
            if e["category"].lower() == search:
                print(f"{e['item']}: Rs. {e['amount']:.2f}")
                found = True
        
        if not found:
            print("No items found in that category.")

    # OPTION 5: EXIT
    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice, try again.")