
from flask import Flask, render_template, request, redirect, url_for, jsonify

# Slide 100 : Initialisation de l'application Flask
app = Flask(__name__)

# Slide 32 : Structure de donnees pour stocker les personnes
# Liste de dictionnaires representant les personnes
persons = [
    {'nom': 'nom1', 'prenom': 'prenom1', 'points': 5},
    {'nom': 'nom2', 'prenom': 'prenom2', 'points': 10},
    {'nom': 'nom3', 'prenom': 'prenom3', 'points': 15}
]

# Slide 111 : Route principale - Page d'accueil
@app.route('/')
def index():
    """Route principale qui affiche le tableau des personnes"""
    lignes = len(persons)  # Nombre total de personnes
    total = sum(person['points'] for person in persons)  # Total des points
    
    # Slide 126 : Rendu du template avec les donnees
    return render_template('index.html', 
                         persons=persons, 
                         lignes=lignes, 
                         total=total)

# Slide 127 : Route pour afficher le formulaire d'ajout
@app.route('/formAdd')
def form_add():
    """Route qui affiche le formulaire d'ajout d'une personne"""
    return render_template('formAdd.html')

# Slide 135 : Route pour traiter l'ajout d'une personne
@app.route('/addPerson', methods=['POST'])
def add_person():
    """Route qui traite la soumission du formulaire d'ajout"""
    # Slide 135 : Recuperation des donnees du formulaire
    nom = request.form['nom']
    prenom = request.form['prenom']
    points = int(request.form['points'])
    
    # Slide 32 : Creation d'un nouveau dictionnaire pour la personne
    new_person = {
        'nom': nom,
        'prenom': prenom,
        'points': points
    }
    
    # Slide 27 : Ajout de la nouvelle personne a la liste
    persons.append(new_person)
    
    return redirect(url_for('index'))

# Slide 127 : Route pour afficher le formulaire de suppression
@app.route('/formDelete')
def form_delete():
    """Route qui affiche le formulaire de suppression d'une personne"""
    return render_template('formDelete.html')

# Slide 135 : Route pour traiter la suppression d'une personne
@app.route('/deletePerson', methods=['POST'])
def delete_person():
    """Route qui traite la suppression d'une personne par son ID"""
    
    id_to_delete = int(request.form['id']) - 1  # -1 car l'affichage commence a 1
    
    # Slide 36 : Verification que l'ID est valide
    if 0 <= id_to_delete < len(persons):
        # Slide 27 : Suppression de la personne de la liste
        persons.pop(id_to_delete)
    
    return redirect(url_for('index'))

# Slide 127 : Route pour afficher les données au format JSON
@app.route('/dataJson')
def data_json():
    """Route qui retourne les donnees au format JSON"""
    lignes = len(persons)
    total = sum(person['points'] for person in persons)
    
    # Slide 32 : Creation du dictionnaire de donnees
    data = {
        'persons': persons,
        'lignes': lignes,
        'points': total  # Note: correspond a la variable 'total' dans le HTML
    }
    
    return jsonify(data)

if __name__ == '__main__':
    # Slide 210 : Lancement du serveur Flask
    app.run(debug=True)