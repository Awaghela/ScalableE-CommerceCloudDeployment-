from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import func
import os
from datetime import datetime

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)

    # Database config
    database_url = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@db:5432/ecommerce")
    app.config["SQLALCHEMY_DATABASE_URI"] = database_url
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    from .models import Product, Order, OrderItem

    @app.get("/health")
    def health():
        return jsonify({"status": "ok", "time": datetime.utcnow().isoformat()})

    # -----------------------
    # Products
    # -----------------------
    @app.get("/api/products")
    def list_products():
        products = Product.query.order_by(Product.id.asc()).all()
        return jsonify([p.to_dict() for p in products])

    @app.post("/api/products")
    def create_product():
        data = request.get_json(force=True) or {}
        name = data.get("name")
        price = data.get("price")
        if not name or price is None:
            return jsonify({"error": "name and price are required"}), 400

        p = Product(
            name=name,
            description=data.get("description", ""),
            price=float(price),
            image_key=data.get("image_key")
        )
        db.session.add(p)
        db.session.commit()
        return jsonify(p.to_dict()), 201

    @app.get("/api/products/<int:product_id>")
    def get_product(product_id):
        p = Product.query.get_or_404(product_id)
        return jsonify(p.to_dict())

    @app.put("/api/products/<int:product_id>")
    def update_product(product_id):
        p = Product.query.get_or_404(product_id)
        data = request.get_json(force=True) or {}
        if "name" in data: p.name = data["name"]
        if "description" in data: p.description = data["description"]
        if "price" in data: p.price = float(data["price"])
        if "image_key" in data: p.image_key = data["image_key"]
        db.session.commit()
        return jsonify(p.to_dict())

    @app.delete("/api/products/<int:product_id>")
    def delete_product(product_id):
        p = Product.query.get_or_404(product_id)
        db.session.delete(p)
        db.session.commit()
        return jsonify({"deleted": product_id})

    # -----------------------
    # Orders
    # -----------------------
    @app.get("/api/orders")
    def list_orders():
        orders = Order.query.order_by(Order.id.desc()).all()
        return jsonify([o.to_dict() for o in orders])

    @app.post("/api/orders")
    def create_order():
        data = request.get_json(force=True) or {}
        items = data.get("items", [])
        if not items:
            return jsonify({"error": "items are required"}), 400

        order = Order(
            customer_name=data.get("customer_name", "Guest"),
            customer_email=data.get("customer_email"),
            status="CREATED"
        )
        db.session.add(order)
        db.session.flush()  # get order.id

        total = 0.0
        for it in items:
            product_id = it.get("product_id")
            qty = int(it.get("quantity", 1))
            if not product_id:
                return jsonify({"error": "each item must have product_id"}), 400
            product = Product.query.get(product_id)
            if not product:
                return jsonify({"error": f"product_id {product_id} not found"}), 404
            line_total = float(product.price) * qty
            total += line_total
            oi = OrderItem(order_id=order.id, product_id=product.id, quantity=qty, unit_price=product.price)
            db.session.add(oi)

        order.total_amount = total
        db.session.commit()
        return jsonify(order.to_dict()), 201

    @app.get("/api/orders/<int:order_id>")
    def get_order(order_id):
        order = Order.query.get_or_404(order_id)
        return jsonify(order.to_dict())

    return app
