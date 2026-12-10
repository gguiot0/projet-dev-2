from joueur import Joueur

class Classement:
    """Le classement de tout les joueurs"""

    def __init__(self):
        self.listeJoueurs: list[Joueur] = []
        

    def ajouterJoueur(self, joueur:Joueur):
        self.listeJoueurs.append(joueur)
    
    def classerJoueurs(self):
        self.listeJoueurs.sort(key=lambda j:j.classementFederal)
            