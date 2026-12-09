import os

import pymysql
from flask import Flask, render_template_string, request

app = Flask(__name__)

PAGE = """
<!doctype html>
<html lang="fr">
<head><meta charset="utf-8"><title>Intranet Cogip</title></head>
<body>
  <h1>Intranet Cogip</h1>
  <form method="post">
    <label>Identifiant <input name="username"></label><br>
    <label>Mot de passe <input name="password" type="password"></label><br>
    <button type="submit">Connexion</button>
  </form>
  {% if message %}<p><strong>{{ message }}</strong></p>{% endif %}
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
    message = ""
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        # Vulnérabilité : concaténation directe dans la requête SQL
        requete = (
            "SELECT username, secret FROM users "
            f"WHERE username = '{username}' AND password = '{password}'"
        )
        try:
            connexion = get_connection()
            with connexion.cursor() as curseur:
                curseur.execute(requete)
                ligne = curseur.fetchone()
            connexion.close()
        except pymysql.MySQLError as erreur:
            message = f"Erreur SQL : {erreur}"
        else:
            if ligne:
                message = f"Bienvenue {ligne[0]} ! Note secrète : {ligne[1]}"
            else:
                message = "Identifiants incorrects."
    return render_template_string(PAGE, message=message)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
