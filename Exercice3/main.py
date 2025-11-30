from tache import Tache

if __name__ == "__main__":
    # Création d'une tâche
    t = Tache("Préparer rapport", "Rédiger le rapport annuel")

    # Mise à jour de la tâche
    t.mettre_a_jour("Rédiger le rapport annuel et le présenter en réunion")
    t.mettre_a_jour("Finaliser le rapport et envoyer aux responsables")

    # Afficher l'historique
    print("\nHistorique :")
    t.afficher_historique()
