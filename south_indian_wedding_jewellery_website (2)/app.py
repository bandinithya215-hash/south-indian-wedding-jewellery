import os, json, uuid
from pathlib import Path
from flask import Flask, jsonify, request, render_template
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)
DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)
WISHLIST_FILE = DATA_DIR / "wishlist.json"

PRODUCTS = [
    {"id":"J001","name":"Temple Lakshmi Haram","category":"Necklaces","price":28500,"description":"Traditional temple-style long haram with Lakshmi-inspired detailing.","image":"https://images.unsplash.com/photo-1611652022419-a9419f74343d?w=900"},
    {"id":"J002","name":"Antique Gold Jhumkas","category":"Earrings","price":6800,"description":"Classic South Indian jhumkas for festive and bridal looks.","image":"https://images.unsplash.com/photo-1630019852942-f89202989a59?w=900"},
    {"id":"J003","name":"Traditional Gold Bangles","category":"Bangles","price":12500,"description":"Elegant traditional bangles with detailed finishing.","image":"https://images.unsplash.com/photo-1617038220319-276d3cfab638?w=900"},
    {"id":"J004","name":"Bridal Vaddanam","category":"Waist Belts","price":32000,"description":"Statement waist belt inspired by South Indian bridal jewellery.","image":"https://images.unsplash.com/photo-1599643478518-a784e5dc4c8f?w=900"},
    {"id":"J005","name":"Ruby Stone Necklace","category":"Necklaces","price":18900,"description":"A festive necklace featuring ruby-colour stone accents.","image":"https://images.unsplash.com/photo-1599643477877-530eb83abc8e?w=900"},
    {"id":"J006","name":"Kemp Stone Maang Tikka","category":"Accessories","price":4200,"description":"Traditional kemp-inspired bridal hair accessory.","image":"https://images.unsplash.com/photo-1617038220319-276d3cfab638?w=900"}
]

def read_wishlist():
    if WISHLIST_FILE.exists():
        try: return json.loads(WISHLIST_FILE.read_text())
        except Exception: return []
    return []

def save_wishlist(items):
    WISHLIST_FILE.write_text(json.dumps(items, indent=2))

def dynamodb_table():
    if os.getenv("LOCAL_DEMO_MODE", "true").lower() == "true":
        return None
    try:
        import boto3
        dynamodb = boto3.resource("dynamodb", region_name=os.getenv("AWS_REGION", "ap-south-1"))
        return dynamodb.Table(os.getenv("DYNAMODB_TABLE", "JewelleryWishlist"))
    except Exception:
        return None

@app.get("/")
def home():
    return render_template("index.html", products=PRODUCTS)

@app.get("/api/products")
def products():
    return jsonify(PRODUCTS)

@app.get("/api/wishlist")
def wishlist():
    return jsonify(read_wishlist())

@app.post("/api/wishlist")
def add_wishlist():
    data = request.get_json(silent=True) or {}
    product_id = data.get("product_id")
    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if not product: return jsonify({"error":"Product not found"}), 404

    table = dynamodb_table()
    if table:
        try:
            table.put_item(Item={"user_id":"demo-user", "product_id":product_id, "product_name":product["name"]})
            return jsonify({"message":"Saved to AWS DynamoDB wishlist", "product_id":product_id})
        except Exception as e:
            return jsonify({"error":f"DynamoDB error: {str(e)}"}), 500

    items = read_wishlist()
    if product_id not in items: items.append(product_id)
    save_wishlist(items)
    return jsonify({"message":"Saved to local demo wishlist", "product_id":product_id})

@app.delete("/api/wishlist/<product_id>")
def remove_wishlist(product_id):
    table = dynamodb_table()
    if table:
        try:
            table.delete_item(Key={"user_id":"demo-user", "product_id":product_id})
            return jsonify({"message":"Removed from DynamoDB wishlist"})
        except Exception as e:
            return jsonify({"error":str(e)}), 500
    items = [x for x in read_wishlist() if x != product_id]
    save_wishlist(items)
    return jsonify({"message":"Removed from local wishlist"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=True)
