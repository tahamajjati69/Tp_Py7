from mixins import Horodatable, Validable, Serializable, Historisable

class Document(Historisable, Horodatable, Serializable, Validable):
    """Classe principale qui utilise tous les mixins."""

    def __init__(self, titre, contenu):
        Historisable.__init__(self)  # initialiser Historisable
        self.titre = titre
        self.contenu = contenu

    def champs_obligatoires(self):
        return ["titre"]

    def sauvegarder(self):
        self.horodatage()
        self.ajouter_action("Sauvegarde")
        self.valider()
        print(f"Document '{self.titre}' sauvegardé.")
