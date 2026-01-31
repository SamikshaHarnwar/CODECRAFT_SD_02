from flask import Flask, render_template, request, jsonify, session
import random

app = Flask(__name__)
app.secret_key = "guessing_game_secret"

@app.route("/")
def home():
    session["number"] = random.randint(1, 100)
    session["attempts"] = 0
    return render_template("index.html")

@app.route("/guess", methods=["POST"])
def guess():
    user_guess = int(request.json["guess"])
    session["attempts"] += 1

    number = session["number"]

    if user_guess < number:
        return jsonify({
            "result": "Too Low 🔻",
            "attempts": session["attempts"]
        })

    elif user_guess > number:
        return jsonify({
            "result": "Too High 🔺",
            "attempts": session["attempts"]
        })

    else:
        return jsonify({
            "result": f"Correct 🎉 You won in {session['attempts']} attempts!",
            "gameOver": True
        })

if __name__ == "__main__":
    app.run(debug=True)
