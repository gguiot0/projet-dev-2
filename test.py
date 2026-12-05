import random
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
    """Une pool est constituee de 4 joueurs """
    def __init__(self, joueur_1: Joueur, joueur_2: Joueur, joueur_3: Joueur, joueur_4: Joueur):
        self.joueur_1 = joueur_1
        self.joueur_2 = joueur_2
        self.joueur_3 = joueur_3
        self.joueur_4 = joueur_4
    
    def executer_match(self):
        """pour chaque joueur, il affronte les 3 autres joueurs. Le gagnant est choisi aleatoirement pour le moment"""
        print('\033[32m' + 'Begining the pool !' + '\033[0m')
        j = [self.joueur_1, self.joueur_2, self.joueur_3, self.joueur_4]
        for i in range(4):
            print('new match !')
            # prendre chaque joueur pour affronter les 3 autres
            # pour le moment le gagnant est choisi random
            joueur = j[i]
            for k in range(3):
                match(i):
                    case 0:
                        adversaire = [self.joueur_2, self.joueur_3, self.joueur_4][k]
                        gagnant = [joueur, adversaire][random.randint(0, 1)]
                        gagnant.points += 1
                        print(joueur.prenom, 'VS', adversaire.prenom, '==>', gagnant.prenom)
                    
                    case 1:
                        adversaire = [self.joueur_1, self.joueur_3, self.joueur_4][k]
                        gagnant = [joueur, adversaire][random.randint(0, 1)]
                        gagnant.points += 1
                        print(joueur.prenom, 'VS', adversaire.prenom, '==>', gagnant.prenom)
                        
                    case 2:
                        adversaire = [self.joueur_1, self.joueur_2, self.joueur_4][k]
                        gagnant = [joueur, adversaire][random.randint(0, 1)]
                        gagnant.points += 1
                        print(joueur.prenom, 'VS', adversaire.prenom, '==>', gagnant.prenom)
                    
                    case 3:
                        adversaire = [self.joueur_1, self.joueur_2, self.joueur_3][k]
                        gagnant = [joueur, adversaire][random.randint(0, 1)]
                        gagnant.points += 1
                        print(joueur.prenom, 'VS', adversaire.prenom, '==>', gagnant.prenom)

        print('\033[31m' + 'resultats:' + '\033[0m' + ' ' + str(j[0].points), j[1].points, j[2].points, j[3].points, sep=' ; ')
    
    def definir_meilleur_joueur(self):
        """definir le meilleur joueur de la pool. Si egalite, on affiche les joueurs a egalite et leur score sinon le gagnant et son score. retourne un code d'erreur en fonction du resultat, resumé dans le dictionnaire codes_erreurs_possibles"""
        print('Calcul du meilleur joueur de la pool...')
        pool_complete = [self.joueur_1, self.joueur_2, self.joueur_3, self.joueur_4]
        j1, j2, j3, j4 = pool_complete
        all_points = [x.points for x in pool_complete]
        if max(all_points) == 3:
            print('egalite entre tous')
            return 2
        others = pool_complete[:]
        others.pop(0)
        others_points = [x.points for x in others]

        if j1.points == max(others_points):
            for i in range(3):
                if j1.points == others[i].points:
                    egal = others[i]
                    print('egalite:', j1.nom, j1.prenom, 'avec', egal.nom, egal.prenom, '->', j1.points)
                    return 1
                
        others = pool_complete[:]
        others.pop(1)
        others_points = [x.points for x in others]
        if j2.points == max(others_points):
            for i in range(3):
                if j2.points == others[i].points:
                    egal = others[i]
                    print('egalite:', j2.nom, j2.prenom, 'avec', egal.nom, egal.prenom, '->', j2.points)
                    return 1
                
        others = pool_complete[:]
        others.pop(2)
        others_points = [x.points for x in others]
        if j3.points == max(others_points):
            for i in range(3):
                if j3.points == others[i].points:
                    egal = others[i]
                    print('egalite:', j3.nom, j3.prenom, 'avec', egal.nom, egal.prenom, '->', j3.points)
                    return 1
                
        others = pool_complete[:]
        others.pop(3)
        others_points = [x.points for x in others]
        if j4.points == max(others_points):
            for i in range(3):
                if j4.points == others[i].points:
                    egal = others[i]
                    print('egalite:', j4.nom, j4.prenom, 'avec', egal.nom, egal.prenom, '->', j4.points)
                    return 1
                
        gagnant = j1 if j1.points >= max([j2.points, j3.points, j4.points]) else j2 if j2.points >= max([j1.points, j3.points, j4.points]) else j3 if j3.points >= max([j1.points, j2.points, j4.points]) else j4
        print('\033[32m' + 'Gagnant:' + '\033[0m', gagnant.nom, gagnant.prenom, 'avec', gagnant.points, 'points')
        return 0

tournoi = True
nombre_joueurs = 0
joueurs = []
def get_players_number():
    """Demande le nombre de joueurs pour le tournoi. Si l'utilisateur ne rentre rien, le nombre de joueurs par défaut est 4. Si l'utilisateur appuie sur Ctrl+C, le tournoi est annulé"""
    global tournoi
    global nombre_joueurs
    try:
        tmp_nombre_joueurs = input('Combien y a-t-il de joueurs (4 par defaut) ? ')
        nombre_joueurs = int(tmp_nombre_joueurs) if tmp_nombre_joueurs != '' else 4
    except KeyboardInterrupt:
        print('Tournoi annule')
        tournoi = False
def set_up_tournoi():
    """Demande les informations pour chaque joueur. Si l'utilisateur appuie sur Ctrl+C, il peut choisir d'annuler le tournoi ou de recommencer a rentrer les informations pour le joueur en cours"""
    if tournoi:
        for i in range(nombre_joueurs):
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
            except KeyboardInterrupt:
                intention = input('\nQue voulez-vous annuler ? (joueur | tournoi) ? ')
                match(intention):
                    case 'tournoi':
                        raise KeyboardInterrupt
                    case 'joueur':
                        nombre_joueurs += 1
                        continue
def main():
    # get_players_number()
    # set_up_tournoi()
    # j1, j2, j3, j4 = joueurs[:4]
    j1 = Joueur('joueur', '1')
    j2 = Joueur('joueur', '2')
    j3 = Joueur('joueur', '3')
    j4 = Joueur('joueur', '4')

    pool1 = Pool(j1, j2, j3, j4)
    pool1.executer_match()
    codes_erreurs_possibles = {
        0: 'un seul gagnant',
        1: 'une ou deux egalites',
        2: 'tout le mode ex-aequo (3-3-3-3)'
    }
    code_erreur = pool1.definir_meilleur_joueur()
    print('fini avec code d\'erreur:', code_erreur, '(' + codes_erreurs_possibles[code_erreur] + ')')

if __name__ == '__main__':
    main()