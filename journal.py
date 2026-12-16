class JournalTaches:
    def __init__(self, nom_fichier: str = "journal.txt"):
        self.nom_fichier = nom_fichier
        self.fichier = None

    def __enter__(self):
        """Appelé au début du bloc with."""
        self.fichier = open(self.nom_fichier, "a", encoding="utf-8")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Appelé à la fin du bloc with (même en cas d'erreur)."""
        if self.fichier:
            self.fichier.close()
            self.fichier = None   # le journal est de nouveau "fermé"
        # False : ne pas masquer l'exception éventuelle
        return False

    def ajouter_tache(self, description: str):
        """Ajoute une tâche au journal."""
        if self.fichier:
            self.fichier.write(f"- {description}\n")
        else:
            raise RuntimeError("Le journal n'est pas ouvert. Utilisez 'with'.")


if __name__ == "__main__":
    with JournalTaches("taches_demo.txt") as journal:
        journal.ajouter_tache("Réviser la POO")
        journal.ajouter_tache("Faire le TP 1")
    # Le fichier est fermé automatiquement ici

    # Vérification du contenu
    with open("taches_demo.txt", "r", encoding="utf-8") as f:
        print(f.read())

    # Utilisation hors with : doit échouer proprement
    try:
        journal.ajouter_tache("Impossible")
    except RuntimeError as e:
        print("Erreur :", e)