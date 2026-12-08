
from joueur import Joueur
from pool import Pool
from classement import Classement
from test_tkinter import tableau, boutton
from tkinter import Tk, font


# Création du classement
classement = Classement()

# Création des joueurs avec des classements fédéraux fictifs
j1 = Joueur(250, "Dupont", "Lucas")
j2 = Joueur(100, "Martin", "Thomas")
j3 = Joueur(400, "Durand", "Nathan")
j4 = Joueur(150, "Petit", "Maxime")
j5 = Joueur(50, "Leroy", "Antoine")
jou = [j1, j2, j3, j4]

# Ajout des joueurs
for j in jou:
    classement.ajouterJoueur(j)

def ajouter_joueur():
    pass

def get_points(x: Joueur):
    print(x)
    return x.points

def main():
    pool = Pool(jou)
    pool.executer_match()

    retours_possibles = {
        0: 'un seul gagnant',
        1: 'egalite',
        2: 'trois joueurs ont le meme score',
        3: 'tout le mode ex-aequo'
    }
    res = pool.definir_meilleur_joueur()
    print('code de retour:', res, '(' + retours_possibles[res] + ')')
    classement.listeJoueurs.sort(key=get_points, reverse=True)
    print('\033[36m'+'Total de la pool :'+'\033[0m')
    for j in classement.listeJoueurs:
        print(j.nom,j.prenom, ':', j.points, 'points')
    print('\033[32m'+'Merci d\'avoir joue!'+'\033[0m')

if __name__ == '__main__':
    ajouter_joueur()
    main()
    root = Tk()
    data =[(j.nom, j.prenom, j.points) for j in classement.listeJoueurs]
    root.title('Classement')
    tableau(root, 0, 0,  data, ['Nom', 'Prenom', 'Points'])
    boutton(root, 'Finir le tournoi', root.destroy,  1, 0)
    root.mainloop()