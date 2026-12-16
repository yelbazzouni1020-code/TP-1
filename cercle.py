import math


class Cercle:
    def __init__(self, rayon: float):
        # Passe par la propriété : déclenche le setter et donc la validation
        self.rayon = rayon

    @property
    def rayon(self) -> float:
        """Accès au rayon."""
        return self._rayon

    @rayon.setter
    def rayon(self, valeur: float):
        """Contrôle de la valeur du rayon."""
        if valeur <= 0:
            raise ValueError("Le rayon doit être strictement positif.")
        self._rayon = valeur

    def aire(self) -> float:
        return math.pi * self.rayon ** 2

    def perimetre(self) -> float:
        return 2 * math.pi * self.rayon

    def __str__(self):
        return f"Cercle(rayon={self.rayon})"


if __name__ == "__main__":
    c = Cercle(5.0)
    print(c)                       # Cercle(rayon=5.0)
    print(c.aire())                # 78.53981633974483
    print(c.perimetre())           # 31.41592653589793

    # Modification valide
    c.rayon = 10
    print(c.rayon)                 # 10

    # Modification invalide : le setter refuse
    try:
        c.rayon = -10
    except ValueError as e:
        print(f"Erreur interceptée : {e}")

    # Création invalide : le constructeur refuse aussi
    try:
        Cercle(0)
    except ValueError as e:
        print(f"Erreur interceptée : {e}")

    # Le rayon n'a pas changé après l'échec
    print(c.rayon)                 # 10