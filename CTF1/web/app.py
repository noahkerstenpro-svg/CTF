import os
import pymysql
from flask import Flask, render_template_string, request

app = Flask(__name__)

PAGE = """
<!doctype html>
<html lang="fr">
<head><meta charset="utf-8"><title>Intranet Cogip</title></head>
<body>
  <h1>Intranet Cogip - Connexion</h1>
  <form method="post">
    <label>Identifiant <input name="username" required></label><br>
    <label>Mot de passe <input type="password" name="password" required></label><br>
    <button type="submit">Se connecter</button>
  </form>
  {% if message %}
    <p><strong>{{ message }}</strong></p>
  {% endif %}
  {% if secret %}
    <p>Message secret : <code>{{ secret }}</code></p>
  {% endif %}
</body>
</html>
"""


def get_connection():
    return pymysql.connect(
        host=os.environ["DB_HOST"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_NAME"],
        charset="utf8mb4",
    )


@app.route("/", methods=["GET", "POST"])
def login():
    message = None
    secret = None

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        # Vulnérabilité volontaire : construction par f-string sans paramètres liés
        query = (
            f"SELECT username, secret FROM users "
            f"WHERE username = '{username}' AND password = '{password}'"
        )

        try:
            conn = get_connection()
            with conn.cursor() as cursor:
                cursor.execute(query)
                row = cursor.fetchone()
            conn.close()

            if row:
                message = f"Bienvenue {row[0]} !"
                secret = row[1]
            else:
                message = "Identifiants incorrects"
        except pymysql.MySQLError as err:
            message = f"Erreur SQL : {err}"

    return render_template_string(PAGE, message=message, secret=secret)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
