import os
import pymysql
from flask import Flask, render_template_string, request

app = Flask(__name__)

PAGE = """
<!doctype html>
<html lang="fr">
<head><meta charset="utf-8"><title>Catalogue CogipShop</title></head>
<body>
  <h1>Catalogue CogipShop</h1>
  <form method="get" action="/produits">
    <label>Catégorie <input name="categorie" value="{{ categorie }}"></label>
    <button type="submit">Rechercher</button>
  </form>
  <p>Catégories disponibles : reseau, stockage, accessoires</p>
  {% if erreur %}<p><strong>{{ erreur }}</strong></p>{% endif %}
  {% if lignes %}
    <table border="1">
      <tr><th>Colonne 1</th><th>Colonne 2</th><th>Colonne 3</th></tr>
      {% for ligne in lignes %}
        <tr><td>{{ ligne[0] }}</td><td>{{ ligne[1] }}</td><td>{{ ligne[2] }}</td></tr>
      {% endfor %}
    </table>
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


@app.route("/")
@app.route("/produits")
def produits():
    categorie = request.args.get("categorie", "")
    lignes, erreur = [], ""
    if categorie:
        requete = (
            "SELECT name, description, price FROM products "
            f"WHERE category = '{categorie}'"
        )
        try:
            connexion = get_connection()
            with connexion.cursor() as curseur:
                curseur.execute(requete)
                lignes = curseur.fetchall()
            connexion.close()
        except pymysql.MySQLError as e:
            erreur = f"Erreur SQL : {e}"
    return render_template_string(PAGE, categorie=categorie, lignes=lignes, erreur=erreur)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
