from flask import Flask, render_template_string, jsonify

app = Flask(__name__)

PRODUCTS = [
    {"id": 1, "name": "Wireless Mechanical Keyboard", "price": 3499, "stock": "In Stock"},
    {"id": 2, "name": "Ergonomic Wireless Mouse", "price": 1299, "stock": "In Stock"},
    {"id": 3, "name": "27-inch 4K IPS Monitor", "price": 24999, "stock": "Limited Stock"},
    {"id": 4, "name": "USB-C Multiport Hub", "price": 1899, "stock": "In Stock"}
]

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>TechStore - DevSecOps Demo App</title>
    <style>
        body { font-family: Arial, sans-serif; background-color: #f4f6f8; margin: 0; padding: 20px; }
        .header { background-color: #1e293b; color: white; padding: 15px 30px; border-radius: 8px; }
        .container { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 20px; margin-top: 20px; }
        .card { background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
        .price { color: #16a34a; font-size: 1.2em; font-weight: bold; }
        .badge { background: #e0f2fe; color: #0369a1; padding: 4px 8px; border-radius: 4px; font-size: 0.8em; }
        button { background: #2563eb; color: white; border: none; padding: 10px 15px; border-radius: 5px; cursor: pointer; margin-top: 10px; width: 100%; }
        button:hover { background: #1d4ed8; }
    </style>
</head>
<body>
    <div class="header">
        <h1>🛒 TechStore Mini Shop (v2 - GitOps Live)</h1>
        <p>Deployed via GitHub Actions + SonarQube + Trivy + Argo CD</p>
    </div>
    <div class="container">
        {% for product in products %}
        <div class="card">
            <span class="badge">{{ product.stock }}</span>
            <h3>{{ product.name }}</h3>
            <p class="price">₹{{ product.price }}</p>
            <button onclick="alert('Added {{ product.name }} to cart!')">Add to Cart</button>
        </div>
        {% endfor %}
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_TEMPLATE, products=PRODUCTS)

@app.route("/api/products")
def get_products():
    return jsonify({"status": "success", "data": PRODUCTS})

@app.route("/health")
def health_check():
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=6005)
