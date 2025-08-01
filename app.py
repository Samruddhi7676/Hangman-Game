from flask import Flask, render_template, request, session, redirect
import random

app = Flask(__name__)
app.secret_key = "secret"

words = [
    {"word": "LOOP", "hint": "Repeats code again and again."},
    {"word": "INPUT", "hint": "Takes data from the user."},
    {"word": "OUTPUT", "hint": "Displays result to the user."},
    {"word": "VARIABLE", "hint": "Stores data temporarily."},
    {"word": "PRINT", "hint": "Used to display text in Python."},
    {"word": "IF", "hint": "Starts a conditional check."},
    {"word": "ELSE", "hint": "Used if condition is false."},
    {"word": "WHILE", "hint": "Loop that runs until condition is false."},
    {"word": "ERROR", "hint": "Something wrong in code."}
]

@app.route("/")
def start():
    word_info = random.choice(words)
    session["word"] = word_info["word"]
    session["hint"] = word_info["hint"]
    session["guessed"] = []
    session["tries"] = 3
    session["message"] = ""
    session["won"] = False
    return redirect("/game")

@app.route("/game", methods=["GET", "POST"])
def game():
    if "word" not in session:
        return redirect("/")

    word = session["word"]
    guessed = session["guessed"]
    tries = session["tries"]
    won = session["won"]

    if request.method == "POST" and not won and tries > 0:
        letter = request.form["letter"].upper()
        if letter not in guessed:
            guessed.append(letter)
            session["guessed"] = guessed

            if letter not in word:
                session["tries"] -= 1
                if session["tries"] == 0:
                    session["message"] = f"❌ You lost! Word was '{word}'."
            else:
                if all(char in guessed for char in word):
                    session["won"] = True
                    session["message"] = "🎉 You guessed it!"

        if not session["won"] and session["tries"] > 0 and letter not in word:
            session["message"] = "❌ Wrong guess."

    return render_template("hangman.html",
                           word=word,
                           hint=session["hint"],
                           guessed=session["guessed"],
                           tries=session["tries"],
                           message=session["message"],
                           won=session["won"])

@app.route("/reset")
def reset():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
