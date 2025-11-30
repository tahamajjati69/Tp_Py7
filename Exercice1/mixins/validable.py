from abc import ABC, abstractmethod

class Validable(ABC):
    """Mixin pour validation des champs obligatoires."""
    
    @abstractmethod
    def champs_obligatoires(self):
        """Doit retourner la liste des champs à valider"""
        pass

    def valider(self):
        for champ in self.champs_obligatoires():
            if not getattr(self, champ, None):
                raise ValueError(f"Champ obligatoire manquant : {champ}")
        print("Validation OK")
