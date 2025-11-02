
items = {}

def add_items(name, price, quantity):
    items[name] = {"price": price, "quantity": quantity}
    
def remove_item(name):
    items.pop(name)

def update_quantity(name, quantity):
    items[name]["quantity"] = quantity

def view_cart(items):
    subtotal = 0
    discount = 0
    Total = 0
    head = f"""{"="*35}Cart Summary{"="*35}
             item{" "*(20 - len("item"))}Price{" "*(20 - len("Price"))}Qty{" "*(20 - len("Qty"))}Total
             """
    for i in items:
        head += f"{i}{" " * (20 - len(i))}"
        for y in items[i]:
            head += f"{str(items[i][y])}{" " * (20 - len(str(items[i][y])))}"
        total = items[i]["price"] * items[i]["quantity"]
        subtotal += total
        head +=f"{total}\n             "
    if subtotal > 100 :
        discount = subtotal * .1
        Total = subtotal - discount

    print(head)
    print("=" * 83)
    print(f"subtotal: ${subtotal}")
    print(f"Discount: ${discount} (10% off)")
    print(f"Total: ${Total}")


print ("""Welcome to our cart System
          1.Add item
          2.Remove item
          3.Update quantity
          4.View Cart
          5.Exit """)
while True:
    choice = input("Choice: ")
    if choice.isdigit():
        choice = int(choice)
        if choice == 1 :
            item_name = input("Enter the name of the item: ")
            item_price = input("Enter the price for the item: ")
            if item_price.isdigit():
                item_price = int(item_price)
            item_nums = input("Enter the quantity of the item: ")
            if item_nums.isdigit():
                item_nums = int(item_nums)
            add_items(item_name, item_price, item_nums)
        if choice == 2 :
            item_name = input("Enter the name of the item: ")
            if item_name in items:
                remove_item(item_name)
        if choice == 3 :
            item_name = input("Enter the name of the item: ")
            if item_name in items:
                item_quatity = input("Enter the updated quatity")
                if item_quatity.isdigit():
                    item_quatity = int(item_quatity)
                    update_quantity(item_name, item_quatity)
        if choice == 4 :
            view_cart(items)
        if choice == 5 :
            break
