import requests

def get_by_barcode(barcode):

    url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"
    

    try:
        response = requests.get(url)

        if response.status_code != 200:
            return None
        
        data = response.json()

        if data.get("status") == 0:
            return None
        product = data.get("product", {})
        return{
            "product_name":
            product.get("product_name", "Unknown"),
            "brand":
            product.get("brands","Unknown"),
            "ingredients":
                product.get("ingredients_text","N/A")
        }
    except Exception as e:
        print("API ERROR:", e)
        return None
def search_product_name(name):
    url = (
        "https://world.openfoodfacts.org/cgi/search.pl"
        f"?search_terms={name}"
        "&search_simple=1"
        "&action=process"
        "&json=1"
    )

    try:
        response = requests.get(url)
        if response.status_code != 200:
            return []
        data = response.json()
        results = []
        for product in data.get("products",[])[:10]:
            results.append({"product_name": product.get("product_name"),
                            "brand": product.get("brands")})
        return results
    except Exception as e:
        print("SEARCH ERROR:", e)
        return []    