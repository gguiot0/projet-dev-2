# import random
from typing import overload
from joueur import Joueur
from match import Match#, id_match


class Pool:
    """Une pool est constituee de 4 joueurs."""

    @overload
    def __init__(self, joueurs: list[Joueur]): ...

    @overload
    def __init__(self, joueur1: Joueur, joueur2: Joueur, joueur3: Joueur, joueur4: Joueur): ...

    def __init__(self, *args: Joueur | list[Joueur]):
        # un seul argument (la liste)
        if len(args) == 1 and isinstance(args[0], list):
            if len(args[0]) != 4 or not all(isinstance(j, Joueur) for j in args[0]):
                raise ValueError("La liste doit contenir exactement 4 instances de Joueur.")

            self.joueur_1, self.joueur_2, self.joueur_3, self.joueur_4 = list(args[0])

        # les 4 arguments joueurs 
        elif len(args) == 4 and all(isinstance(j, Joueur) for j in args):
            self.joueur_1, self.joueur_2, self.joueur_3, self.joueur_4 = args

        # si ni liste de 4 ni 4 joueurs alors invalide
        else:
            raise ValueError("Pool doit contenir exactement 4 joueurs.")
        self.matchs = [
            Match(1, self.joueur_1, self.joueur_2), 
            Match(2, self.joueur_1, self.joueur_3), 
            Match(3, self.joueur_1, self.joueur_4), 
            Match(4, self.joueur_2, self.joueur_1), 
            Match(5, self.joueur_2, self.joueur_3), 
            Match(6, self.joueur_2, self.joueur_4), 
            Match(7, self.joueur_3, self.joueur_1), 
            Match(8, self.joueur_3, self.joueur_2), 
            Match(9, self.joueur_3, self.joueur_4), 
            Match(10, self.joueur_4, self.joueur_1), 
            Match(11, self.joueur_4, self.joueur_2), 
            Match(12, self.joueur_4, self.joueur_3)
        ]
        self.resultats = {}
        self.meilleur_joueur = Joueur


    def executer_match(self, id_match: int):
        """Execute le match choisi"""
        if id_match:
            match = self.matchs[id_match - 1]
            print (f"match numero {match.id}")
            print(f"joueur 1 {match.j1.nom} {match.j1.prenom}  vs joueur 2 {match.j2.nom} {match.j2.prenom}")
            gagnantnum = int(input("le gagnant du match est (joueur 1 ou joueur 2) : "))
            match.DefinirGagnantConsole(gagnantnum)
        else:
            ValueError("match nonexistant")



        
    def definir_meilleur_joueur(self):
        """Determine le meilleur joueur de la pool."""

        print('Calcul du meilleur joueur de la pool...')

        pool_complete = [self.joueur_1, self.joueur_2, self.joueur_3, self.joueur_4]
        all_points = [x.points for x in pool_complete]
        nbr_egalites = all_points.count(max(all_points))

        print('\033[34m'+'Fini! Resultat'+('s' if nbr_egalites>1 else '')+' : '+'\033[0m')
        match(nbr_egalites):
            case 1:
                gagnant = pool_complete[all_points.index(max(all_points))]
                print('\033[32m' + 'Gagnant:' + '\033[0m', gagnant.nom, gagnant.prenom, 'avec', gagnant.points, 'points')

            case 4:
                print('Ex-aequo entre tous (3 points)!')

            case _:
                winning_players_indexes = [i for i, x in enumerate(all_points) if x == max(all_points)]
                winning_players = (pool_complete[i].nom + ' ' + pool_complete[i].prenom for i in winning_players_indexes)
                w = ''
                for i in winning_players:
                    w += ' et '+i
                print(w[4:], 'avec', pool_complete[winning_players_indexes[0]].points, 'points')
                
        return nbr_egalites - 1