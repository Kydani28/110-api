from flask import Flask, jsonify, request

app = Flask(__name__) # Instance of Flask

# Endpoint
# GET http://127.0.0.1:5000/say-hi
@app.get('/say-hi')
def function_to_say_hi():
    return jsonify("Hello cohort 72")


# GET http://127.0.0.1:5000/say-boo
@app.get('/say-boo')
def say_boo():
    return jsonify("Boo")


student_cohort_72 = ["Ryan", "Aaron", "Shanee", "Kydani"]

# GET http://127.0.0.1:5000/student-72
@app.get('/student-72')
def get_student_names():
    return jsonify(student_cohort_72)


# PATH PARAMETERS :

# GET http://127.0.0.1:5000/greet/<mike> (EXAMPLE 1)
@app.get('/greet/<string:student_name>')
def say_hi_to_student(student_name):
    return jsonify(f"Ey hello {student_name}")

# GET http://127.0.0.1:5000/cohorts/<72> (EXAMPLE 2)
@app.get("/cohorts/<int:cohort_number>")
def get_cohort_number(cohort_number):
    return jsonify({"cohort_num": cohort_number})


# ----- PRODUCTS -----

products = [
    {
        "_id": 1,
        "name": "Nintendo Switch",
        "price": 499.99
    },
    {
        "_id": 2,
        "name": "Smart Refrigerator",
        "price": 999.99
    },
    {
        "_id": 3,
        "name": "Bluetooth Speaker",
        "price": 79.99
    }
]

# GET http://127.0.0.1:5000/api/products -> return all the products
@app.get('/api/products')
def get_products():
    return jsonify(products)


# GET http://127.0.0.1:5000/api/products/<2>
@app.get("/api/products/<int:product_id>")
def get_product_by_id(product_id):
    # logic here
    for product in products:
        print(product["_id"])
        if product["_id"] == product_id:
            return jsonify({
                "data": product
            })

    return jsonify({"message": "Product not found"}), 404 # NOT FOUND


# POST http://127.0.0.1:5000/api/products -> Create a new product
@app.post("/api/products")
def create_product():
    new_product = request.get_json()
    print(new_product)

    new_product["_id"] = products[-1]["_id"]+1 # Creating _id key and its value
    products.append(new_product) # pushing new product to the products list(variable)

    return jsonify({
        "message": "Product created successfully"
    }), 201 # CREATED


# PUT http://127.0.0.1:5000/api/products/<2>
@app.put("/api/products/<int:product_id>")
def update_product_by_id(product_id):
    # Logic here
    updated_product = request.get_json()
    for product in products:
        if product["_id"] == product_id:
            # update the product
            product["name"] = updated_product["name"]
            product["price"] = updated_product["price"]
            return jsonify({
                "message": "Product updated successfully"
            }), 200 # OK

    return jsonify({"message": "Product not found"}), 404




# DELETE http://127.0.0.1:5000/api/products/<2>
@app.delete("/api/products/<int:product_id>")
def delete_product_by_id(product_id):
    # Logic here
    for product in products:
        if product["_id"] == product_id:
            products.remove(product)
            return jsonify({
        "message": "Product deleted successfully"
    }), 200 # OK

    return jsonify({"message": "Product not found"}), 404 # Not Found



#----- COUPONS ----- Assignment 1

coupons = [
    {"_id": 1, "code": "WELCOME10", "discount": 10},
    {"_id": 2, "code": "SPOOKY25", "discount": 25},
    {"_id": 3, "code": "VIP50", "discount": 50}
]

# GET http://127.0.0.1:5000/api/coupons
@app.get('/api/coupons')
def get_coupons():
    return jsonify(coupons)


# GET http://127.0.0.1:5000/api/coupons/count
@app.get('/api/coupons/count')
def get_coupons_count():
    return jsonify(len(coupons))

# ----- COUPONS ------- Assignment 3 

# POST /api/coupons - Create a new coupon
@app.post("/api/coupons")
def create_coupon():
    new_coupon = request.get_json(silent=True)

    # Validate required fields
    if not isinstance(new_coupon, dict) or "code" not in new_coupon or "discount" not in new_coupon:
        return jsonify({
            "message": "Coupon code and discount are required"
        }), 400  # BAD REQUEST

    # Create a new ID automatically
    new_coupon["_id"] = max(
        (coupon["_id"] for coupon in coupons), default=0
    ) + 1

    # Add the new coupon to the list
    coupons.append(new_coupon)

    return jsonify({
        "message": "Coupon created successfully",
        "data": new_coupon
    }), 201  # CREATED


# GET /api/coupons/<int:id> - Find a coupon by ID
@app.get("/api/coupons/<int:id>")
def get_coupon_by_id(id):

    # Search for the coupon
    for coupon in coupons:
        if coupon["_id"] == id:
            return jsonify({
                "data": coupon
            }), 200  # OK

    # Return an error if the coupon does not exist
    return jsonify({
        "message": "Coupon not found"
    }), 404  # NOT FOUND

# ----- COUPONS ----- Final Report

# PUT /api/coupons/<int:id> - Update a coupon by ID
@app.put("/api/coupons/<int:id>")
def update_coupon_by_id(id):
    updated_coupon = request.get_json(silent=True)

    # Search for the coupon
    for coupon in coupons:
        if coupon["_id"] == id:

            # Validate required fields
            if not isinstance(updated_coupon, dict) or "code" not in updated_coupon or "discount" not in updated_coupon:
                return jsonify({
                    "message": "Coupon code and discount are required"
                }), 400  # BAD REQUEST

            # Update the coupon
            coupon["code"] = updated_coupon["code"]
            coupon["discount"] = updated_coupon["discount"]

            return jsonify({
                "message": "Coupon updated successfully",
                "data": coupon
            }), 200  # OK

    return jsonify({
        "message": "Coupon not found"
    }), 404  # NOT FOUND


# DELETE /api/coupons/<int:id> - Delete a coupon by ID
@app.delete("/api/coupons/<int:id>")
def delete_coupon_by_id(id):

    # Search for the coupon
    for coupon in coupons:
        if coupon["_id"] == id:
            coupons.remove(coupon)

            return jsonify({
                "message": "Coupon deleted successfully",
                "data": coupon
            }), 200  # OK

    return jsonify({
        "message": "Coupon not found"
    }), 404  # NOT FOUND

app.run(debug=True, port=5001) # Hot reload