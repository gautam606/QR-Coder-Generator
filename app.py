from flask import Flask, render_template, request, send_file, redirect, url_for, session
import qrcode
import io

app = Flask(__name__)
app.secret_key = "qr_secret_key_123"

# Simple in-memory user store
users = {}

@app.route("/")
def index():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("index.html", user=session["user"])

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        if email in users and users[email]["password"] == password:
            session["user"] = users[email]["name"]
            return redirect(url_for("index"))
        error = "Invalid email or password."
    return render_template("login.html", error=error)

@app.route("/register", methods=["GET", "POST"])
def register():
    error = None
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        if email in users:
            error = "Email already registered."
        elif not name or not email or not password:
            error = "All fields are required."
        else:
            users[email] = {"name": name, "password": password}
            session["user"] = name
            return redirect(url_for("index"))
    return render_template("register.html", error=error)

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))

@app.route("/generate", methods=["GET"])
def generate():
    if "user" not in session:
        return redirect(url_for("login"))
    upi_id = request.args.get("upi_id", "")
    url = f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234"
    img = qrcode.make(url)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return send_file(buf, mimetype="image/png")

if __name__ == "__main__":
    app.run(debug=True)
