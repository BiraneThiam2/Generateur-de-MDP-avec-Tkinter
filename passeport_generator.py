# Importation des bibliothèques nécessaires
import string  # Pour accéder aux lettres, chiffres, ponctuations
from random import choice, randint  # Pour choisir aléatoirement des caractères et définir une longueur aléatoire
from tkinter import *  # Pour construire l’interface graphique

# Fonction pour générer un mot de passe aléatoire
def generate_password():
    password_min = 6  # Longueur minimale du mot de passe
    password_max = 12  # Longueur maximale du mot de passe
    
    # Tous les caractères possibles : lettres (majuscules et minuscules), chiffres, et symboles
    all_chars = string.ascii_letters + string.digits + string.punctuation
    
    # Génération du mot de passe avec une longueur aléatoire comprise entre 6 et 12
    passeword = ''.join(choice(all_chars) for x in range(randint(password_min, password_max)))
    
    # Efface le contenu actuel de la zone de texte
    password_entry.delete(0, END)
    
    # Insère le mot de passe généré dans la zone de texte
    password_entry.insert(0, passeword)

# Création de la fenêtre principale
window = Tk()
window.title('Generateur de MDP')  # Titre de la fenêtre
window.geometry('720x480')  # Dimensions de la fenêtre
window.iconbitmap('images.ico')  # Icône personnalisée (doit être un fichier .ico)
window.config(background='#4065a4')  # Couleur de fond

# Création du conteneur principal de la fenêtre
main_frame = Frame(window, bg='#4065a4')

# Définition des dimensions de l'image/logo
width = 450
height = 450

# Chargement et redimensionnement de l’image
image = PhotoImage(file='generateur-mdp-logo.png').zoom(35).subsample(32)

# Création d’un canvas (zone graphique) pour afficher l’image
canvas = Canvas(main_frame, width=width, height=height, bg='#4065a4', bd=0, highlightthickness=0)
canvas.create_image(width/2, height/2, image=image)  # Affiche l’image au centre du canvas
canvas.grid(row=0, column=0, sticky=W)  # Placement à gauche du `main_frame`

# Création d’un deuxième cadre à droite pour les éléments d’interaction
droi_frame = Frame(main_frame, bg='#4065a4')

# Ajout du titre
label_title = Label(droi_frame, text='Generateur de MDP', font=('Helvetica', 20), bg='#4065a4', fg='white')
label_title.pack()

# Champ de saisie pour afficher le mot de passe généré
password_entry = Entry(droi_frame, font=('Helvetica', 20), bg='#4065a4', fg='white')
password_entry.pack()

# Bouton pour générer un mot de passe, lié à la fonction `generate_password`
generate_passeword_button = Button(
    droi_frame,
    text='Generer',
    font=('Helvetica', 20),
    bg='#4065a4',
    fg='white',
    command=generate_password
)
generate_passeword_button.pack(fill=X)  # `fill=X` permet au bouton de prendre toute la largeur

# Placement du `droi_frame` à droite du `main_frame`
droi_frame.grid(row=0, column=1, sticky=W)

# Placement du `main_frame` dans la fenêtre principale
main_frame.pack(expand=True)

# Création de la barre de menu principale
menu_bar = Menu(window)

# Création du sous-menu "Fichier"
file_menu = Menu(menu_bar, tearoff=0)  # `tearoff=0` désactive la ligne de détachement
file_menu.add_command(label='Nouveau', command=generate_password)  # Génére un nouveau mot de passe
file_menu.add_command(label='Quitter', command=window.quit)  # Ferme l'application
menu_bar.add_cascade(label='Fichier', menu=file_menu)  # Ajoute "Fichier" dans la barre de menu

# Intégration de la barre de menu dans la fenêtre
window.config(menu=menu_bar)

# Démarre la boucle principale de l’application (attente des interactions)
window.mainloop()
