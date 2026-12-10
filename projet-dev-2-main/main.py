from joueur import Joueur
from pool import Pool
from classement import Classement
from test_tkinter import tableau, boutton
from tkinter import Tk
from ajouter_joueurs import Introduire_Joueurs

# Création des joueurs avec des classements fédéraux fictifs
# j1 = Joueur(250, "Dupont", "Lucas")
# j2 = Joueur(100, "Martin", "Thomas")
# j3 = Joueur(400, "Durand", "Nathan")
# j4 = Joueur(150, "Petit", "Maxime")
# j5 = Joueur(50, "Leroy", "Antoine")
# jou = [j1, j2, j3, j4]

def get_points(x: Joueur):
    return x.points

def main():
    intro = Introduire_Joueurs()
    intro.mainloop()
    list_joueurs = intro.liste_joueurs[:]
    if not len(list_joueurs):
        print('aucun joueurs eregistres')
        return
    classement = Classement()
    pools: list[Pool] = []
    for i in range(len(list_joueurs)//4):
        tmp_joueurs = list_joueurs[:4]
        for j in tmp_joueurs:
            classement.ajouterJoueur(list_joueurs.pop(0)) 
        pools.append(Pool(tmp_joueurs))
    if len(list_joueurs):
        print('manque de joueurs / joueurs en trop :', len(list_joueurs)%4)
        raise ValueError("manque de joueurs / joueurs en trop")
    print(pools)

    for pool in pools:
        pool.executer_match(dernier=(pools.index(pool) == len(pools)-1))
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