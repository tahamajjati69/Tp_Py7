from datetime import datetime

class Journalisable:
    """Permet de journaliser les actions sur l'objet."""
    
    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")
