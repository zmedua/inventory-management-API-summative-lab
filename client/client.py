import requests

IP_URL = "http://127.0.0.1:5000"

def view_inventory():
    response = requests.get(
        f"{IP_URL}/inventory"
    )
    print(response.json())

def view_product():
    item_id = input("Enter product ID: ")

    response = requests.get(
        f"{IP_URL}/inventory/{item_id}"
    )
    print(response.json())

def add_product():
    barcode = input("Barcode: ")
    name = input("Product Name: ")
    brand = input("Brand: ")
    price = float(input("Price: "))
    stock = int(input("Stock: "))

    payload = {
        "barcode": barcode,
        "product_name": name,
        "brand": brand,
        "price": price,
        "stock": stock,
        "ingredients": ""
    }
    response = requests.post(
        f"{IP_URL}/inventory", json=payload
    )

    print(response.json())
def update_product():
    item_id = input("Product ID: ")

    price = float(input("New Price: "))
    stock = int(input("New Stock: "))
    payload = {
        "price": price,
        "stock": stock
    }

    response = requests.patch(
        f"{IP_URL}/inventory/{item_id}", json=payload
    )

    print(response.json())
def delete_product():
    item_id = input("Product ID: ")
    response = requests.delete(
        f"{IP_URL}/inventory/{item_id}"
    )
    print(response.json())

def barcode_search():
    barcode = input("Barcode: ")

    response = requests.get(
        f"{IP_URL}/product/barcode/{barcode}"
    )
    print(response.json())
def name_search():
    name = input("Product Name: ")
    response = requests.get(f"{IP_URL}/product/search/{name}")

    print(response.json())
def menu():
    while True:
        print("\n Inventory System")
        print("1. View Inventory")
        print("2. View Product")
        print("3. Add Product")
        print("4. Update Product")
        print("5. Delete Product")
        print("6. Search Barcode")
        print("7. Search Product Name")
        print("8. Exit")

        choice = input("Select option: ")

        if choice == "1":
            view_inventory()
        
        elif choice == "2":
            view_product()

        elif choice == "3":
            add_product()
        
        elif choice == "4":
            update_product()
        
        elif choice == "5":
            delete_product()
        
        elif choice == "6":
            barcode_search()
        elif choice == "7":
            name_search()
        
        elif choice == "8":
            break

        else:
            print("Invalid option")
    
    
if __name__ == "__main__":
    menu()