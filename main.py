from flask import Flask, render_template, request

app = Flask(__name__)

def flames_game(name1, name2):
    name1 = name1.replace(" ", "").lower()
    name2 = name2.replace(" ", "").lower()

    list1 = list(name1)
    list2 = list(name2)

    for letter in list1[:]:
        if letter in list2:
            list1.remove(letter)
            list2.remove(letter)

    total_letters = len(list1) + len(list2)

    flames = ["F", "L", "A", "M", "E", "S"]
    index = 0

    while len(flames) > 1:
        index = (index + total_letters - 1) % len(flames)
        flames.pop(index)

    return flames[0]


relationship = {
    "F": "Friends",
    "L": "Love",
    "A": "Affection",
    "M": "Marriage",
    "E": "Enemies",
    "S": "Siblings"
}


@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        name1 = request.form["name1"]
        name2 = request.form["name2"]

        letter = flames_game(name1, name2)
        result = relationship[letter]

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
