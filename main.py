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




app.run(debug=True) # Hot reload