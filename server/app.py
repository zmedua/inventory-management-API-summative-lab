from flask import Flask, request, jsonify
from server.openfoodfacts import get_by_barcode, search_product_name

app = Flask(__name__)

inventory = [
    {
        "id": 1,
        "barcode": "737627774502",
        "product_name": "Organic Milk",
        "brand": "Silk",
        "price": 7.99,
        "stock": 22,
        "ingredients": "Filtered water, cane sugar"
    },
    {
        "id": 2,
        "barcode": "4089620422003",
        "product_name": "Peanut Butter",
        "brand": "Ferrero",
        "price": 9.99,
        "stock": 18,
        "ingredients": "Sugar, palm oil, hazelnuts"
    }
]
@app.route("/inventory", methods=["GET"])
def get_inventory():
    return jsonify(inventory), 200

@app.route("/inventory/<int:item_id>", methods=["GET"])
def get_item(item_id):

    for item in inventory:
        if item["id"] == item_id:
            return jsonify(item), 200
        
    return jsonify({"error": "Item not found"}), 404

@app.route("/inventory", methods=["POST"])
def add_item():

    data = request.get_json()

    if not data:
        return jsonify({"error": "No data supplied"}), 400
    
    new_item = {
        "id": len(inventory) + 1,
        "barcode": data.get("barcode"),
        "product_name": data.get("product_name"),
        "brand": data.get("brand"),
        "price": data.get("price"),
        "stock": data.get("stock"),
        "ingredients": data.get("ingredients")

    }

    inventory.append(new_item)

    return jsonify(new_item), 201

@app.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_item(item_id):

    data = request.get_json()

    for item in inventory:
        if item["id"] == item_id:

            if "price" in data:
                item["price"] = data["price"]

            if "stock" in data:
                item["stock"] = data["stock"]
            
            if "product_name" in data:
                item["product_name"] = data["product_name"]
            
            return jsonify(item), 200
    return jsonify({"error": "Item not found"}), 404

@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):

    for item in inventory:
        if item["id"] == item_id:
            inventory.remove(item)

            return jsonify({"message": "Item deleted"}), 200
    
    return jsonify({"error": "Item not found"}), 404

@app.route("/product/barcode/<barcode>", methods=["GET"])
def barcode_lookup(barcode):

    product = get_by_barcode(barcode)

    if not product:
        for item in inventory:
            if item["barcode"] == barcode:
                return jsonify ({
                    "source": "local_inventory",
                    "product": item
                })
        
    
        return jsonify({"error": "Product not found"}), 404
    
    return jsonify({
    "source": "openfoodfacts",
    "product": product
})

@app.route("/product/search/<name>", methods=["GET"])
def search_name(name):

    products = search_product_name(name)

    return jsonify(products), 200



if __name__ == "__main__":
    app.run(debug=True)