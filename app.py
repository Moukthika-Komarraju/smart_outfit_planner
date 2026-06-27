from flask import Flask,render_template, request
import random
app=Flask(__name__)
fashion_tips = [
    "👟 White sneakers go well with almost every casual outfit.",
    "🎨 Neutral colors are perfect for office wear.",
    "⌚ A stylish watch instantly upgrades your look.",
    "👜 Match your bag with your shoes for a balanced outfit.",
    "🌞 Wear light colors during summer to stay cool.",
    "🧥 Layer your outfit during winter for both style and warmth.",
    "🌧 Carry a waterproof jacket during rainy days.",
    "👔 A well-fitted outfit always looks better than an expensive one.",
    "🕶 Sunglasses can complete your outdoor look.",
    "✨ Confidence is the best accessory you can wear."
]
@app.route('/')
def home():
    return render_template('index.html')

@app.route("/suggest", methods=["POST"])
def suggest():
    # Process the form data and suggest an outfit
    occasion = request.form["occasion"].lower()
    gender = request.form["gender"].lower()
    budget = request.form["budget"]
    favorite_color = request.form["favorite_color"]

    if occasion == "office":

        if gender == "male":

            if int(budget) < 1000:
                outfit = f"""
                👔 {favorite_color.title()} Shirt <br>
                👖 Black Trousers <br>
                👞 Formal Shoes <br>
                ⌚ Watch
                """

                brand = """
                Allen Solly <br>
                Peter England <br>
                Max
                """

                price = "₹700 - ₹999"

            else:
                outfit = f"""
                👔 {favorite_color.title()} Blazer <br>
                👖 Grey Trousers <br>
                👞 Leather Shoes <br>
                👜 Leather Bag
                """

                brand = """
                Van Heusen <br>
                Louis Philippe <br>
                Blackberrys
                """

                price = "₹2500 - ₹5000"

        else:

            if int(budget) < 1000:
                outfit = f"""
                👚 {favorite_color.title()} Top <br>
                👖 Black Pants <br>
                🥿 Flats <br>
                👜 Handbag
                """

                brand = """
                Aurelia <br>
                Max <br>
                Pantaloons
                """

                price = "₹800 - ₹1200"

            else:
                outfit = f"""
                👗 {favorite_color.title()} Blazer Dress <br>
                👠 Heels <br>
                👜 Tote Bag
                """

                brand = """
                Zara <br>
                H&M <br>
                AND
                """

                price = "₹3000 - ₹6000"
    elif occasion == "casual":

        if gender == "male":

            if int(budget) < 5000:
                outfit = f"""
                👕 {favorite_color.title()} T-Shirt <br>
                👖 Black Jeans <br>
                👟 White Sneakers <br>
                ⌚ Watch
                """

                brand = """
                Roadster <br>
                Max <br>
                Zudio
                """

                price = "₹1000 - ₹3000"

            else:
                outfit = f"""
                👕 {favorite_color.title()} Polo Shirt <br>
                👖 Blue Jeans <br>
                👟 Casual Shoes <br>
                🧢 Cap
                """

                brand = """
                Levi's <br>
                H&M <br>
                U.S. Polo
                """

                price = "₹3000 - ₹7000"

        else:

            if int(budget) < 5000:
                outfit = f"""
                👚 {favorite_color.title()} Crop Top <br>
                👖 Mom Jeans <br>
                👟 White Sneakers <br>
                👜 Sling Bag
                """

                brand = """
                Zudio <br>
                Max <br>
                ONLY
                """

                price = "₹1500 - ₹3500"

            else:
             outfit = f"""
            👗 {favorite_color.title()} Casual Dress <br>
            👟 Sneakers <br>
            👜 Tote Bag <br>
            🕶 Sunglasses
            """

            brand = """
            Zara <br>
            H&M <br>
            Forever 21
            """

            price = "₹4000 - ₹8000"

    elif occasion == "party":

        if gender == "male":

            if int(budget) < 10000:
                outfit = f"""
                🤵 {favorite_color.title()} Blazer <br>
                👖 Slim-fit Trousers <br>
                👞 Oxford Shoes <br>
                ⌚ Premium Watch
                """

                brand = """
                Van Heusen <br>
                Louis Philippe <br>
                Blackberrys
                """

                price = "₹5000 - ₹9000"

            else:
                outfit = f"""
                🤵 Designer Suit <br>
                👞 Leather Shoes <br>
                ⌚ Luxury Watch <br>
                🎩 Pocket Square
                """

                brand = """
                Hugo Boss <br>
                Armani Exchange <br>
                Calvin Klein
                """

                price = "₹10000 - ₹25000"

        else:

            if int(budget) < 10000:
                outfit = f"""
                👗 {favorite_color.title()} Party Dress <br>
                👠 Heels <br>
                💍 Jewelry <br>
                👜 Clutch
                """

                brand = """
                ONLY <br>
                Lifestyle <br>
                Pantaloons
                """

                price = "₹4000 - ₹9000"

            else:
                outfit = f"""
                👗 Designer Gown <br>
                👠 Luxury Heels <br>
                💎 Diamond Jewelry <br>
                👜 Designer Clutch
                """

                brand = """
                Zara <br>
                Forever New <br>
                Calvin Klein
                """

                price = "₹10000 - ₹25000"
    
    else:
        outfit="Sorry, we don't have suggestions for that occasion."

        brand="Not Available"

        price="Not Available"
    tip = random.choice(fashion_tips)
    return render_template(
    "result.html",
    outfit=outfit,
    brand=brand,
    price=price,
    gender=gender,
    tip=tip
)
"""
<h2>Your input</h2>

    Occasion: {occasion}<br>
    Budget: ₹{budget}<br>
    Favorite Color: {favorite_color}<br>
    """

if __name__=="__main__":
    app.run(debug=True)