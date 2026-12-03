# ============================================================
# Resource Centre System
# ============================================================

camera = [
    ["C001", "Nikon COOLPIX L32", "Yes", ""],
    ["C002", "Canon PowerShot A4000 IS", "Yes", ""],
    ["C003", "Olympus TG-6 Tough", "Yes", ""],
]
laptop = [
    ["L001", "Lenovo Yoga Pro 7", "Yes", ""],
    ["L002", "ASUS Vivobook", "Yes", ""],
    ["L003", "HP Pavilion Plus 14", "Yes", ""],
]

def count_available(items):
    count = 0
    for item in items:
        if item[2] == "Yes":
            count = count + 1
    return count


def menuoptions():
    option = -1
    # valid choices are 0 to 5 (0 = Quit)
    while not 0 <= option <= 5:
        print("\n==============================================")
        print("RESOURCE CENTRE SYSTEM:")
        print("1. Add item")
        print("2. Display available items")
        print("3. Loan item")
        print("4. Return item")
        print("5. Show how many items are available")
        print("0. Quit")
        option = int(input("Enter your choice >"))
        if not 0 <= option <= 5:
            print("Invalid choice, please enter again.\n")
    return option

def addItem():
    print("")
    print("==============================================")
    print("Add an item")
    print("==============================================")
    print("\nItem types:")
    print("1. Digital Camera")
    print("2. Laptop")

    typeItem = int(input("Enter option to select item type >"))

    if typeItem == 1:
        tabLabel = input("Enter asset tag >")
        desc = input("Enter description >")
        camera.append([tabLabel, desc, "Yes", ""])
        print("Digital camera added.")

    elif typeItem == 2:
        tabLabel = input("Enter asset tag >")
        desc = input("Enter description >")
        laptop.append([tabLabel, desc, "Yes", ""])
        print("Laptop added.")
    else:
        print("Invalid item type.")

def displayItem():
    print("")
    print("==============================================")
    print("Display available items")
    print("==============================================")
    for item in camera:
        if item[2] == "Yes":
            print(item[0], item[1])
    for item in laptop:
        if item[2] == "Yes":
            print(item[0], item[1])

def loanItem():
    print("")
    print("==============================================")
    print("Loan an item")
    print("==============================================")
    print("\nItem types:")
    print("1. Digital Camera")
    print("2. Laptop")
    typeItem = int(input("Enter option to select item type >"))
    if typeItem == 1:
        for item in camera:
            if item[2] == "Yes":
                print(item[0], item[1])

        taglabel = input("Enter asset tag >")
        dueDate = input("Enter due date >")
        for item in camera:
            if item[0] == taglabel:
                if item[2] == "Yes":
                    item[2] = "No"
                    item[3] = dueDate
                    print("Camera", tabLabel, "loaned out.")

    elif typeItem == 2:
        for item in laptop:
            if item[2] == "Yes":
                print(item[0], item[1])

        tabLabel = input("Enter asset tag >")
        dueDate = input("Enter due date >")
        for item in laptop:
            if item[0] == tabLabel:
                if item[2] == "Yes":
                    item[2] = "No"
                    item[3] = dueDate
                    print("Laptop", tabLabel, "loaned out.")
    else:
        print("Invalid item type.")

def returnItem():
    print("")
    print("==============================================")
    print("Return an item")
    print("==============================================")
    print("\nItem types:")
    print("1. Digital Camera")
    print("2. Laptop")
    t = int(input("Enter option to select item type >"))
    if t == 1:
        tabLabel = input("Enter asset tag >")
        for item in camera:
            if item[0] == tabLabel:
                item[2] = "Yes"
                item[3] = ""
                print("Camera", tabLabel, "returned.")
    elif t == 2:
        tabLabel = input("Enter asset tag >")
        for item in laptop:
            if item[0] == tabLabel:
                item[2] = "Yes"
                item[3] = ""
                print("Laptop", tabLabel, "returned.")
    else:
        print("Invalid item type.")

def itemAvailable():
    print("Cameras available:", count_available(camera))
    print("Laptops available:", count_available(laptop))

def menu():
    options = menuoptions()
    while options != 0:

        if options == 1:
            addItem()

        elif options == 2:
            displayItem()
        elif options == 3:
            loanItem()

        elif options == 4:
            returnItem()
            
        elif options == 5:
            itemAvailable()

        else:
            print("Invalid choice.")

        options = menuoptions()

print("Good bye.")



