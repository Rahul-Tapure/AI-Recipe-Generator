from flask import Flask, render_template, request, redirect, session
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing.sequence import pad_sequences
import pickle

# -------------------------------------------------
# Flask App
# -------------------------------------------------
app = Flask(__name__)
app.secret_key = "secret123"

# -------------------------------------------------
# DATABASE
# -------------------------------------------------
def get_db():
    return sqlite3.connect("users.db")

# -------------------------------------------------
# LOAD AI MODEL & TOKENIZER
# -------------------------------------------------
MAX_SEQUENCE_LENGTH = 30
MODEL_PATH = "recipe_generation_model.h5"
TOKENIZER_PATH = "tokenizer.pkl"

model = tf.keras.models.load_model(MODEL_PATH)

with open(TOKENIZER_PATH, "rb") as f:
    tokenizer = pickle.load(f)

# -------------------------------------------------
# AI TEXT GENERATION FUNCTION
# -------------------------------------------------
def generate_recipe(seed_text, next_words=20):
    for _ in range(next_words):
        token_list = tokenizer.texts_to_sequences([seed_text])[0]

        token_list = pad_sequences(
            [token_list],
            maxlen=MAX_SEQUENCE_LENGTH - 1,
            padding='pre'
        )

        predicted_probs = model.predict(token_list, verbose=0)
        predicted_index = np.argmax(predicted_probs, axis=-1)[0]

        output_word = tokenizer.index_word.get(predicted_index, "")
        if output_word == "":
            break

        seed_text += " " + output_word

    return seed_text

# -------------------------------------------------
# LOGIN
# -------------------------------------------------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT password FROM users WHERE username=?", (username,))
        user = cursor.fetchone()
        conn.close()

        if user and check_password_hash(user[0], password):
            session["user"] = username
            return redirect("/recipe")
        else:
            return "Invalid Username or Password"

    return render_template("login.html")

# -------------------------------------------------
# SIGNUP
# -------------------------------------------------
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        password = generate_password_hash(request.form["password"])

        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO users(username, password) VALUES (?,?)",
                (username, password)
            )
            conn.commit()
            conn.close()
            return redirect("/")
        except:
            return "Username already exists"

    return render_template("signup.html")

# -------------------------------------------------
# RECIPE PAGE (PROTECTED)
# -------------------------------------------------
@app.route("/recipe", methods=["GET", "POST"])
def recipe():
    if "user" not in session:
        return redirect("/")

    generated_recipe = None

    if request.method == "POST":
        user_input = request.form["user_input"]
        generated_recipe = generate_recipe(user_input)

    return render_template("index.html", generated_recipe=generated_recipe)

# -------------------------------------------------
# LOGOUT
# -------------------------------------------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# -------------------------------------------------
# RUN APP
# -------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
