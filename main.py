
from joueur import Joueur
from pool import Pool
from classement import Classement
# from match import Match
def get_score_joueur(joueur: Joueur):
    return joueur.points
def main():
    

    # Création des joueurs avec des classements fédéraux fictifs
    j1 = Joueur(250, "Dupont", "Lucas")
    j2 = Joueur(100, "Martin", "Thomas")
    j3 = Joueur(400, "Durand", "Nathan")
    j4 = Joueur(150, "Petit", "Maxime")
    j5 = Joueur(50, "Leroy", "Antoine")

    # Création du classement
    classement = Classement()

    # Ajout des joueurs
    classement.ajouterJoueur(j1)
    classement.ajouterJoueur(j2)
    classement.ajouterJoueur(j3)
    classement.ajouterJoueur(j4)
    classement.ajouterJoueur(j5)

    # Affichage avant le tri
    print("Avant le tri :")
    for joueur in classement.listeJoueurs:
        print(joueur.nom, joueur.prenom, joueur.classementFederal)

    # Tri
    classement.classerJoueurs()

    # Affichage après le tri
    print("\nAprès le tri :")
    for joueur in classement.listeJoueurs:
        print(joueur.nom, joueur.prenom, joueur.classementFederal)
        
    jou = [j1, j2, j3, j4]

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
    print('\033[36m'+'Total de la pool :'+'\033[0m')
    for j in jou:
        print(j.nom,j.prenom, ':', j.points, 'points')
    print('\033[32m'+'Merci d\'avoir joue!'+'\033[0m')

if __name__ == '__main__':
    main()
