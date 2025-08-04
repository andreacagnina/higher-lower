import random

from flask import Flask
res = random.randint(0, 9)

app = Flask(__name__)

@app.route("/")
def home():
    return ('<h1>Guess a number between 0 and 9</h1>'
            '<img src="https://media1.giphy.com/media/v1.Y2lkPTc5MGI3NjExangza2dieXVienRjcGp3emkxbHpkZWM3dWkyaGNmZDI3bHQ4c3pqZyZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/fDUOY00YvlhvtvJIVm/giphy.gif">')


@app.route("/<int:guess>")
def result(guess):
    if guess < res:
        return ('<h1 style="color:red">Too Low, try again!</h1>'
                '<img src="https://media.giphy.com/media/jD4DwBtqPXRXa/giphy.gif">')

    elif guess > res:
        return ('<h1 style="color:purple">Too High, try again!</h1>'
                '<img src="https://media.giphy.com/media/3o6ZtaO9BZHcOjmErm/giphy.gif">')
    else:
        return ('<h1>You found me!</h1>'
                '<img src="https://media.giphy.com/media/4T7e4DmcrP9du/giphy.gif">')




if __name__ == "__main__":
    app.run(debug=True)