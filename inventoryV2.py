its_ok = True
products = []
inventory =[]


def add_product():
    name = input("enter name of product: ").lower()
    while its_ok:
        try:
            quantity = int(input("enter the quantity of product : "))
            if quantity <=0:
                print("ERROR. enter a valid number")
            else:
                break
        except ValueError:
            print("not enter a character")
    while its_ok:
        try:
            price = float(input("enter the price of product: "))
            if price <=0:
                print("ERROR. enter a valid number")
            else:
                 break
        except ValueError:
            print("not enter a character")
    
    product ={
        "name" : name,
        "quantity" : quantity,
        "price" : price
    }
    inventory.append(product)
    return

def show_inventory():
    if len(inventory) == 0:
        print("inventory empty")
        return

    for product in inventory:
        print("Name:", product["name"])
        print("Price:", product["price"])
        print("Quantity:", product["quantity"])
        print("----------------")


def calculate_stats():
    if len(inventory) ==0:
        print("inventory empty")
        return
    total_quantity = 0
    total_price = 0
    for product in inventory:
        total_quantity += int(product["quantity"])
        total_price += float(product["price"])
        total_products = total_price * total_quantity

    print("total products: ",len(inventory))
    print("total quantity: ", total_quantity)
    print("total price: ",total_price)
    print("total: ", total_products)

#menu
while its_ok:
    print("-----------------------------------------")
    print("WELCOME TO THE MENU")
    print("")
    print("-----------------------------------------")
    print("1. add product")
    print("2. show inventory")
    print("3. calculate")
    print("4. exit")
    option = input("enter a option: ")
    print("")


    if option == "1":
        add_product()
    elif option == "2":
        show_inventory()
    elif option == "3":
        calculate_stats()
    elif option == "4":
        print("welcome soon")
        break
    else:
        print("ERROR. enter a valid option")
    
    
    


