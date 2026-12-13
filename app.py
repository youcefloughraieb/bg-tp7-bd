# Step_1 : Création du serveur Web Flask (voir slide 97)
from flask import Flask, render_template, request, redirect
from flaskext.mysql import MySQL   # Import du connecteur flask_mysql (voir slide 98)
import json

app = Flask(__name__)

# Step_2 : Instance du connecteur Flask-MySQL (voir slide 99)
mysql = MySQL()

# Step_3 : Configuration du connecteur (voir slides 101-102)
# localhost = 127.0.0.1 (voir slide 58) ; port par défaut 3306 (voir slides 81-82)
# root / pass_root : super-utilisateur (voir slide 72)
# db_persons : base déjà créée  (voir slide 33)
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'pass_root'
app.config['MYSQL_DATABASE_DB'] = 'db_persons'

# Step_4 : Initialisation du connecteur avec l'app Flask (voir slide 100)
mysql.init_app(app)


def get_persons():
    """Lecture de la table person (LMD : SELECT, voir slides 41, 45-46)."""
    conn = mysql.connect()      # Connexion à la BD via le connecteur (voir slides 92-94)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM person")   # Lire le contenu d'une table (voir slide 41)
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    # Conversion tuples -> dictionnaires pour le template (p.nom, p.prenom, p.points)
    return [{'id': r[0], 'nom': r[1], 'prenom': r[2], 'points': r[3]} for r in data]



#à chaque affichage/actualisation, le serveur lit la BD (voir slide 90)
@app.route('/')
def index():
    persons = get_persons()
    lignes = len(persons)
    points = sum(p['points'] for p in persons)
    # Page dynamique : autant de <tr> que de lignes récupérées (voir slides 91, 103-105)
    return render_template('index.html', persons=persons, lignes=lignes, points=points)

#formulaire d'insertion (voir slide 107)
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')

#formulaire de mise à jour (voir slides 111-113 : CRUD)
@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')

# Exo14 : formulaire de suppression (voir slides 111-113 : CRUD)
@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')

# Console Tableau (JSON) : données lues depuis la BD (voir slides 41, 90)
@app.route('/dataJson')
def dataJson():
    return render_template('dataJson.html',
                           data_json=json.dumps(get_persons(), ensure_ascii=False, indent=2))


# Exo12 : INSERTION (CREATE) - formulaire POST /addPerson (voir slide 107)
@app.route('/addPerson', methods=["POST"])
def doAddPerson():
    # Récupération des données du formulaire (name="valNom"/"valPrenom"/"valPoints", Exo12)
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    if not nom or not prenom or not points:
        return render_template('formAdd.html', erreur="Tous les champs sont obligatoires.")

    conn = mysql.connect()      # Se connecter à la base de données (voir slides 92-94)
    cursor = conn.cursor()      # On crée un curseur (voir Exo12)

    cursor.execute("SELECT MAX(id) FROM person")
    max_ID = cursor.fetchall()[0][0]   # Tuple de tuples -> 1er élément
    new_ID = 1 if max_ID is None else max_ID + 1   # Table vide -> on commence à 1

    # Requête SQL INSERT (LMD, voir slides 42, 45-46) : écriture dans la BD (voir slides 89, 110)
    cursor.execute("INSERT INTO person (id, nom, prenom, points) VALUES (%s, %s, %s, %s)",
                   (new_ID, nom, prenom, points))
    conn.commit()               # On confirme la requête (écriture persistante, voir slides 12, 89)
    cursor.close()
    conn.close()
    # Redirect au lieu de retourner un template (voir Exo12 : module redirect)
    return redirect('/')

@app.route('/updatePerson', methods=["POST"])
def doUpdatePerson():
    id = request.form['valId']          # name="valId" (voir Exo13)
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    if not id or not nom or not prenom or not points:
        return render_template('formUpdate.html', erreur="Tous les champs sont obligatoires.")

    conn = mysql.connect()
    cursor = conn.cursor()
    #Requête SQL UPDATE (LMD, voir slides 44, 45-46 ; Exo10 : UPDATE ... WHERE id=...)
    cursor.execute("UPDATE person SET nom=%s, prenom=%s, points=%s WHERE id=%s",
                   (nom, prenom, points, id))
    conn.commit()               # Confirmation de l'écriture (voir slide 89)
    cursor.close()
    conn.close()
    return redirect('/')

@app.route('/deletePerson', methods=["POST"])
def deletePerson():
    id = request.form['valId']          # name="valId"
    if not id:
        return render_template('formDelete.html', erreur="L'ID est obligatoire.")

    conn = mysql.connect()
    cursor = conn.cursor()
    #Requête SQL DELETE (LMD, voir slides 43, 45-46)
    cursor.execute("DELETE FROM person WHERE id=%s", (id,))
    conn.commit()               # Confirmation (voir slide 89)
    cursor.close()
    conn.close()
    return redirect('/')        


# Serveur Flask sur le port 5000
if __name__ == '__main__':
    app.run(debug=True, port=5000)
