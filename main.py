
from joueur import Joueur
from pool import Pool
from classement import Classement
from test_tkinter import tableau, boutton
from tkinter import Tk
from ajouter_joueurs import Introduire_Joueurs


# Création du classement

# Création des joueurs avec des classements fédéraux fictifs
# j1 = Joueur(250, "Dupont", "Lucas")
# j2 = Joueur(100, "Martin", "Thomas")
# j3 = Joueur(400, "Durand", "Nathan")
# j4 = Joueur(150, "Petit", "Maxime")
# j5 = Joueur(50, "Leroy", "Antoine")
# jou = [j1, j2, j3, j4]

def divide_players(joueurs: list[Joueur]):
    count = 1
    pools = []
    tmp_pool = []
    nbr_joueurs = len(joueurs)
    difference = nbr_joueurs%4
    if difference:
        print('Il manque', 4 - difference, 'joueurs pour former une pool')

    for j in joueurs:
        if count%5:
            tmp_pool.append(j)
            count += 1
        else:
            count = 1
            pools.append(Pool(tmp_pool))
            tmp_pool = []
    return 

# Ajout des joueurs

def get_points(x: Joueur):
    return x.points

def main():
    intro = Introduire_Joueurs()
    intro.get_joueurs()
    intro.mainloop()
    list_joueurs = intro.liste_joueurs
    
    classement = Classement()
    for j in list_joueurs:
        classement.ajouterJoueur(j)
    print(list_joueurs)
    pool = Pool(list_joueurs)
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
    root = Tk()
    data =[(j.nom, j.prenom, j.points) for j in classement.listeJoueurs]
    tableau(root, 0, 0,  data, ['Nom', 'Prenom', 'Points'], 'Classement')
    boutton(root, 'Finir le tournoi', root.destroy,  1, 0)
    root.mainloop()

if __name__ == '__main__':
    main()
