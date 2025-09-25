from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
# Cambia esta clave por una más segura en producción
app.secret_key = "CAMBIA_POR_ALGO_SEGURO"

@app.route("/")
def index():
    # Si ya hay sesión iniciada, redirige a /inicio
    if session.get("username"):
        return redirect(url_for("inicio"))
    # Si no, muestra el formulario de login
    return render_template("login.html")

@app.route("/registro", methods=["GET", "POST"])
def registro():
    if session.get("username"):
        return redirect(url_for("inicio"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        color = request.form.get("color", "#ffffff")

        if not username or not password:
            flash("Ingrese usuario y contraseña.")
            return redirect(url_for("registro"))

        if username.lower() == "admin":
            flash('No se puede registrar el usuario "admin".')
            return redirect(url_for("registro"))

        users = session.get("users", {})
        if username in users:
            flash("El usuario ya existe.")
            return redirect(url_for("registro"))

        # Guardamos la info en la variable de sesión
        users[username] = {"password": password, "color": color}
        session["users"] = users

        flash("Registro exitoso. Ahora inicie sesión.")
        return redirect(url_for("index"))

    return render_template("registro.html")


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "").strip()

    # Esta parte esta registrado el usuario que el ing nos pide (usuario admin + contraseña 12345678)
    if username == "admin" and password == "12345678":
        session["username"] = "admin"
        session["bg_color"] = "#87CEEB"  # azul cielo
        return redirect(url_for("inicio"))

    # Usuarios registrados 
    users = session.get("users", {})
    user = users.get(username)
    if user and user.get("password") == password:
        session["username"] = username
        session["bg_color"] = user.get("color", "#ffffff")
        return redirect(url_for("inicio"))

    flash("Credenciales inválidas.")
    return redirect(url_for("index"))


@app.route("/inicio")
def inicio():
    if not session.get("username"):
        return redirect(url_for("index"))

    username = session.get("username")
    bg_color = session.get("bg_color", "#ffffff")
    return render_template("inicio.html", username=username, bg_color=bg_color)


@app.route("/logout")
def logout():
    # Esta parte es donde borra la sesión
    session.clear()
    flash("Has cerrado sesión.")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
