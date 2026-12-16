class Vecteur2D:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __add__(self, autre: "Vecteur2D") -> "Vecteur2D":
        """Surcharge de l'opérateur +"""
        if not isinstance(autre, Vecteur2D):
            return NotImplemented
        return Vecteur2D(self.x + autre.x, self.y + autre.y)

    def __sub__(self, autre: "Vecteur2D") -> "Vecteur2D":
        """Surcharge de l'opérateur -"""
        if not isinstance(autre, Vecteur2D):
            return NotImplemented
        return Vecteur2D(self.x - autre.x, self.y - autre.y)

    def __mul__(self, scalaire: float) -> "Vecteur2D":
        """Surcharge de * (vecteur * nombre)"""
        if not isinstance(scalaire, (int, float)):
            return NotImplemented
        return Vecteur2D(self.x * scalaire, self.y * scalaire)

    def __rmul__(self, scalaire: float) -> "Vecteur2D":
        """Permet nombre * vecteur (ex : 2 * v1)"""
        return self.__mul__(scalaire)

    def __eq__(self, autre: object) -> bool:
        """Surcharge de l'opérateur =="""
        if not isinstance(autre, Vecteur2D):
            return False
        return self.x == autre.x and self.y == autre.y

    def __hash__(self) -> int:
        """Cohérent avec __eq__ : vecteurs égaux => même hash."""
        return hash((self.x, self.y))

    def __repr__(self) -> str:
        return f"Vecteur2D({self.x}, {self.y})"


if __name__ == "__main__":
    v1 = Vecteur2D(1, 2)
    v2 = Vecteur2D(3, 4)

    print(v1 + v2)                 # Vecteur2D(4, 6)
    print(v2 - v1)                 # Vecteur2D(2, 2)
    print(v1 * 2)                  # Vecteur2D(2, 4)
    print(2 * v1)                  # Vecteur2D(2, 4)  (grâce à __rmul__)
    print(v1 == Vecteur2D(1, 2))   # True
    print(v1 == v2)                # False

    # Utilisable dans un set grâce à __hash__
    ensemble = {Vecteur2D(1, 2), Vecteur2D(1, 2), Vecteur2D(0, 0)}
    print(len(ensemble))           # 2 (les doublons sont éliminés)

    # Opération invalide : erreur claire
    try:
        v1 + 5
    except TypeError as e:
        print("Erreur :", e)