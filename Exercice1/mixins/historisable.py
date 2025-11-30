from datetime import datetime

class Historisable:
    """Conserve un historique des actions."""
    def __init__(self):
        self._historique = []

    def ajouter_action(self, action):
        stamp = datetime.now().strftime("%H:%M:%S")
        self._historique.append(f"{stamp} — {action}")

    def afficher_historique(self):
        print("Historique des actions :")
        for ligne in self._historique:
            print(" -", ligne)
