from document import Document

# Créer un document
doc = Document("Rapport", "Contenu important")

# Sauvegarder le document
doc.sauvegarder()

# Afficher la version JSON
print("\nJSON :")
print(doc.to_json())

# Afficher l'historique des actions
print("\nHistorique :")
doc.afficher_historique()
