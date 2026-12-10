
from joueur import Joueur
from poolConsoleOnly import Pool
from classement import Classement
from match import Match


def ajouterJoueursLoop():
    listeJoueurs = []
    nbjoueurs = int(input(" veuillez entrer le nombre de joueurs a inscrire (multiple de 4) : "))
    if nbjoueurs % 4 != 0:
        ValueError("nb de joueurs pas divisible par 4")
    else:
        for i in range(nbjoueurs):
            nom = str(input(" veuillez entrer le nom du joueur N" + str(i + 1) + " : "))
            prenom = str(input(" veuillez entrer le prenom du joueur N" + str(i + 1) + " : "))
            classementFederal = int(input(" veuillez entrer le classement federal du joueur N" + str(i + 1) + " : "))
            club = str(input(" veuillez entrer le club du joueur N" + str(i + 1) + " (vide si aucun) : "))
            num_licence = str(input(" veuillez entrer le numero de licence du joueur N" + str(i + 1) + " (vide si aucun) : "))

            nvJoueur = Joueur(classementFederal, nom, prenom, club, num_licence)
            listeJoueurs.append(nvJoueur)

        return listeJoueurs



def creerPoules(listeJ : list[Joueur]):
    listePoules: list[Pool] = []
    for j in range(len(listeJ) // 4):
        quatresJoueurs = []
        for i in range(4):
            quatresJoueurs.append(listeJ[j*4 + i])
        poule = Pool(quatresJoueurs)
        listePoules.append(poule)

    for p in listePoules:
        print(p.joueur_1.nom, p.joueur_2.nom, p.joueur_3.nom, p.joueur_4.nom)

    return listePoules
            
def executerPoules(poules:list[Pool]):
    for p in poules:
        for i in range(12):
            numPoule = 1
            matchid = int(input(f"veuillez choisir l'id d'un match de la poule : {numPoule} >>>> "))
            p.executer_match(matchid)
        p.definir_meilleur_joueur()
        numPoule += 1
                      



def main():
    
    classement = Classement()
    classement.listeJoueurs = ajouterJoueursLoop()
    for j in classement.listeJoueurs:
            print(j.nom)
    classement.classerJoueurs()
    for j in classement.listeJoueurs:
        print(j.nom)

    listePoules = creerPoules(classement.listeJoueurs)

    executerPoules(listePoules)



if __name__ == '__main__':
    main()
