import csv
from flask import Flask, render_template, request 
app=Flask(__name__)                                                #__name__ tells flask to find the files like templates/,static/



# ------------ Load CSV Data ------------
products = []

with open("products.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row = {k.strip(): v.strip() for k, v in row.items()}              # fix space issues
        products.append(row)  




#-------------- Flask Routes ----------------

@app.route("/")                                                    #provides url link to the website
def home():                                                        #route for homepage

    return render_template("index.html")                           #load the html from the templates


@app.route("/about")                                               #route for about page
def about():
    return("This your about page")


@app.route("/recommend", methods=["POST"])                         #route for recommendation page
def recommend():
    user_input = request.form.get("product_name", "").lower()

    # 1️⃣ Products user searched
    matched = [p for p in products if p["category"].lower() == user_input]

    if not matched:
        return render_template("result.html", result=[], recommended=[], searched=user_input)

    # Take first product as reference
    base_product = matched[0]
    base_price = int(base_product["price"])

    # 2️⃣ Smart recommendations
    recommended = []

    for p in products:
        if p["category"].lower() == user_input:
            price = int(p["price"])
            popularity = int(p["popularity"])

            # price within ±20% & popular & not same product
            if (
                p["name"] != base_product["name"]
                and abs(price - base_price) <= base_price * 0.2
                and popularity >= 70
            ):
                recommended.append(p)

    # Limit to 3 recommendations
    recommended = recommended[:3]

    return render_template(
        "result.html",
        result=matched,
        recommended=recommended,
        searched=user_input
    )


    
    
    
if __name__=="__main__":
    app.run(debug=True)


