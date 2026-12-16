import gc


class Ressource:
    def __init__(self, nom: str):
        self.nom = nom
        print(f"[INIT] Création de la ressource '{nom}'")

    def __del__(self):
        """Appelé quand l'objet est détruit."""
        print(f"[DEL] Destruction de la ressource '{self.nom}'")

    def utiliser(self):
        print(f"[USE] Utilisation de '{self.nom}'")


if __name__ == "__main__":
    print("--- Démo 1 : suppression simple ---")
    r = Ressource("Fichier de données")
    r.utiliser()
    del r                      # [DEL] s'affiche ici, immédiatement
    gc.collect()
    print("Fin démo 1\n")

    print("--- Démo 2 : deux références au même objet ---")
    a = Ressource("Connexion")
    b = a                      # b désigne le MÊME objet
    del a
    print("a supprimé, mais b référence encore l'objet")
    del b                      # c'est maintenant que [DEL] s'affiche
    print("Fin démo 2\n")

    print("--- Démo 3 : références circulaires ---")
    x = Ressource("X")
    y = Ressource("Y")
    x.autre = y
    y.autre = x                # x et y se référencent mutuellement
    del x
    del y
    print("x et y supprimés : pas de [DEL] car chacun référence l'autre")
    gc.collect()               # le garbage collector brise le cycle
    print("Fin démo 3")