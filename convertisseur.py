class Convertisseur:
    # Attribut de classe : taux de change EUR vers DH
    taux_eur_dh = 10.9

    @staticmethod
    def vers_dh(euros: float) -> float:
        """Convertit des euros en dirhams (méthode statique)."""
        return round(euros * Convertisseur.taux_eur_dh, 2)

    @classmethod
    def changer_taux(cls, nouveau_taux: float):
        """Modifie le taux de change (méthode de classe)."""
        if nouveau_taux <= 0:
            raise ValueError("Le taux doit être positif.")
        cls.taux_eur_dh = nouveau_taux

    @classmethod
    def depuis_dh(cls, dirhams: float) -> float:
        """Convertit des dirhams en euros (méthode de classe)."""
        return round(dirhams / cls.taux_eur_dh, 2)


if __name__ == "__main__":
    # Appel sans instance
    print(Convertisseur.vers_dh(100))      # 1090.0

    # Modification du taux via méthode de classe
    Convertisseur.changer_taux(11.0)
    print(Convertisseur.depuis_dh(110))    # 10.0

    # Avec une instance (pas nécessaire, mais possible)
    conv = Convertisseur()
    print(conv.vers_dh(50))                # 550.0

    # Taux invalide : refusé
    try:
        Convertisseur.changer_taux(-2)
    except ValueError as e:
        print("Erreur :", e)

    print(Convertisseur.taux_eur_dh)       # 11.0 (inchangé après l'échec)