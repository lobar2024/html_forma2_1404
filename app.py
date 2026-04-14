from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "secret123"  # session uchun kerak

# vaqtinchalik user
USER = {
    "username": "azamat",
    "password": "12345"
}


@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == USER["username"] and password == USER["password"]:
            session["user"] = username
            return redirect("/home")
        else:
            return render_template("login.html", error="Login yoki parol xato ❌")

    return render_template("login.html")


@app.route("/home")
def home():
    if "user" in session:
        return render_template("home.html", user=session["user"])
    else:
        return redirect("/")


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
