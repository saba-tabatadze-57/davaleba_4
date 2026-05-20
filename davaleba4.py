{
    "success": True,
    "data": ...,
    "message": "..."
}
@app.route("/products")
def get_products():
    errors = validate_filters(request.args)

    if errors:
        return jsonify({
            "success": False,
            "data": None,
            "message": errors
        }), 400

    filters = {
        "min_price": float(request.args.get("min_price"))
        if request.args.get("min_price") else None,

        "max_price": float(request.args.get("max_price"))
        if request.args.get("max_price") else None,

        "limit": int(request.args.get("limit"))
        if request.args.get("limit") else None,

        "search": request.args.get("search")
    }

    result = get_all_products(filters)

    return jsonify({
        "success": True,
        "data": result,
        "message": "Products fetched successfully"
    }), 200
@app.route("/products/<int:product_id>")
def get_product(product_id):
    product = get_product_by_id(product_id)

    if not product:
        return jsonify({
            "success": False,
            "data": None,
            "message": "Product not found"
        }), 404

    return jsonify({
        "success": True,
        "data": product,
        "message": "Product fetched successfully"
    }), 200
@app.route("/products", methods=["POST"])
def create_product():
    data = request.json

    errors = validate_product(data)

    if errors:
        return jsonify({
            "success": False,
            "data": None,
            "message": errors
        }), 400

    new_product = add_product(data, products)

    return jsonify({
        "success": True,
        "data": new_product,
        "message": "Product created successfully"
    }), 201
@app.route("/products/<int:product_id>", methods=["PUT"])
def update_product(product_id):
    product = get_product_by_id(product_id)

    if not product:
        return jsonify({
            "success": False,
            "data": None,
            "message": "Product not found"
        }), 404

    data = request.json

    errors = validate_product(data)

    if errors:
        return jsonify({
            "success": False,
            "data": None,
            "message": errors
        }), 400

    product["name"] = data["name"]
    product["price"] = float(data["price"])

    return jsonify({
        "success": True,
        "data": product,
        "message": "Product updated successfully"
    }), 200
@app.route("/products/<int:product_id>", methods=["PATCH"])
def patch_product(product_id):
    product = get_product_by_id(product_id)

    if not product:
        return jsonify({
            "success": False,
            "data": None,
            "message": "Product not found"
        }), 404

    data = request.json

    if "name" in data:
        if len(data["name"].strip()) < 2:
            return jsonify({
                "success": False,
                "data": None,
                "message": "Name must contain at least 2 characters"
            }), 400

        product["name"] = data["name"]

    if "price" in data:
        try:
            price = float(data["price"])

            if price < 0:
                return jsonify({
                    "success": False,
                    "data": None,
                    "message": "Price cannot be negative"
                }), 400

            product["price"] = price

        except ValueError:
            return jsonify({
                "success": False,
                "data": None,
                "message": "Price must be a number"
            }), 400

    return jsonify({
        "success": True,
        "data": product,
        "message": "Product patched successfully"
    }), 200
