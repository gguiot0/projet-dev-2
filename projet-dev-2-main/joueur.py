class Joueur:
    """Un joueur a un nom, prenom, club et le numero de sa licence"""

    def __init__(self, classementFederal: int, nom: str, prenom: str, club: str | None = None, num_licence: int | None = None):
        self.nom = nom
        self.prenom = prenom
        self.__club = club
        self.__num_licence = num_licence
        self.__classementFederal = classementFederal
        self.points = 0

    @property
    def get_licence(self):
        return self.__num_licence

    @property
    def get_club(self):
        return self.__club
    
    @property
    def classementFederal(self):
        return self.__classementFederal

    
