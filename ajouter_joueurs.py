import tkinter as tk
from tkinter import Listbox, END
import test_tkinter as t
from joueur import Joueur

class Introduire_Joueurs(tk.Tk):
    def __init__(self):
        super().__init__()
        print('Creation...')
        self.title('Introduire les joueurs')
        self.liste_joueurs: list[Joueur] = []

        self.joueur_classement = t.entry(self, 'Classement Federal', 0, 0, self.add_pool)
        self.joueur_nom = t.entry(self, 'Nom', 0, 1, self.add_pool)
        self.joueur_prenom = t.entry(self, 'Prenom', 0, 2, self.add_pool)
        self.add_joueur = t.boutton(self, 'ajouter joueur', self.add_pool, 0, 3)
        print('liste en cours...')
        self.joueurs = Listbox(self)
        self.joueurs.grid(row=1, column=0, columnspan=4, sticky='nsew')
        t.boutton(self, 'Commancer les matchs', self.destroy, 2, 0, columnspan=4)
        print('fini!')
    
    def add_pool(self, event=None):
        j_classement = self.joueur_classement.get()
        j_nom = self.joueur_nom.get()
        j_prenom = self.joueur_prenom.get()
        if j_nom and j_prenom and isinstance(int(j_classement), int):
            st = j_classement+' '+j_nom+' '+j_prenom
            self.liste_joueurs.append(Joueur(int(j_classement), j_nom, j_prenom))
            self.joueurs.insert(END, st)
            self.joueur_nom.delete(0, END)
            self.joueur_prenom.delete(0, END)
            self.joueur_classement.delete(0, END)
        self.joueur_classement.focus()

    def get_joueurs(self):
        return self.liste_joueurs
        