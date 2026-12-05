import random
from typing import overload
class Joueur:
    """Un joueur a un nom, prenom, club et le numero de sa licence"""
    def __init__(self, nom: str, prenom: str, club: str|None = None, num_licence: int|None = None):
        self.nom = nom
        self.prenom = prenom
        self.__club = club
        self.__num_licence = num_licence
        self.points = 0
    
    def get_licence(self):
        return self.__num_licence
    
    def get_club(self):
        return self.__club

    
class Pool:
    """Une pool est constituee de 4 joueurs. le constructeur accepte une liste ou 4 joueurs independents"""
    @overload
    def __init__(self, joueurs: list[Joueur]): ...
    @overload
    def __init__(self, joueur1: Joueur, joueur2: Joueur, joueur3: Joueur, joueur4: Joueur): ...
    def __init__(self, *args: Joueur|list[Joueur]):
        # UNE seule liste de 4 joueurs d'ou le 1
        if len(args) == 1 and isinstance(args[0], list):
            if len(args[0]) != 4 or not all(isinstance(j, Joueur) for j in args[0]):
                raise ValueError("La liste doit contenir exactement 4 instances de Joueur.")
            self.joueur_1, self.joueur_2, self.joueur_3, self.joueur_4 = list(args[0])

        # 4 joueurs en arguments
        elif len(args) == 4 and all(isinstance(j, Joueur) for j in args):
            print(args)
            self.joueur_1, self.joueur_2, self.joueur_3, self.joueur_4 = args

        # si il n'y a ni une liste 4 joueurs ni exactement 4 instances de type joueurs, erreur 
        else: 
            raise ValueError("Pool doit contenir exactement 4 instances de Joueur.")

    def executer_match(self):
        """pour chaque joueur, il affronte les 3 autres joueurs. Le gagnant est choisi aleatoirement pour le moment"""
        print('\033[32m' + 'Begining the pool !' + '\033[0m')
        j = [self.joueur_1, self.joueur_2, self.joueur_3, self.joueur_4]
        for i in range(4):
            if i > 0: print('\033[33m' + 'new match !' + '\033[0m')
            else: print('\033[33m' + 'first match !' + '\033[0m')
            # prendre chaque joueur pour affronter les 3 autres
            # pour le moment le gagnant est choisi random
            joueur = j[i]
            adversaires = j[:]
            adversaires.pop(i)
            for k in range(3):
                adversaire = adversaires[k]
                gagnant = [joueur, adversaire][random.randint(0, 1)]
                gagnant.points += 1
                print(joueur.prenom, 'VS', adversaire.prenom, '==>', gagnant.prenom)

        print('\033[31m' + 'resultats:' + '\033[0m' + ' ' + str(j[0].points), j[1].points, j[2].points, j[3].points, sep=' ; ')
    
    def definir_meilleur_joueur(self):
        """definir le meilleur joueur de la pool. Si egalite, on affiche les joueurs a egalite et leur score sinon le gagnant et son score. retourne un code d'erreur en fonction du resultat, resumé dans le dictionnaire codes_erreurs_possibles"""
        print('Calcul du meilleur joueur de la pool...')
        pool_complete = [self.joueur_1, self.joueur_2, self.joueur_3, self.joueur_4]
        all_points = [x.points for x in pool_complete]
        nbr_egalites = all_points.count(max(all_points))

        match(nbr_egalites):
            case 1:
                gagnant = pool_complete[all_points.index(max(all_points))]
                print('\033[32m' + 'Gagnant:' + '\033[0m', gagnant.nom, gagnant.prenom, 'avec', gagnant.points, 'points')
            case _ :
                tmp_winning_players = [i for i, x in enumerate(all_points) if x == max(all_points)]
                winning_players = [pool_complete[i].nom+' '+pool_complete[i].prenom for i in tmp_winning_players]
                print((i for i in winning_players), 'avec', pool_complete[tmp_winning_players[0]].points, 'points')
        return nbr_egalites - 1

def get_players_number():
    """Demande le nombre de joueurs pour le tournoi. Si l'utilisateur ne rentre rien, le nombre de joueurs par défaut est 4. Si l'utilisateur appuie sur Ctrl+C, le tournoi est annulé"""
    try:
        tmp_nombre_joueurs = input('Combien y a-t-il de joueurs (doit etre un multiple de 4,donc 4 par defaut) ? ')
        nombre_joueurs = int(tmp_nombre_joueurs) if tmp_nombre_joueurs != '' else 4
        if nombre_joueurs%4 :
            print('nombre invalide')
            return 0
        return nombre_joueurs
    except KeyboardInterrupt:
        print('Tournoi annule')
        return False
def set_up_tournoi(nombre_joueurs):
    """Demande les informations pour chaque joueur. Si l'utilisateur appuie sur Ctrl+C, il peut choisir d'annuler le tournoi ou de recommencer a rentrer les informations pour le joueur en cours"""
    if nombre_joueurs:
        joueurs = []
        i = 0
        while i < nombre_joueurs:
            try:
                print('\033[32m' + 'Joueur ' + str(i+1) + '\033[0m')
                nom = input('Nom du joueur : ')
                while nom == '':
                    print('Nom invalide. Veuillez reessayer')
                    nom = input('Nom du joueur : ')
                prenom = input('Prenom du joueur : ')
                while prenom == '':
                    print('Prenom invalide. Veuillez reessayer')
                    prenom = input('prenom du joueur : ')
                tmp_club = input('Club du joueur (aucun par defaut) : ')
                if tmp_club != '': club = tmp_club
                else: club = None
                tmp_numero_licence = input('Numero de licence du joueur (aucun par default) : ')
                if tmp_numero_licence != '': numero_licence = int(tmp_numero_licence)
                else: numero_licence = None
                joueurs.append(Joueur(nom, prenom, club, numero_licence))
                i += 1
            except KeyboardInterrupt:
                intention = input('\nQue voulez-vous annuler ? (joueur | tournoi) ? ')
                match(intention):
                    case 'tournoi':
                        raise KeyboardInterrupt
                    case '':
                        raise KeyboardInterrupt
    print(joueurs)
    return joueurs

def main():
    pool = 0
    execut = input('quelle pool (1 par defaut) ? ')

    match(execut):
        case '':
            j1 = Joueur('joueur', '1')
            j2 = Joueur('joueur', '2')
            j3 = Joueur('joueur', '3')
            j4 = Joueur('joueur', '4')    
            pool = Pool(j1, j2, j3, j4)

        case '1':
            j1 = Joueur('joueur', '1')
            j2 = Joueur('joueur', '2')
            j3 = Joueur('joueur', '3')
            j4 = Joueur('joueur', '4')    
            pool = Pool(j1, j2, j3, j4)

        case '2':
            tmp_joueurs_de_pool = set_up_tournoi(get_players_number())
            joueurs_de_pool = []
            for i in range(4):
                joueurs_de_pool.append(tmp_joueurs_de_pool[i])
            pool = Pool(joueurs_de_pool)

        case _: 
            print('error')
            return

    pool.executer_match()
    codes_erreurs_possibles = {
        0: 'un seul gagnant',
        1: 'egalite',
        2: 'trois joueurs ont le meme score',
        3: 'tout le mode ex-aequo',
    }
    code_erreur = pool.definir_meilleur_joueur()
    print('fini avec code d\'erreur:', code_erreur, '(' + codes_erreurs_possibles[code_erreur] + ')')




if __name__ == '__main__':
    main()