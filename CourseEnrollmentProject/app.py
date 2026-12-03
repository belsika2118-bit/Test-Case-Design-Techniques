
from flask import Flask, render_template, request

app = Flask(__name__)

COURSES = {
    "Python Programming": 5000,
    "Software Testing": 3000,
    "SQL Fundamentals": 999
}

@app.route("/", methods=["GET", "POST"])
def enrollment():

    result = None
    error = None
    discount = 0
    final_amount = 0

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        course = request.form.get("course", "")
        coupon = request.form.get("coupon", "").strip().upper()

        # Validate student name
        if not name:
            error = "Student name is required!"

        # Validate email
        elif "@" not in email or "." not in email:
            error = "Enter a valid email address!"

        # Validate course selection
        elif course not in COURSES:
            error = "Please select a valid course!"

        else:
            fee = COURSES[course]

            # Coupon validation
            if coupon == "SAVE10":
                if fee >= 1000:
                    discount = fee * 0.10
                else:
                    error = "Minimum purchase of Rs.1000 required!"

            elif coupon and coupon != "SAVE10":
                error = "Invalid coupon code!"

            if not error:
                final_amount = fee - discount

                result = {
                    "name": name,
                    "email": email,
                    "course": course,
                    "fee": fee,
                    "discount": discount,
                    "final_amount": final_amount
                }

    return render_template(
        "index.html",
        courses=COURSES,
        result=result,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)
