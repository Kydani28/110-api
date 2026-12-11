from flask import Flask, jsonify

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



#----- COUPONS -----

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



app.run(debug=True) # Hot reload