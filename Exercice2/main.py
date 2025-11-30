from contrat import Contrat

if __name__ == "__main__":
    # Créer un contrat
    c = Contrat(1, "Initial")

    # Modifier le contrat
    c.modifier("Révisé")

    # Afficher le JSON
    print("\nJSON :")
    print(c.to_json())

    # Afficher l'historique
    print("\nHistorique :")
    for ts, etat in c.historique:
        print(f"{ts} -> {etat}")
