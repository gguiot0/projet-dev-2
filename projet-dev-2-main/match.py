from joueur import Joueur
from random import randint
id_match = 0
class Match:
    """Un match se deroule entre 2 joueurs et possède un gagnant et un perdant"""

    def __init__(self, id:int, j1:Joueur, j2:Joueur):
        self.id = id
        self.j1 = j1
        self.j2 = j2
        self.gagnant = None
        self.egalite = False

    def DefinirGagnant(self) -> dict[str, Joueur]:
        # numgagnant = input('Choisissez un gagnant (1 | 2 | aleatoire par default)')
        numgagnant = ''
        if numgagnant in ('', '1', '2'):
            
            match(numgagnant):
                case '':
                    self.gagnant = [self.j1, self.j2][randint(0, 1)]
                case '1':
                    self.gagnant = self.j1
                
                case '2':
                    self.gagnant = self.j2

            self.gagnant.points += 1
            print('\033[31m' + 'resultats:' + '\033[0m' + ' ' + self.j1.prenom, 'VS', self.j2.prenom, '==>', self.gagnant.prenom, 'avec', self.gagnant.points, 'points')
            return {'id':self.id, 'gagnant':self.gagnant}
        else:
            raise ValueError("le numero doit etre 1 ou 2")


    def DefinirGagnantConsole(self,num:int) -> dict[str, Joueur]:
            numgagnant = num
            if numgagnant in ( 1, 2):
                
                match(numgagnant):
                    case 1:
                        self.gagnant = self.j1
                    
                    case 2:
                        self.gagnant = self.j2

                self.gagnant.points += 1
                print('\033[31m' + 'resultats:' + '\033[0m' + ' ' + self.j1.prenom, 'VS', self.j2.prenom, '==>', self.gagnant.prenom, 'avec', self.gagnant.points, 'points')
                return {'id':self.id, 'gagnant':self.gagnant}
            else:
                raise ValueError("le numero doit etre 1 ou 2")

    def afficher_gagnant(self):
        print(self.j1.prenom, 'VS', self.j2.prenom, '==>', self.gagnant.prenom)
