from flask import Flask, render_template, request

app = Flask(__name__)

# Gift database
gifts =[
    {"name": "Sketching Kit", "price": 450, "interest": "Art and Creativity", "type": "Creative"},
    {"name": "Art Journal", "price": 300, "interest": "Art and Creativity", "type": "Sentimental"},
    {"name": "Bluetooth Speaker", "price": 900, "interest": "Music", "type": "Fun"},
    {"name": "Personalised Notebook", "price": 350, "interest": "Books and Reading", "type": "Personalised"},
    {"name": "Book Collection", "price": 600, "interest": "Books and Reading", "type": "Useful"},
    {"name": "Wireless Earbuds", "price": 1000, "interest": "Technology", "type": "Useful"},
    {"name": "Mini Desk Lamp", "price": 700, "interest": "Technology", "type": "Useful"},
    {"name": "Fashion Accessories", "price": 500, "interest": "Fashion", "type": "Fun"},
    {"name": "Sports Bottle", "price": 400, "interest": "Sports", "type": "Useful"},
    {"name": "Skincare Set", "price": 750, "interest": "Beauty and Self-care", "type": "Useful"},
    {"name": "Recipe Book", "price": 450, "interest": "Cooking", "type": "Useful"},
    {"name": "Travel Journal", "price": 350, "interest": "Travel", "type": "Personalised"},
    {"name": "Photo Album", "price": 500, "interest": "Photography", "type": "Sentimental"},
    {"name": "Gaming Mouse", "price": 850, "interest": "Gaming", "type": "Fun"},
    {"name": "Indoor Plant", "price": 250, "interest": "Nature", "type": "Sentimental"},
    {"name": "Stationery Set", "price": 100, "interest": "Art and Creativity", "type": "Useful"},
    {"name": "Cute Keychain", "price": 100, "interest": "Fashion", "type": "Fun"},
    {"name": "Chocolate Box", "price": 150, "interest": "Cooking", "type": "Fun"},
    {"name": "Mini Succulent", "price": 150, "interest": "Nature", "type": "Sentimental"},
    {"name": "Photo Strips", "price": 200, "interest": "Photography", "type": "Sentimental"},
    {"name": "Pocket Diary", "price": 200, "interest": "Books and Reading", "type": "Useful"},
    {"name": "Handmade Bracelet", "price": 250, "interest": "Fashion", "type": "Sentimental"},
    {"name": "Cute Mug", "price": 300, "interest": "Cooking", "type": "Useful"},
]

# Gift recommendation function
def recommend_gifts(interests, budget, gift_type):

    recommendations = []

    for gift in gifts:

        if gift["price"] <= budget and gift["interest"] in interests:

            score = 5

            if gift["type"] == gift_type:
                score = score + 5

            recommendations.append({
                "name": gift["name"],
                "price": gift["price"],
                "score": score
            })

    recommendations.sort(key=lambda x: x["score"], reverse=True)

    return recommendations[:3]


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/recommend", methods=["POST"])
def recommend():

    name = request.form["name"]
    message = request.form.get("message", "") 
    budget = int(request.form["budget"])
    interests = request.form.getlist("interest")
    gift_type = request.form.get("gift_type", "Useful")

    
    if request.form.get("surprise") == "yes":
        import random
        results = [g for g in gifts if g["price"] <= budget]
        random.shuffle(results)
        results = results[:3]
    else:
        results = recommend_gifts(interests, budget, gift_type)


    return render_template(
       "result.html",
        name=name,
        recommendations=results,
        message=message
)
@app.route("/surprise")
def surprise():
    import random
    results = random.sample(gifts, 3)
    return render_template("result.html", name="Someone special", recommendations=results)


if __name__ == "__main__":
    app.run(debug=True)
if __name__ == "__main__":
    app.run(debug=True)





