from dataclasses import dataclass, field


@dataclass
class Produit:
    nom: str
    prix: float
    quantite: int = 0
    tags: list[str] = field(default_factory=list)

    def __post_init__(self):
        """Appelé automatiquement après __init__ : validation."""
        if self.prix < 0:
            raise ValueError("Le prix ne peut pas être négatif.")
        if self.quantite < 0:
            raise ValueError("La quantité ne peut pas être négative.")

    def valeur_totale(self) -> float:
        return round(self.prix * self.quantite, 2)


if __name__ == "__main__":
    p1 = Produit("Café", 5.5, 10, ["boisson", "chaud"])
    p2 = Produit("Café", 5.5, 10, ["boisson", "chaud"])

    print(p1)                    # Produit(nom='Café', prix=5.5, quantite=10, tags=['boisson', 'chaud'])
    print(p1 == p2)              # True (comparaison par valeurs)
    print(p1 is p2)              # False (deux objets distincts en mémoire)
    print(p1.valeur_totale())    # 55.0

    # Valeurs par défaut : chaque objet a SA PROPRE liste
    p3 = Produit("Thé", 3.0)
    p4 = Produit("Chocolat", 4.0)
    p3.tags.append("chaud")
    print(p3.tags)               # ['chaud']
    print(p4.tags)               # []  (non affecté)

    # Validation avec __post_init__
    try:
        Produit("Erreur", -1.0)
    except ValueError as e:
        print("Erreur :", e)