from datetime import datetime

class Historisable:
    """Conserve l'historique des états de l'objet."""
    
    def __init__(self):
        self.historique = []

    def enregistrer_etat(self):
        # Copie de l'état actuel et horodatage
        self.historique.append((datetime.now(), self.__dict__.copy()))
